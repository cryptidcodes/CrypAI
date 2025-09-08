import os
from config import MAX_CHAR_LIMIT
from google.genai import types

def get_file_content(working_directory, file):
    # accept a file path and return a string that contains the contents of that file
    file_path = os.path.join(working_directory,file)

    # if the file path is outside the working directory, return an error
    if not os.path.abspath(file_path).startswith(os.path.abspath(working_directory)):
        return f'\n\nError: Cannot read "{file}" as it is outside the permitted working directory'
    
    # if the file path is not a file, return an error
    if not os.path.isfile(file_path):
        return f'\n\nError: File not found or is not a regular file: "{file}"'

    # read the file and return its contents as a string
    try:
        data = open(file_path, "r")
    except Exception as e:
        return f'\n\nError: Could not open file "{file}": {e}'
    try:
        content = data.read()
        data.close()
        if len(content) > MAX_CHAR_LIMIT:
            content = content[:MAX_CHAR_LIMIT] + f'[...File "{file}" truncated at {MAX_CHAR_LIMIT} characters].'
        return content
    except Exception as e:
        return f'\n\nError: Could not read file "{file}": {e}'
    
schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Gets content of a file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file": types.Schema(
                type=types.Type.STRING,
                description="The file to get content from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)