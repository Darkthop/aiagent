import os

from pathlib import Path

import subprocess

def run_python_file(working_directory,file_path,args=None):
    try:
        working_directory_abs = os.path.abspath(working_directory)

        target_path = os.path.normpath(os.path.join(working_directory_abs,file_path))

        valid_path = os.path.commonpath([working_directory_abs,target_path]) == working_directory_abs

        if not valid_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        
        if not os.path.isfile(target_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'
        
        if not Path(target_path).suffix == ".py":
            return f'Error: "{file_path}" is not a Python file'
        
        command = ["python", target_path]
        if args is not None and type(args) == list:
            command.extend(args)

        process = subprocess.run(command,cwd=working_directory_abs,timeout=30,text=True,capture_output=True)

        resultstr = ""

        if process.returncode != 0:
            resultstr += f"Process exited with code {process.returncode}."
        
        stdout = process.stdout or ""
        stderr = process.stderr or ""

        if stdout == "" and stderr == "":
            resultstr += "No output produced"
        else:
            if stdout != "":
                resultstr += f"STDOUT:{stdout}"
            if stderr != "":
                if stdout != "":
                    resultstr += "\n"
                resultstr += f"STDERR:{stderr}"
        
        return resultstr
    
    except Exception as e:
        return f"Error: executing Python file: {e}"

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file relative to the working directory and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="Path to the Python file to execute, relative to the working directory",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional list of command-line arguments to pass to the Python file",
            ),
        },
        required=["file_path"],
    ),
)

    