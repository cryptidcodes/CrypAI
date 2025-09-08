import os, subprocess
from google.genai import types

def run_python_file(working_directory, file_path, args=[]):
    # ensure the file_path is within the working directory
    abs_wd = os.path.abspath(working_directory)
    abs_fp = os.path.abspath(os.path.join(working_directory, file_path))

    # print("abs_wd: " + abs_wd)
    # print("abs_fp: " + abs_fp)

    if not abs_fp.startswith(abs_wd):
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    
    # ensure the file exists
    if not os.path.exists(abs_fp):
        return f'Error: File "{file_path}" not found.'

    # ensure the file is a python file
    if not abs_fp.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    args = ["python3", abs_fp] + args
    completed = subprocess.run(args, timeout=30, capture_output=True, text=True, cwd=abs_wd)

    stdout = completed.stdout.strip()
    stderr = completed.stderr.strip()

    # Return early if there is no output
    if completed.returncode == 0 and not stdout and not stderr:
        return "\nNo output produced.\n"

    result = f"\nSTDOUT:\n{stdout}\nSTDERR:\n{stderr}"
    if completed.returncode != 0:
        result += f"\nProcess exited with code {completed.returncode}"
    return result

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs the specified .py file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the .py file to run, relative to the working directory.",
            ),
        },
    ),
)