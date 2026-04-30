from openai import OpenAI

client = OpenAI(api_key="YOUR_OPENAI_API_KEY")

def analyze_commit_ai(message, diff):
    prompt = f"""
    Analyze this commit:

    Message: {message}
    Diff: {diff}

    Classify as:
    - feature
    - bug fix
    - refactor

    Also give a short user-friendly summary.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content
