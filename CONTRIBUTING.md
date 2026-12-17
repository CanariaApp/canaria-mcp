# Contributing

Thanks for helping improve these docs. Fixes for typos, unclear steps and setup notes for new MCP clients are welcome as pull requests. For anything else, please open an issue first.

## Writing style

- Plain, friendly, short sentences.
- No em dashes.
- Every number must match what the server and [decanaria.com](https://decanaria.com) state. Do not add claims about features the server does not have.

## Regenerating the tool reference

`docs/tools.md` is generated. Do not edit it by hand. It is built from a JSON dump of the server's `tools/list` answer, so the arguments and prices in the docs always match what the server says.

1. Get a fresh `tools/list` dump and save it as `scripts/data/tools-list.json`. Any of these shapes works:
   - the `tools/list` result, `{"tools": [...]}`
   - the full JSON-RPC response, `{"result": {"tools": [...]}}`
   - both access types, `{"organisation": {"tools": [...]}, "personal": {"tools": [...]}}`
2. If a tool was added, add one example question for it to `scripts/tool_examples.json`.
3. Run:

   ```sh
   python3 scripts/gen_tools.py scripts/data/tools-list.json
   ```

4. Commit the dump, the examples and `docs/tools.md` together.

To check that `docs/tools.md` is up to date without writing it:

```sh
python3 scripts/gen_tools.py scripts/data/tools-list.json --check
```

The script needs only Python 3 (standard library). It fails when a tool has no example question, when an example names a tool that does not exist, or when the output would contain an em dash.

The tool list differs by access: each connection sees only the tools, datasets and fields its licence includes. Generate the docs from a dump made with full access, so every tool appears.
