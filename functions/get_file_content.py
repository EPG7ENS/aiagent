import os
from google.genai import types

def get_file_content(working_directory, file_path):
    try:
        
        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
    
        if valid_target_dir is False:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isfile(target_dir) is False:
            return f'Error: File not found or is not a regular file: "{file_path}"'
    
        MAX_CHARS = 10000
    
        with open(target_dir, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):
                file_content_string += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        return file_content_string
    except Exception as e:
        return f'Error: {e}'
    
schema_get_file_content = types.FunctionDeclaration(
name="get_file_content",
description="Takes in a file will only process up to 10000 characters and keeps its scope within the working directory",
parameters=types.Schema(
    required=["file_path"],
    type=types.Type.OBJECT,
    properties={
        "file_path": types.Schema(
        type=types.Type.STRING,
        description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                ),
            },
    ),
)