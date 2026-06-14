# MCP GitHub Assistant

A Model Context Protocol (MCP) server that connects
Claude Desktop to GitHub API for real-time repository insights.

## What it does
Ask Claude natural language questions about your GitHub:
- "How many repositories do I have?"
- "Tell me about my MCP-SQLITE-PROJECT repo"
- "What are recent commits in my project?"
- "What languages did I use in this repo?"

## Project Structure
mcp-github-project/
├── mcp_server.py      # MCP server with 4 tools
├── .env               # GitHub token (not pushed to GitHub)
├── .env.example       # Template for .env file
└── .gitignore         # Ignored files list

## Tools Available
- get_my_repos — List all your repositories
- get_repo_details — Details of a specific repo
- get_recent_commits — Recent commit history
- get_language_stats — Languages used in a repo

## Setup

### 1. Clone the repository
git clone https://github.com/mhd-faraz/MCP-Github-Project.git
cd MCP-Github-Project

### 2. Create virtual environment
python3 -m venv venv
source venv/bin/activate

### 3. Install dependencies
pip3 install fastmcp requests python-dotenv

### 4. Create .env file
cp .env.example .env
Add your GitHub token in .env file:
GITHUB_TOKEN=your_token_here
GITHUB_USERNAME=your_username_here

### 5. Configure Claude Desktop
Add to claude_desktop_config.json:
{
  "mcpServers": {
    "github-assistant": {
      "command": "/path/to/venv/bin/python3",
      "args": ["/path/to/mcp_server.py"]
    }
  }
}

### 6. Restart Claude Desktop and ask:
"How many GitHub repos do I have?"

## Built with
- FastMCP
- GitHub REST API
- Python Requests
- Claude Desktop