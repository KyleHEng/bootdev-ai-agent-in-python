import os
import subprocess
from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
                        name="run_python_file",
                        description="Executes a python file, in a specified filepath relative to the working directory",
                        parameters=types.Schema(
                            type=types.Type.OBJECT,
                            properties={
                                "file_path": types.Schema(
                                    type=types.Type.STRING,
                                    description="File path to read file from, relative to the working directory",
                                ),
                                "args": types.Schema(
                                    type=types.Type.ARRAY,
                                    description="Additional arguments to run with the command prompt (default is None)",
                                    items=types.Schema(
                                        type=types.Type.STRING,
                                        ),
                                ),
                            },
                            required=["file_path"]
                        ),
                        )
def run_python_file(working_directory, file_path, args=None):
    try:
        working_dir_abs = os.path.abspath(working_directory)
        target_path = os.path.normpath(os.path.join(working_dir_abs, file_path))
        valid_target_path = os.path.commonpath([working_dir_abs, target_path]) == working_dir_abs
        if not valid_target_path:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
        is_file = os.path.isfile(target_path)
        if not is_file:
            return f'Error: "{file_path}" does not exist or is not a regular file'
        if not target_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'
        command = ["python", target_path]
        if args:
            command.extend(args)
        process = subprocess.run(command,
                                 cwd=working_directory, 
                                 capture_output=True, 
                                 text=True, 
                                 timeout=30)
        output_str = ""
        if process.returncode:
            output_str += f"Process exited with code {process.returncode}\n"
        
        if not (process.stderr or process.stdout):
            output_str += "No output produced\n"
        else:
            output_str += f"STDOUT: {process.stdout}\n" + f"STDERR: {process.stderr}\n" 
        return output_str
    except Exception as e:
        return f"Error: executing Python file: {e}"