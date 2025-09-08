import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    # accept a directory path, and return a string that represents the contents of that directory.
    
    # create the path for the directory
    dir_path = os.path.join(working_directory, directory)

    # confirm the target directory's absolute path is within the working directory
    if not os.path.abspath(dir_path).startswith(os.path.abspath(working_directory)):
        return f'\n\nError: Cannot list "{directory}" as it is outside the permitted working directory'
    
    # confirm the target is a directory
    if not os.path.isdir(dir_path):
        return f'Error: "{directory}" is not a directory'
    
    # list the contents of the directory
    files = os.listdir(dir_path)

    # create a list to store lines of information about each file
    files_info=[]

    # iterate through each file in the directory and append a line listing the file size and whether it is a directory
    for file in files:
        file_path = os.path.join(dir_path, file)
        file_size = os.path.getsize(file_path)
        is_dir = os.path.isdir(file_path)
        files_info.append(f"- {file}: file_size={file_size} bytes, is_dir={is_dir}")
    
    # create a single string response for all of the files
    stringified = "\n".join(files_info)

    # format the directory name if it is the current directory
    if directory == ".":
        directory = "current"

    # debug print line
    # print(f"Result for {directory} directory:\n{stringified}")

    # return the stringified result
    return f"\n\nResult for {directory} directory:\n{stringified}"

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)