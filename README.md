# MCP Connector Pack
40 sanitized MCP servers for Claude Desktop/Code, Gemini CLI, Codex, Muse. No secrets: keyed servers use REPLACE_WITH_KEY placeholders.
Install: `python3 install.py claude|gemini|codex` (backs up config, keyless only; `--all` after adding keys).
ChatGPT/Perplexity (cloud): add remote https://profrank-mcp.playfirsties.workers.dev/mcp and https://public-records-mcp.playfirsties.workers.dev/mcp in connector settings.
Smoke-tested 2026-12-26 on macOS: see SMOKE.md. OAuth/keyed servers need your own login/key on first use.
