"""Starter helper for the hosted IndiaTravelRegister MCP server."""

MCP_URL = "https://indiatravelregister.com/mcp"
DOCS = "https://indiatravelregister.com"


def main() -> None:
    print("IndiaTravelRegister is a hosted MCP server.")
    print("Add this URL in Claude, ChatGPT, Cursor or any Streamable HTTP client:")
    print(MCP_URL)
    print("Docs:", DOCS)


if __name__ == "__main__":
    main()
