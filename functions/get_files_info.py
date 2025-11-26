import os
from google.genai import types

def get_files_info(working_directory, directory="."):

    try:
    
        file_path = os.path.join(working_directory, directory)
    
        if not os.path.abspath(file_path).startswith(os.path.abspath(working_directory)):
            raise Exception(f'Error: Cannot list "{directory}" as it is outside the permitted working directory')
        if not os.path.isdir(file_path):
            raise Exception(f'Error: "{directory}" is not a directory')

        contents = os.listdir(file_path)
        info = []
        for item in contents:
            info.append(f'- {item}: file_size={os.path.getsize(os.path.join(file_path,item))} bytes, is_dir={os.path.isdir(os.path.join(file_path,item))}')
        
        return '\n'.join(info)

    except Exception as e:
        return e
    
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