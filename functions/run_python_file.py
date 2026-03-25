import os
import subprocess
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