# ============================================
# IMPORTS
# ============================================

import os
import json
import requests
from dotenv import load_dotenv
from fastmcp import FastMCP


# ============================================
# SETUP
# ============================================

# Load .env file so os.getenv() works
load_dotenv()

# Read token and username from .env file
GITHUB_TOKEN    = os.getenv("GITHUB_TOKEN")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")

# Base URL for all GitHub API requests
GITHUB_BASE_URL = "https://api.github.com"

# These headers go with every request
# Authorization → tells GitHub who we are
# Accept → tells GitHub to respond in JSON
HEADERS = {
    "Authorization": f"Bearer {GITHUB_TOKEN}",
    "Accept": "application/vnd.github.v3+json"
}

# Create MCP server
mcp = FastMCP("github-assistant")


# ============================================
# HELPER FUNCTION
# ============================================

def call_github_api(endpoint):
    """
    Calls GitHub API and returns JSON response.
    endpoint example: "/users/mhd-faraz/repos"
    """
    # Build full URL
    # example: "https://api.github.com/users/mhd-faraz/repos"
    url = f"{GITHUB_BASE_URL}{endpoint}"

    # Send request to GitHub
    response = requests.get(url, headers=HEADERS)

    # If something went wrong return error
    if response.status_code != 200:
        return {"error": f"GitHub API error: {response.status_code}"}

    # Return JSON response
    return response.json()


# ============================================
# TOOL 1: get_my_repos
# ============================================

@mcp.tool()
def get_my_repos() -> str:
    """
    Get all GitHub repositories of the user.
    Use this when user asks about their repositories,
    how many repos they have, or list of projects.
    """
    endpoint = f"/users/{GITHUB_USERNAME}/repos"
    data = call_github_api(endpoint)

    # Return error if API call failed
    if "error" in data:
        return json.dumps(data)

    # Extract only relevant fields
    # GitHub sends too much data — Claude needs only key info
    repos = []
    for repo in data:
        repos.append({
            "name":        repo["name"],
            "description": repo["description"],
            "language":    repo["language"],
            "stars":       repo["stargazers_count"],
            "url":         repo["html_url"],
            "created_at":  repo["created_at"]
        })

    return json.dumps(repos)


# ============================================
# TOOL 2: get_repo_details
# ============================================

@mcp.tool()
def get_repo_details(repo_name: str) -> str:
    """
    Get detailed information about a specific repository.
    Use this when user asks about a specific repo,
    what a particular project does, or repo stats.
    repo_name: exact name of the repository
    """
    endpoint = f"/repos/{GITHUB_USERNAME}/{repo_name}"
    data = call_github_api(endpoint)

    if "error" in data:
        return json.dumps(data)

    # Extract important details only
    details = {
        "name":        data["name"],
        "description": data["description"],
        "language":    data["language"],
        "stars":       data["stargazers_count"],
        "forks":       data["forks_count"],
        "open_issues": data["open_issues_count"],
        "created_at":  data["created_at"],
        "updated_at":  data["updated_at"],
        "url":         data["html_url"]
    }

    return json.dumps(details)


# ============================================
# TOOL 3: get_recent_commits
# ============================================

@mcp.tool()
def get_recent_commits(repo_name: str, limit: int = 5) -> str:
    """
    Get recent commits from a repository.
    Use this when user asks what changes were made,
    recent activity, or commit history.
    repo_name: name of the repository
    limit: how many commits to return (default 5)
    """
    endpoint = f"/repos/{GITHUB_USERNAME}/{repo_name}/commits"
    data = call_github_api(endpoint)

    if "error" in data:
        return json.dumps(data)

    # Take only 'limit' number of commits
    commits = []
    for commit in data[:limit]:
        commits.append({
            "message": commit["commit"]["message"],
            "author":  commit["commit"]["author"]["name"],
            "date":    commit["commit"]["author"]["date"],
            "url":     commit["html_url"]
        })

    return json.dumps(commits)


# ============================================
# TOOL 4: get_language_stats
# ============================================

@mcp.tool()
def get_language_stats(repo_name: str) -> str:
    """
    Get programming languages used in a repository.
    Use this when user asks what languages are used,
    tech stack of a project, or language breakdown.
    repo_name: name of the repository
    """
    endpoint = f"/repos/{GITHUB_USERNAME}/{repo_name}/languages"
    data = call_github_api(endpoint)

    if "error" in data:
        return json.dumps(data)

    # GitHub already returns clean format
    # example: {"Python": 1234, "JavaScript": 567}
    return json.dumps(data)


# ============================================
# START SERVER
# ============================================

if __name__ == "__main__":
    print("GitHub MCP Server starting...")
    print(f"GitHub User: {GITHUB_USERNAME}")
    print("Tools: get_my_repos, get_repo_details,")
    print("       get_recent_commits, get_language_stats")
    mcp.run()