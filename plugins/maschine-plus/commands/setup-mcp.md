---
description: Register the MCP server of Maschine on a Maschine+ with Claude Code.
argument-hint: [host]
---

Register Maschine's MCP server on a Maschine+ so Claude Code can call its tools directly.

1. Host: use `$1` if given (a host name or an IP address, without `http://` and without a port); otherwise
   `maschine-plus.local`. The URL is `http://<host>:3019/mcp`.
2. Check that the server answers:
   ```
   curl -s -o /dev/null -m 5 -w '%{http_code}' http://<host>:3019/
   ```
   Any HTTP status means the server is up (it answers `404` on `/`). `000` means it cannot be reached: tell the user
   to switch on **MCP Server** under Settings > SYSTEM > ADVANCED on the device, and, if `maschine-plus.local` does
   not resolve, to run the command again with the address that page shows. Register it anyway only if the user
   wants to.
3. Run `claude mcp get maschine-plus`. If a server of that name exists with the same URL, say so and stop. If its URL
   differs, ask the user whether to replace it (`claude mcp remove maschine-plus --scope <the scope it reports>`,
   then step 4) or keep it.
4. Run:
   ```
   claude mcp add --transport http --scope user maschine-plus http://<host>:3019/mcp
   ```
5. Confirm to the user:
   - the server name (`maschine-plus`) and the URL used;
   - that the tools are there in the next Claude Code session;
   - that the server has no authentication, so MCP Server should be on only on networks they trust;
   - if the host is not `maschine-plus.local`: the skills' scripts take the same address from
     `MASCHINE_MCP=http://<host>:3019/mcp`.
