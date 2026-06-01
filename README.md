# test-repo

## MCP Servers

This project ships a [`.mcp.json`](./.mcp.json) configuration for use with
Claude Code (and other MCP-aware clients).

### emailbison

An HTTP MCP server hosted at `https://mcp.emailbison.com/mcp`.

To use it, replace the placeholder values in `.mcp.json`:

| Placeholder        | Replace with                                      |
| ------------------ | ------------------------------------------------- |
| `YOUR_API_KEY`     | Your EmailBison API key (sent as a Bearer token). |
| `YOUR_INSTANCE_URL`| Your EmailBison instance URL.                     |

> **Note:** Do not commit real API keys. Keep the placeholders in the
> committed file and supply secrets locally (e.g. via an untracked override
> or your client's secret management).
