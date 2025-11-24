import os
from google.genai import types


def write_file(working_directory, file_path, content):

    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    # Ensure target file is inside working directory
    if not (abs_file_path == abs_working_dir or abs_file_path.startswith(abs_working_dir.rstrip(os.sep) + os.sep)):
        return f'Error: Cannot list \"{file_path}\" as it is outside the permitted working directory"'

    # If file doesn't exist, creates it
    parent_dir = os.path.dirname(abs_file_path)

    if not os.path.isdir(parent_dir):
        try:
            os.makedirs(parent_dir)
        except Exception as e:
            return f"Error: failed to create directory, {e}"
        
    # Write or overwrite file contents
    if not os.path.isfile(abs_file_path):
        pass

    try:
        with open(abs_file_path, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: failed to write to file path, {e}'
    
schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes or overwrites the specified content to a file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file to write to, relative to the working directory.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)