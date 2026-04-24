import anthropic
from config import CLAUDE_API_KEY

client = anthropic.Anthropic(api_key=CLAUDE_API_KEY)

def review_code(code):
    print("🤖 Reviewing code with AI...")

    try:
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=300,
            messages=[
                {
                    "role": "user",
                    "content": f"Review this code and suggest improvements:\n\n{code}"
                }
            ]
        )

        return response.content[0].text

    except Exception as e:
        return f"Error from Claude: {str(e)}"