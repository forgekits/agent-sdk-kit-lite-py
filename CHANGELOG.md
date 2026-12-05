# Changelog

## 0.1.1 (5 December 2026)

Fixes after a second independent review:

- Calculator: unary minus now binds looser than `^` (`-2 ^ 2` is -4, it was 4); complex results, `0 ^ -1` and deeply nested input raise `CalculatorError` instead of leaking other exceptions; results are shown with 15 significant digits (`108.1`, not `108.10000000000001`); numbers in exponent notation are accepted.
- `.env` loader: accepts a UTF-8 BOM, rejects a non-UTF-8 file (for example UTF-16 from PowerShell 5.1) with a clear `ConfigError`, strips quotes when a comment follows the value, and lets a blank environment variable fall back to the file.
- `strict_mcp_config=True`: MCP servers configured on the host are ignored.
- CLI: one text block per line; `agent-kit -- "<prompt>"` for prompts that start with a dash; `LOG_LEVEL` is case-insensitive.
- `save_note` is annotated as additive (`destructiveHint=False`); `search_notes` with a limit of 0 returns nothing.
- `kit_tools()`, `create_audit_hook` and `ModelCost` are exported; the package ships `py.typed`.
- README: both code examples now run and pass `mypy --strict`; corrected line count and wording; new notes on Windows encodings. SECURITY: what the kit does not do about logs, environment and prompts.
- CI: Python 3.10, 3.13, 3.14 and 3.15; current action versions.

## 0.1.0 (22 November 2026)

First public version.


- Validated configuration from environment variables, standard library only.
- In-process MCP server with three tools: `calculate`, `save_note`, `search_notes`.
- `run_agent()` wrapper with locked-down SDK options, audit hook and run summary.
- CLI: `agent-kit "<prompt>"`.
- Unit tests with no API calls; opt-in integration test.
- `.env` loader, API-key guard in `run_agent()`, `extra_tools`, clearer SDK-error reporting, fuller CLI help.
- CI on Linux and Windows, Python 3.10 and 3.13.
