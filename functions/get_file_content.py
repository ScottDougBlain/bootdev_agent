import os
from google.genai import types

def get_file_content(working_directory, file_path):

    try:
    
        path = os.path.join(working_directory, file_path)
        
        if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
            raise Exception(f"Error: Cannot read '{file_path}' as it is outside the permitted working directory")
        if not os.path.isfile(path):
            raise Exception(f"Error: File not found or is not a regular file: '{file_path}'")

        contents = open(path).read()
        if len(contents) > 10000:
            contents = contents[0:10000]
            flag = '[...File "{file_path}" truncated at 10000 characters]'
            return(contents+flag)
        else:
             return contents

    except Exception as e:
        return e
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Show the content of the given file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The file from which to show content.",
            ),
        },
    ),
)