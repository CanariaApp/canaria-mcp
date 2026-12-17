#!/usr/bin/env python3
"""Regenerate docs/tools.md from a JSON dump of the Canaria MCP server's tools/list.

Usage:
    python3 scripts/gen_tools.py TOOLS_JSON [--examples FILE] [--out FILE] [--check]

TOOLS_JSON is one of:
  * a tools/list result: {"tools": [...]}
  * a JSON-RPC response to tools/list: {"result": {"tools": [...]}}
  * both access types: {"organisation": {"tools": [...]}, "personal": {"tools": [...]}}

--examples  JSON object mapping each tool name to one example question
            (default: scripts/tool_examples.json). Every listed tool needs one,
            and every example must name a tool that exists.
--out       Output file (default: docs/tools.md).
--check     Do not write; exit 1 if the output file differs from what would be written.

Standard library only. The table is built from the server's own text, so prices and
arguments never drift from what the server says.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LONG_ENUM = 20
LONG_COST = 500
#: How the server opens a price sentence. A sentence that matches none of these is still
#: rendered, under "What it answers", so a new wording never drops text.
PRICE_SENTENCE = re.compile(
    r"(Free[.,]|A registered HTTPS webhook delivers|\d+(\.\d+)? credits? per|Per (row|group|company|ranked row)|Credits per record|From your credits"
    r"|Each returned group costs|Saving is free|Registration is free|The search row price|A posting export"
    r"|Same answer, scope and price|A call (that may cost|quoted above)|Nothing is charged|No per-call search fee"
    r"|Postings: Core|Ticker tables use|Ticker (monthly|day)|Layoff totals|Salary cells|Default limit"
    r"|A posting without fields|Reserved credits are refunded|One occupation in one state|Set estimate=true)"
)
SENTENCE_END = re.compile(r"(?<!e\.g\.)(?<!i\.e\.)(?<=[.!?])\s+")
BANNED = ("\u2014",)  # em dash
#: Code identifiers that must never reach this public repository, in the input dump or the
#: generated page. The server's text is customer facing, but a schema description or a model
#: title can still carry a module or class name. Only generic code shapes are listed here.
CODE_IDENTIFIER = re.compile(
    r"\b[a-z]+(_[a-z]+)+\.[A-Z][A-Za-z]+\b|\bapp\.(?!decanaria\.)[a-z_]+\.|(?<!gen_tools)\.py\b|\(#\d+\)"
)
#: The per-minute allowance the server states for the dump's connection, if it states one.
UNITS = re.compile(r"this plan gives each key (\d[\d,]*) units a minute")
#: A JSON Schema "title" that is a code class name (two or more joined capitalised words).
CLASS_TITLE = re.compile(r'"title":\s*"([A-Z][a-z0-9]+){2,}"')


def load_tools(path: Path) -> tuple[list[dict], list[dict]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    if "organisation" in data:
        return data["organisation"]["tools"], data.get("personal", {}).get("tools", [])
    if "result" in data:
        data = data["result"]
    if "tools" not in data:
        raise SystemExit(f"{path}: no 'tools' list found")
    return data["tools"], []


def cell(text: str) -> str:
    """Text safe for one Markdown table cell.

    GFM splits a row into cells first, reading backslashes in pairs: a pipe stays in the cell
    only when an odd number of backslashes stands before it. It then drops one backslash
    before each pipe, even inside a code span. So a pipe after an even run (none included)
    gets one backslash and shows exactly as typed; a pipe after an odd run gets two and shows
    one backslash more, which keeps the row intact. Other backslashes are left alone, because
    a code span shows them as typed."""
    def protect(match: re.Match) -> str:
        run = match.group(1)
        return run + ("\\" if len(run) % 2 == 0 else "\\\\") + "|"

    return re.sub(r"(\\*)\|", protect, str(text)).replace("\n", " ").strip()


def code(text: str) -> str:
    return f"`{text}`"


def split_description(text: str) -> tuple[list[str], list[str]]:
    """The server states prices last: the trailing run of price sentences is the cost.
    A bare "Free." earlier in the text is a price too."""
    about, cost = [], []
    for sentence in SENTENCE_END.split(text.strip()):
        (cost if PRICE_SENTENCE.match(sentence) else about).append(sentence)
    if not about:  # the first sentence always says what the tool does
        about.append(cost.pop(0))
    return about, cost


def type_of(schema: dict) -> str:
    if "anyOf" in schema:
        kinds = []
        for option in schema["anyOf"]:
            kind = type_of(option)
            if kind not in kinds:
                kinds.append(kind)
        # "array of A, or B": B is an alternative to the array, not something it may contain.
        return ", or ".join(kinds)
    if "$ref" in schema:
        return "filter group" if schema["$ref"].endswith("/group") else "filter condition"
    kind = schema.get("type")
    if kind == "array":
        items = schema.get("items", {})
        if "anyOf" in items:  # the array may mix its item kinds
            return "array, each " + " or ".join(f"a {type_of(o)}" for o in items["anyOf"])
        return f"array of {type_of(items)}"
    if kind is None and "enum" in schema:
        return "string"
    if kind is None and "const" in schema:
        return "constant"
    return kind or "any"


def enum_of(schema: dict) -> list | None:
    if "enum" in schema:
        return schema["enum"]
    if schema.get("type") == "array":
        return enum_of(schema.get("items", {}))
    return None


def literal(value) -> str:
    """A schema value as you would type it: strings bare, everything else as JSON."""
    return value if isinstance(value, str) else json.dumps(value)


def allowed(schema: dict) -> str:
    if "anyOf" in schema:
        # Each option's own limits, once each; labelled when the options differ.
        options = [(type_of(o), allowed(o)) for o in schema["anyOf"]]
        texts = []
        for _, text in options:
            if text and text not in texts:
                texts.append(text)
        if len(texts) > 1 or (len(texts) == 1 and sum(1 for _, t in options if t) < len(options)):
            texts = [f"{kind}: {text}" for kind, text in options if text]
        # Then whatever the parent states itself: its default, and any limit set beside anyOf.
        own = allowed({key: value for key, value in schema.items() if key != "anyOf"})
        return "; ".join(texts + ([own] if own else []))
    parts = []
    values = enum_of(schema)
    if values is not None:
        if len(values) > LONG_ENUM:
            parts.append(f"one of {len(values)} names; call `describe` for the ones your access can read")
        else:
            parts.append(", ".join(code(literal(v)) for v in values))
    if "const" in schema:
        parts.append(code(literal(schema["const"])))
    if "default" in schema:
        parts.append(f"default {code(literal(schema['default']))}")
    for low, high, unit in (("minimum", "maximum", ""), ("minItems", "maxItems", " items"),
                            ("minLength", "maxLength", " characters")):
        lo, hi = schema.get(low), schema.get(high)
        if lo is not None and hi is not None:
            parts.append(f"{lo} to {hi}{unit}")
        elif hi is not None:
            parts.append(f"at most {hi}{unit}")
        elif lo is not None:
            parts.append(f"at least {lo}{unit}")
    pattern = schema.get("pattern") or (schema.get("items") or {}).get("pattern")
    if pattern:
        parts.append(f"pattern {code(pattern)}")
    items = schema.get("items") or {}
    lo, hi = items.get("minLength"), items.get("maxLength")
    if lo is not None and hi is not None:
        parts.append(f"each {lo} to {hi} characters")
    elif hi is not None:
        parts.append(f"each at most {hi} characters")
    elif lo is not None:
        parts.append(f"each at least {lo} characters")
    return "; ".join(parts)


def describe_arg(schema: dict) -> str:
    text = schema.get("description", "")
    if not text and "anyOf" in schema:
        text = next((o.get("description", "") for o in schema["anyOf"] if o.get("description")), "")
    if not text and schema.get("type") == "array":
        text = (schema.get("items") or {}).get("description", "")
    return text


def kind_line(annotations: dict) -> str:
    if annotations.get("readOnlyHint"):
        return "Read-only. It changes nothing in your account."
    parts = []
    if annotations.get("destructiveHint"):
        parts.append("Changes data you own: it can delete or replace something you created.")
    else:
        parts.append("Creates or updates something in your account.")
    if annotations.get("openWorldHint"):
        parts.append("It sends data to an outside HTTPS address you give.")
    if annotations.get("idempotentHint"):
        parts.append("Repeating the same call has the same effect.")
    return " ".join(parts)


def render_tool(tool: dict, example: str | None, level: str) -> list[str]:
    out = [f"{level} `{tool['name']}`", ""]
    title = tool.get("title") or (tool.get("annotations") or {}).get("title")
    if title:
        out += [f"**{title}.** {kind_line(tool.get('annotations') or {})}", ""]
    about, cost = split_description(tool.get("description", ""))
    if about:
        out += ["What it answers: " + " ".join(about), ""]
    if cost:
        text = " ".join(cost)
        if len(text) > LONG_COST:
            out += ["<details><summary>Credit cost (full price list as the server states it)</summary>", "",
                    text, "", "</details>", ""]
        else:
            out += ["Credit cost: " + text, ""]
    schema = tool.get("inputSchema") or {}
    props = schema.get("properties") or {}
    required = set(schema.get("required") or [])
    if props:
        out += ["| Argument | Type | Required | Allowed values | Description |", "|---|---|---|---|---|"]
        for name, arg in props.items():
            out.append(
                f"| {code(name)} | {cell(type_of(arg))} | {'yes' if name in required else 'no'} "
                f"| {cell(allowed(arg))} | {cell(describe_arg(arg))} |"
            )
        out.append("")
    else:
        out += ["No arguments.", ""]
    if example:
        out += [f"Example question: \"{example}\"", ""]
    return out


def plan_note(org: list[dict]) -> list[str]:
    """What the page says about the dump's plan, taken from the dump itself."""
    units = next((m.group(1) for t in org if (m := UNITS.search(t.get("description", "")))), None)
    lines = [
        "The text below is what the server tells the one connection the dump was made with. Where it",
        "says \"your\", \"this plan\" or \"this key\", it means that connection, so figures that depend",
        "on the plan can differ on yours" + (":" if units else ". See"),
    ]
    if units:
        lines += [f"the dump's `usage` text, for example, gives {units} cost units a minute, and the",
                  "figure for each plan is under"]
    lines.append("[Per-minute load limits](credits-and-limits.md#per-minute-load-limits).")
    return lines


