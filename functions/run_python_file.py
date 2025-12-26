import os
import subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=None):
    try:
    
        working_dir_abs = os.path.abspath(working_directory)
        abs_file_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, abs_file_path]) == working_dir_abs
    
        if not valid_target_dir:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(abs_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
    
        if not abs_file_path.endswith('.py'):
            return f'Error: "{file_path}" is not a Python file'
    
        command = ["python", abs_file_path]
        if args:
            command.extend(args)
        completed_process = subprocess.run(command,cwd=working_dir_abs,capture_output=True,text=True,timeout=30)
        
        output_parts = []

        # 1. Non‑zero exit code
        if completed_process.returncode != 0:
            output_parts.append(f"Process exited with code {completed_process.returncode}")

        # 2. No output at all
        if not completed_process.stdout and not completed_process.stderr:
            output_parts.append("No output produced")

        # 3. STDOUT
        if completed_process.stdout:
            output_parts.append(f"STDOUT:\n{completed_process.stdout}")

        # 4. STDERR
        if completed_process.stderr:
            output_parts.append(f"STDERR:\n{completed_process.stderr}")

        result_string = "\n".join(output_parts)
        
        return result_string
        
    except Exception as e:
        return f"Error: executing Python file: {e}"
    
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a python file from the file path within the working directory. May also accept additional argument for the function that it is going to call",
    parameters=types.Schema(
        required=["file_path"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to find the file from, relative to the working directory (default is the working directory itself)",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(
                    type=types.Type.STRING,
                ),
                description="Additional arguments that can be passed to the function"
            ),
        },
    ),
)
    