import os
from google.genai import types

def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, file_path))
    try:
        if not abs_file_path.startswith(abs_working_dir):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(abs_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        MAX_CHARS = 10000
        all = ""
        with open(abs_file_path, "r") as f:
            all += f.read(MAX_CHARS)
        if len(all) >= 10000:
            all += f'\n[...File "{file_path}" truncated at 10000 characters].'
        return all

    except Exception as e:
        return f"Error encountered: {e}"
    

schema_get_files_content = types.FunctionDeclaration(
    name="get_files_content",
    description="Lists file contents in the specified filepath, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "filepath": types.Schema(
                type=types.Type.STRING,
                description="The filepath to list file contents from, relative to the working directory. If not provided, function will return a not found error string.",
            ),
        },
    ),
)