def render(org: list[dict], personal: list[dict], examples: dict[str, str], source: str) -> str:
    personal_names = {t["name"] for t in personal}
    lines = [
        "# Tool reference",
        "",
        "<!-- Generated by scripts/gen_tools.py from the server's tools/list. Do not edit by hand. -->",
        "",
        f"Generated from `{source}`. The server builds its tool list for each connection, so you see only",
        "the tools, datasets and fields your access includes. Some tools appear only when the data they",
        "read is in the current release, and `submit_analysis` only when background runs are switched on.",
        *plan_note(org),
        "",
        "Every price comes from the server's own description. Your assistant reads the same text, so",
        "it can quote prices before it spends credits. See [Credits and limits](credits-and-limits.md)",
        "for how credits work.",
        "",
        "## All tools",
        "",
        "| Tool | What it is | Read-only | Personal access |",
        "|---|---|---|---|",
    ]
    for tool in org:
        title = tool.get("title") or ""
        read_only = "yes" if (tool.get("annotations") or {}).get("readOnlyHint") else "no"
        lines.append(
            f"| [{code(tool['name'])}](#{tool['name']}) | {cell(title)} | {read_only} "
            f"| {'yes' if tool['name'] in personal_names else ''} |"
        )
    defs = next(((t.get("inputSchema") or {}).get("$defs") for t in org if (t.get("inputSchema") or {}).get("$defs")),
                None)
    if defs:
        lines += ["", "## Filters", "",
                  "Tools that take `filters` share one shape: a list of conditions (all must match), or a group.", ""]
        for name in ("condition", "group"):
            node = defs.get(name)
            if not node:
                continue
            lines += [f"A filter {name}:", "", "| Key | Type | Required | Allowed values | Description |",
                      "|---|---|---|---|---|"]
            for key, arg in (node.get("properties") or {}).items():
                required_keys = set(node.get("required") or [])
                lines.append(
                    f"| {code(key)} | {cell(type_of(arg))} | {'yes' if key in required_keys else 'no'} "
                    f"| {cell(allowed(arg))} | {cell(describe_arg(arg))} |"
                )
            lines.append("")
        lines.pop()
    lines += ["", "## Organisation access", "",
              "These tools are offered when you connect with an organisation's API key.", ""]
    for tool in org:
        lines += render_tool(tool, examples.get(tool["name"]), "###")
    if personal:
        lines += [
            "## Personal aggregate access",
            "",
            "A verified personal email gets these tools, with their own descriptions, arguments and",
            "prices. The series by sector and by occupation and state are listed only when the current",
            "release carries their data. Credits come from the personal monthly allowance. See",
            "[Getting started](getting-started.md#personal-email-accounts).",
            "",
        ]
        for tool in personal:
            # Same names as organisation tools: GitHub gives these headings a -1 anchor,
            # so the summary table's links keep pointing at the organisation entries.
            lines += render_tool(tool, None, "###")
    return "\n".join(lines).rstrip() + "\n"


