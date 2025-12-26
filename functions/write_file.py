import os
from google.genai import types

def write_file(working_directory, file_path, content):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
        if valid_target_dir is False:
            return f'Error: Cannot write to "{target_dir}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_dir):
            return f'Error: Cannot write to "{target_dir}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_dir), exist_ok=True)
        
        with open(target_dir,"w") as f:
            f.write(content)
        
        return f'Successfully wrote to "{target_dir}" ({len(content)} characters written)'
        
    except Exception as e:
        return f'Error: writing to file:{e}'
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Takes in a file path and then writes to it with the provided content",
    parameters=types.Schema(
        required=["file_path","content"],
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Directory path to find the file from, relative to the working directory (default is the working directory itself)",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text to be written to the file found from file_path"
            ),
        },
    ),
)