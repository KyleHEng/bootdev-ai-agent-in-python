import os
from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
                        name="get_files_info",
                        description="Lists files in a specified directory relative to the working directory, providing file size and directory status",
                        parameters=types.Schema(
                            type=types.Type.OBJECT,
                            properties={
                                "directory": types.Schema(
                                    type=types.Type.STRING,
                                    description="Directory path to list files from, relative to the working directory (default is the working directory itself)",
                                ),
                            },
                        ),
                        )

def get_files_info(working_directory, directory="."):
    try:

        working_dir_abs = os.path.abspath(working_directory)
        target_dir = os.path.normpath(os.path.join(working_dir_abs, directory))
        valid_target_dir = os.path.commonpath([working_dir_abs, target_dir]) == working_dir_abs
        if not valid_target_dir:
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
        is_dir = os.path.isdir(target_dir)
        if not is_dir:
            return f'Error: "{directory}" is not a directory'
        
        target_dir_info = []
        for name in os.listdir(target_dir):
            path = os.path.join(target_dir, name)
            file_size = os.path.getsize(path)
            is_dir = os.path.isdir(path)
            target_dir_info.append(f"- {name}: file_size={file_size} bytes, is_dir={is_dir}")
        return "\n".join(target_dir_info)
    
    except Exception as e:
        return f"Error: {e}"
    
    