def main(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("tools_json", type=Path)
    parser.add_argument("--examples", type=Path, default=ROOT / "scripts" / "tool_examples.json")
    parser.add_argument("--out", type=Path, default=ROOT / "docs" / "tools.md")
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args(argv)

    raw = args.tools_json.read_text(encoding="utf-8")
    org, personal = load_tools(args.tools_json)
    examples = json.loads(args.examples.read_text(encoding="utf-8"))
    names = {t["name"] for t in org} | {t["name"] for t in personal}
    problems = [f"example for unknown tool: {name}" for name in sorted(set(examples) - names)]
    problems += [f"no example question for tool: {t['name']}" for t in org if t["name"] not in examples]
    try:
        source = args.tools_json.resolve().relative_to(ROOT).as_posix()
    except ValueError:
        source = args.tools_json.name
    text = render(org, personal, examples, source)
    problems += [f"output contains banned character {c!r}" for c in BANNED if c in text]
    for label, body in (("input", raw), ("output", text)):
        problems += [f"{label} contains banned character {c!r}" for c in BANNED if label == "input" and c in body]
        problems += [f"{label} contains a code identifier {m.group(0)!r}" for m in CODE_IDENTIFIER.finditer(body)]
        problems += [f"{label} contains a code class name as a title: {m.group(0)}"
                     for m in CLASS_TITLE.finditer(body)]
    if problems:
        for problem in problems:
            print(problem, file=sys.stderr)
        return 1
    if args.check:
        current = args.out.read_text(encoding="utf-8") if args.out.exists() else ""
        if current != text:
            print(f"{args.out} is out of date; run scripts/gen_tools.py {args.tools_json}", file=sys.stderr)
            return 1
        return 0
    args.out.parent.mkdir(parents=True, exist_ok=True)
    args.out.write_text(text, encoding="utf-8")
    print(f"wrote {args.out} ({len(org)} organisation tools, {len(personal)} personal tools)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
