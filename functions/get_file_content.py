import os
from config import MAX_CHARS
from google.genai import types


def get_file_content(working_directory, file_path):
    abs_working_dir = os.path.abspath(working_directory)
    abs_file_path = os.path.abspath(os.path.join(abs_working_dir, file_path))

    # Ensure target file is inside working directory
    if not (abs_file_path == abs_working_dir or abs_file_path.startswith(abs_working_dir.rstrip(os.sep) + os.sep)):
        return f'Error: Cannot list \"{file_path}\" as it is outside the permitted working directory"'

    # Ensure target path is actually a file
    if not os.path.isfile(abs_file_path):
        return f'Error: "{file_path}" is not a file'
    
    try:
        # Read File contents and return as a string
        with open(abs_file_path, "r") as f:
            file_content_string = f.read(MAX_CHARS)
            if f.read(1):  # Try to read one more character to check for truncation
                file_content_string += f'\n[...File "{file_path}" truncated at {MAX_CHARS} characters].'

        return file_content_string
    except Exception as e:
        return f'"Error: {e}"'
    

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Reads and returns the first {MAX_CHARS} characters of the content from a specified file within the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file whose content should be read, relative to the working directory.",
            ),
        },
        required=["file_path"],
    ),
)