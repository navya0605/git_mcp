import requests
from config import GITHUB_TOKEN

OWNER = "navya0605"
REPO = "git_mcp"

def fetch_pull_requests():
    print("📦 Fetching pull requests from GitHub...")

    url = f"https://api.github.com/repos/{OWNER}/{REPO}/pulls"

    headers = {
        "Authorization": f"token {GITHUB_TOKEN}"
    }

    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        print("❌ Failed to fetch PRs:", response.json())
        return []

    prs = response.json()
    result = []

    for pr in prs:
        pr_number = pr["number"]

        # 🔥 NEW: fetch files in that PR
        files_url = f"https://api.github.com/repos/{OWNER}/{REPO}/pulls/{pr_number}/files"
        files_response = requests.get(files_url, headers=headers)

        if files_response.status_code != 200:
            continue

        files = files_response.json()

        code_changes = []
        for file in files:
            code_changes.append({
                "filename": file["filename"],
                "patch": file.get("patch", "")
            })

        result.append({
            "id": pr_number,
            "title": pr["title"],
            "changes": code_changes
        })

    return result