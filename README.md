# IndiaTravelRegister MCP

Official hosted [Model Context Protocol](https://modelcontextprotocol.io/) server.

- MCP URL: `https://indiatravelregister.com/mcp`
- Transport: Streamable HTTP
- Auth: No key. Free.
- Docs: https://indiatravelregister.com
- Guide: https://indiatravelregister.com/llms.txt
- OpenAPI / API: https://indiatravelregister.com/openapi.json
- Live version: 1.0.0

## Connect

```json
{
  "mcpServers": {
    "indiatravelregister": {
      "url": "https://indiatravelregister.com/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http indiatravelregister https://indiatravelregister.com/mcp
```

## What it does

Free MCP for Indian hotels, homestays, cabs and travel agents, with direct email enquiries. No key. v1.0.0.

This repository is a listing and starter wrapper. The server itself runs at the URL above.

## Registry

Official MCP Registry name: `com.indiatravelregister/mcp`
