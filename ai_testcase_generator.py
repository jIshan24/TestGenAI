# ai_testcase_generator.py
import os
import sys
from dotenv import load_dotenv

# Choose correct client (supports both openai versions)
try:
    from openai import OpenAI
    OPENAI_NEW = True
except Exception:
    import openai
    OPENAI_NEW = False

from prompt_templates import build_prompt, clean_gherkin

load_dotenv()
API_KEY = os.getenv("OPENAI_API_KEY")
if not API_KEY:
    print("ERROR: Set OPENAI_API_KEY in .env or environment.")
    sys.exit(1)

if OPENAI_NEW:
    client = OpenAI(api_key=API_KEY)
else:
    openai.api_key = API_KEY

def generate(user_story: str, model: str = "gpt-4o-mini", temperature: float = 0.2):
    prompt = build_prompt(user_story)
    if OPENAI_NEW:
        response = client.chat.completions.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=800
        )
        text = response.choices[0].message.content
    else:
        response = openai.ChatCompletion.create(
            model=model,
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature,
            max_tokens=800
        )
        text = response.choices[0].message['content']

    return clean_gherkin(text)

def main():
    print("=== AI Test Case Generator (CLI) ===")
    print("Enter a user story (press Enter twice when done):\n")
    lines = []
    while True:
        line = input()
        if not line.strip():
            break
        lines.append(line)
    user_story = "\n".join(lines).strip()
    if not user_story:
        print("No input provided.")
        return

    print("\nGenerating test cases...\n")
    try:
        result = generate(user_story)
        print(result)
    except Exception as e:
        print("Error while generating:", e)

if __name__ == "__main__":
    main()
