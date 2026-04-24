from github.github_client import fetch_pull_requests
from claude.claude_client import review_code
from memory.memory_store import store_review

def main():
    print("🚀 Starting AI Code Review Agent...\n")

    prs = fetch_pull_requests()

    for pr in prs:
        review = review_code(pr["code"])
        store_review(review)

if __name__ == "__main__":
    main()