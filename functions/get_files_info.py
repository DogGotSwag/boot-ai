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
    

