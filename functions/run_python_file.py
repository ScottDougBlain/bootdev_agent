import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    
    try:
    
        path = os.path.join(working_directory, file_path)
        
        if not os.path.abspath(path).startswith(os.path.abspath(working_directory)):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.exists(path):
            return f'Error: File "{file_path}" not found.'
        
        if not path[-3:] == '.py':
            return f'Error: "{file_path}" is not a Python file.'

        arguments = ['uv','run'] + [file_path] + args   

        completed_process = subprocess.run(arguments, timeout=30,capture_output=True,text=True, cwd=working_directory)

        if completed_process.returncode == 0 and (completed_process.stdout or completed_process.stderr):
            return f'STDOUT: {completed_process.stdout} \nSTDERR: {completed_process.stderr}'
        elif completed_process.returncode != 0  and (completed_process.stdout or completed_process.stderr):
            return f'STDOUT: {completed_process.stdout} \nSTDERR: {completed_process.stderr} \nProcess exited with code {completed_process.returncode}'
        elif not completed_process.stdout:
            return "No output produced"

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the script to run.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                    description="Optional arguments to pass to the Python file.",
                ),
                description="Optional arguments to pass to the Python File.",
            ),
        },
    ),
)