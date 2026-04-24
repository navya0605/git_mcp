from github.github_client import fetch_pull_requests

def main():
    print("🚀 Starting AI Code Review Agent...\n")

    prs = fetch_pull_requests()

    # 🔍 Debug: check what we received from GitHub
    print("DEBUG PRS:", prs)

    # ❗ If no PRs found
    if not prs:
        print("\n⚠️ No open pull requests found.")
        return

    # ✅ Process each PR
    for pr in prs:
        print(f"\n🔹 PR #{pr['id']} - {pr['title']}")

        if not pr.get("changes"):
            print("No file changes found.")
            continue

        for change in pr["changes"]:
            print(f"\n📄 File: {change['filename']}")

            if change["patch"]:
                print("Code changes:")
                print(change["patch"])
            else:
                print("No diff available.")

if __name__ == "__main__":
    main()