import os
import subprocess
from google import genai
from google.genai import types


def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs

        if valid_target_dir == False:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_dir) == False:
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if target_dir.endswith("py") == False:
            return f'Error: "{file_path}" is not a Python file'
        

        command = ["python", target_dir]
        if args:
            command.extend(args)

        res = subprocess.run(command, cwd=working_dir_abs, capture_output=True, text=True, timeout= 30)
    
        output = []

        if res.returncode != 0:
            output.append(f"Process exited with code {res.returncode}")
        if not res.stdout and not res.stderr:
            output.append("No output produced")
        if res.stdout:
            output.append(f"STDOUT:\n{res.stdout}")
        if res.stderr:
            output.append(f"STDERR:\n{res.stderr}")
        return "\n".join(output)

    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_files_info = types.FunctionDeclaration(
    name="run_python_file",
    description="Run files in a specified directory relative to the working directory, providing file size and directory status",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to run files from, relative to the working directory (default is the working directory itself)",
            ),
             "args": types.Schema(
                type=types.Type.ARRAY, items= types.Schema(type=types.Type.STRING),
                description="Array of values to use in argument",
            ),
        }, required = ["file_path", "args"]
    ),
)