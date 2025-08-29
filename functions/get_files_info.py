import os
from google.genai import types


def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(working_directory, directory))
    try:
        if not abs_file_path.startswith(abs_working_dir):
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
        data = list(map( lambda x: f" - {x}: file_size={os.path.getsize(os.path.join(abs_file_path, x))} bytes, is_dir={os.path.isdir(os.path.join(abs_file_path, x))}",
        os.listdir(abs_file_path)))
        return "\n".join(data)
    
    except Exception as e:
        return f"Error encountered getting directory info: {e}"
    

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)