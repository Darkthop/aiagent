import os

def write_file(working_directory, file_path, content):
    try:

        working_directory_abs = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(working_directory_abs,file_path))

        valid_path = os.path.commonpath([working_directory_abs,target_path]) == working_directory_abs

        if not valid_path:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        is_dir = os.path.isdir(target_path)

        if is_dir:
            return f'Error: Cannot write to "{file_path}" as it is a directory'
        
        os.makedirs(os.path.dirname(target_path),exist_ok=True)

        file = open(target_path,"w")
        chars_written = file.write(content)
        file.close()

        if chars_written == len(content):
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
        
    except Exception as e:
        return f"Error: {e}"
    

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a file relative to the working directory, creating directories if needed.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to write to, relative to the working directory",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="Text content to write into the file",
            ),
        },
        required=["file_path", "content"],
    ),
)
