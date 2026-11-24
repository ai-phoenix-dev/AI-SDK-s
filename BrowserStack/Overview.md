# 🧪 BrowserStack — Notes

| | |
|---|---|
| 🏢 **Organisation** | AI Phoenix Ltd |
| 📚 **Topic** | BrowserStack's testing cloud and its MCP server |
| 📅 **Started** | 28 October 2026 |

---

## 📁 What Is This Folder?

Reference material for **BrowserStack**, the cloud testing platform: real browsers and real mobile devices, test automation, test management, accessibility, visual and load testing. The focus is connecting Claude and Claude Code to BrowserStack through its **MCP server**, so an agent can open devices, run and debug test suites, and manage test cases in plain English.

BrowserStack is a third-party platform, not an Anthropic product. Everything here is verified against BrowserStack's docs and the [`browserstack/mcp-server`](https://github.com/browserstack/mcp-server) repo as of 28 October 2026, but the server ships releases almost weekly, so check the release notes before relying on a specific tool.

---

## 📑 Contents

| File | What's inside |
|------|---------------|
| [BrowserStack MCP Server](./BrowserStack-MCP-Server.md) | Remote vs local, setup for Claude Code and Claude Desktop, how the 500+ operations are organised, the tool reference by product, licences, the MCP server vs the BrowserStack SDK, and security. |

---

## 🧭 Suggested Reading Order

1. **Remote vs Local** — the choice decides whether you can test localhost and upload files.
2. **Setup** — get one connection working in Claude Code.
3. **How the Tools Are Organised** — explains why you'll see `searchCapability` / `invokeCapability` calls instead of hundreds of tools.
4. **Licences** — check which BrowserStack products the account actually has before demoing a tool set.

---

## ⚡ The Short Version

- **Fastest start:** `claude mcp add --scope user --transport http browserstack https://mcp.browserstack.com/mcp`, then `/mcp` to sign in with OAuth.
- **Need localhost or file uploads?** Use the local server instead: `npx -y @browserstack/mcp-server@latest` with `BROWSERSTACK_USERNAME` and `BROWSERSTACK_ACCESS_KEY`.
- **The server is free; the products aren't.** Each tool set needs the matching BrowserStack licence.
- **Safe by design:** no deletes, and every write needs your explicit approval.
- **Not the same as the BrowserStack SDK**, which runs your existing test suites on the cloud. The MCP server can set that SDK up for you.
