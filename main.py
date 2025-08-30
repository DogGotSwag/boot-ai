import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
import sys
from functions.get_files_info import schema_get_files_info  
from functions.get_file_content import schema_get_files_content
from functions.run_python import schema_run_python
from functions.write_file_content import schema_write_file

load_dotenv()

api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key = api_key)

available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_get_files_content,
        schema_run_python,
        schema_write_file,
    ]
)


def main():
    messages = [
        types.Content(role="user", parts=[types.Part(text=sys.argv[1])]),
    ]   
    system_prompt = """
        You are a helpful AI coding agent.

        When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

        - List files and directories
        - Read file contents
        - Execute Python files with optional arguments
        - Write or overwrite files

        All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
        """
    res = client.models.generate_content(
        model="gemini-2.0-flash-001",
        contents=messages,
        config=types.GenerateContentConfig(system_instruction=system_prompt,
            tools=[available_functions]
        )
    )

    if len(res.function_calls) != 0:
        for call in res.function_calls:
            print(f"Calling function: {call.name}({call.args})")
    else:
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
    