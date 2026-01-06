import os

from config import MAX_CHARS

def get_file_content(working_directory,file_path):
    try:
        working_directory_abs = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(working_directory_abs,file_path))

        valid_path = os.path.commonpath([working_directory_abs,target_path]) == working_directory_abs

        if not valid_path:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        is_file = os.path.isfile(target_path)

        if not is_file:
            return f'Error: File not found or is not a regular file: "{file_path}"'
        
        file = open(target_path)

        file_contents = file.read(MAX_CHARS)
        if file.read(1):
            file_contents += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
        
        file.close()

        return file_contents
    except Exception as e:
        return f"Error: {e}"


from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the contents of a file relative to the working directory, with a maximum character limit.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the file to read, relative to the working directory",
            ),
        },
        required=["file_path"],
    ),
)

