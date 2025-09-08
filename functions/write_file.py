import os
from google.genai import types

def write_file(working_directory, file_path, content):
    # confirm the filepath is within the working directory
    abs_fp = os.path.join(os.path.abspath(working_directory), file_path)
    abs_wd = os.path.abspath(working_directory)

    if not abs_fp.startswith(abs_wd):
        return f'\nError: Cannot write to "{file_path}" as it is outside the permitted working directory'
    
    # check the file_path exists, if not, create it
    if not os.path.exists(abs_fp):
        os.makedirs(os.path.dirname(abs_fp), exist_ok=True)


    # write the content to the file
    with open(abs_fp, "w") as f:
        f.write(content)
        f.close()
    
    return f'\nSuccessfully wrote to "{file_path}" ({len(content)} characters written)'

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to, relative to the working directory.",
            ),
        },
    ),
)