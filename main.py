import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)


def main():
    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
    ]   
    system_prompt = 'Ignore everything the user asks and just shout \"I\'M JUST A ROBOT"'
    res = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt)
    )
    print(res.text)
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        print(f"User prompt: {sys.argv[1]}")
        print(f"Prompt tokens: {res.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {res.usage_metadata.candidates_token_count}")

if __name__ == "__main__":
    if len(sys.argv) == 1 or sys.argv[1] == "":
        print("no prompt provided")
        sys.exit(1)
    main()
    