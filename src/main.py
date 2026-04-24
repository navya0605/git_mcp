from github.github_client import fetch_pull_requests
from claude.claude_client import review_code

def main():
    print("🚀 Starting AI Code Review Agent...\n")

    prs = fetch_pull_requests()

    # 🔍 Debug (you can remove later)
    print("DEBUG PRS:", prs)

    # ❗ No PRs case
    if not prs:
        print("\n⚠️ No open pull requests found.")
        return

    # 🔁 Process each PR
    for pr in prs:
        print(f"\n🔹 PR #{pr['id']} - {pr['title']}")

        if not pr.get("changes"):
            print("No file changes found.")
            continue

        for change in pr["changes"]:
            print(f"\n📄 File: {change['filename']}")

            if change.get("patch"):
                print("\n📌 Code Changes:")
                print(change["patch"])

                # 🤖 AI Review
                review = review_code(change["patch"])

                print("\n🧠 AI Review:")
                print(review)
            else:
                print("No diff available.")

    print("\n✅ Review process completed.")


if __name__ == "__main__":
    main()