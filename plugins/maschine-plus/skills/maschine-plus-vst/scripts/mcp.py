#!/usr/bin/env python3
"""Calls the tools of Maschine's MCP server on a Maschine+ (Settings > SYSTEM > ADVANCED > MCP Server must be on).

  mcp.py tools [filter]                    list the tools
  mcp.py schema <tool>                     a tool's arguments: name, type, required, description
  mcp.py call <tool> ['<json arguments>']  call one; prints the text result
  mcp.py screenshot <file.png>             get_hardware_screenshot, saved on this machine
  mcp.py version                           the running Maschine's version as the resource folders name it (3.7.3)

MASCHINE_MCP=http://<host>:3019/mcp overrides the endpoint. The skills maschine-plus-mcp, maschine-plus-ui-ux and
maschine-plus-vst each carry this same file, so that each works on its own: change all three copies together.
"""
import atexit, base64, json, os, sys, urllib.request

URL = os.environ.get("MASCHINE_MCP", "http://maschine-plus.local:3019/mcp")
# macOS 15 and later can keep a program off the local network; Apple's own Python is let through
LOCAL_NETWORK = ("On macOS, \"No route to host\" to a device that is on usually means the Local Network "
                 "setting (System Settings > Privacy & Security > Local Network) keeps this Python off the "
                 "network: allow the app you run it from there, or run the script with /usr/bin/python3.")
_session = None
_id = 0


# End the session on exit. The server keeps each session for 30 minutes after its last request and refuses new
# ones with "503 Session limit reached" while 1024 are open: a script that calls this helper in a loop gets there.
@atexit.register
def _close_session():
    if _session:
        try:
            urllib.request.urlopen(urllib.request.Request(URL, method="DELETE", headers={"Mcp-Session-Id": _session}),
                                   timeout=5)
        except Exception:
            pass


def rpc(method, params=None, notification=False):
    global _session, _id
    body = {"jsonrpc": "2.0", "method": method}
    if params is not None:
        body["params"] = params
    if not notification:
        _id += 1
        body["id"] = _id
    headers = {"Content-Type": "application/json", "Accept": "application/json, text/event-stream"}
    if _session:
        headers["Mcp-Session-Id"] = _session
    request = urllib.request.Request(URL, json.dumps(body).encode(), headers)
    try:
        with urllib.request.urlopen(request, timeout=660) as response:
            _session = response.headers.get("Mcp-Session-Id") or _session
            text = response.read().decode("utf-8", "replace")
    except (ConnectionError, urllib.error.URLError, OSError) as error:
        sys.exit(f"No answer from {URL} ({error}): is MCP Server on in Settings > SYSTEM > ADVANCED?"
                 + (" " + LOCAL_NETWORK if sys.platform == "darwin" and "No route to host" in str(error) else ""))
    if notification or not text.strip():
        return None
    if text.lstrip().startswith("{"):
        message = json.loads(text)
    else:  # server-sent events: the last data line with our id
        message = None
        for line in text.splitlines():
            if line.startswith("data:"):
                candidate = json.loads(line[5:])
                if candidate.get("id") == body.get("id"):
                    message = candidate
        if message is None:
            sys.exit(f"No response in: {text[:300]}")
    if "error" in message:
        sys.exit(f"MCP error: {message['error']}")
    return message["result"]


def connect():
    result = rpc("initialize", {"protocolVersion": "2025-03-26", "capabilities": {},
                                "clientInfo": {"name": "maschine-plus", "version": "1"}})
    rpc("notifications/initialized", notification=True)
    return result


def call(tool, arguments=None):
    result = rpc("tools/call", {"name": tool, "arguments": arguments or {}})
    texts = [c["text"] for c in result.get("content", []) if c.get("type") == "text"]
    images = [base64.b64decode(c["data"]) for c in result.get("content", []) if c.get("type") == "image"]
    if result.get("isError"):
        sys.exit("Tool error: " + "\n".join(texts))
    return texts, images


def main():
    args = sys.argv[1:]
    if not args:
        sys.exit(__doc__)
    info = connect()
    if args[0] == "version":  # serverInfo carries the version with the build, e.g. "3.7.3 Dev"
        print(info.get("serverInfo", {}).get("version", "").split(" ")[0])
    elif args[0] == "tools":
        for tool in rpc("tools/list")["tools"]:
            if len(args) < 2 or args[1].lower() in tool["name"].lower():
                print(f"{tool['name']}: {tool.get('description', '')}")
    elif args[0] == "schema" and len(args) > 1:
        tool = next((t for t in rpc("tools/list")["tools"] if t["name"] == args[1]), None)
        if not tool:
            sys.exit(f"No tool {args[1]}; mcp.py tools {args[1]} lists the ones with that in their name.")
        print(f"{tool['name']}: {tool.get('description', '')}")
        schema = tool.get("inputSchema", {})
        required = set(schema.get("required", []))

        def show(properties, required, indent):
            for name, prop in properties.items():
                kind = prop.get("type", "any") + (f" {prop['enum']}" if "enum" in prop else "")
                print(f"{indent}{name} ({kind}{', required' if name in required else ''}): {prop.get('description', '')}")
                inner = prop.get("items", prop) if prop.get("type") == "array" else prop
                if inner.get("properties"):
                    show(inner["properties"], set(inner.get("required", [])), indent + "    ")

        show(schema.get("properties", {}), required, "  ")
        if not schema.get("properties"):
            print("  (no arguments)")
    elif args[0] == "call":
        texts, images = call(args[1], json.loads(args[2]) if len(args) > 2 else None)
        print("\n".join(texts) + (f"\n({len(images)} image(s) not shown)" if images else ""))
    elif args[0] == "screenshot":
        texts, images = call("get_hardware_screenshot")
        if not images:
            sys.exit("No image: " + "\n".join(texts))
        with open(args[1], "wb") as file:
            file.write(images[0])
        print("\n".join(texts), "->", args[1])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
