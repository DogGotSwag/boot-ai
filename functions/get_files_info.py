import os
import subprocess

def get_files_info(working_directory, directory="."):
    try:
        if directory.startswith('..'):
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
        if os.path.join(working_directory, directory) == directory:
            return f'    Error: Cannot list "{directory}" as it is outside the permitted working directory'
        abs = os.path.join(working_directory, directory)
        data = list(map( lambda x: f" - {x}: file_size={os.path.getsize(os.path.join(abs, x))} bytes, is_dir={os.path.isdir(os.path.join(abs, x))}",
        os.listdir(abs)))
        return "\n".join(data)
    
    except Exception as e:
        return f"Error encountered: {e}"
    

def get_file_content(working_directory, file_path):
    try:
        joined = os.path.join(working_directory, file_path)
        if file_path.startswith('..'):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if joined == file_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        if not os.path.isfile(joined):
            return f'Error: File not found or is not a regular file: "{file_path}"'
        MAX_CHARS = 10000
        all = ""
        with open(joined, "r") as f:
            all += f.read(MAX_CHARS)
        if len(all) >= 10000:
            all += f'\n[...File "{file_path}" truncated at 10000 characters].'
        return all

    except Exception as e:
        return f"Error encountered: {e}"
    

def write_file(working_directory, file_path, content):
    try:
        joined = os.path.join(working_directory, file_path)
        if file_path.startswith('..'):
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        if joined == file_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(os.path.dirname(joined)):
            os.makedirs(os.path.dirname(joined), exist_ok=True)


        with open(joined, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as e:
        return f"Error encountered: {e}"
