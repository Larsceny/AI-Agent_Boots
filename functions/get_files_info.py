import os
from google.genai import types

def get_files_info(working_directory, directory="."):
    abs_working_dir = os.path.abspath(working_directory)
    abs_target_dir = os.path.abspath(os.path.join(abs_working_dir, directory))

    # Ensure target directory is inside working directory
    if not (abs_target_dir == abs_working_dir or abs_target_dir.startswith(abs_working_dir.rstrip(os.sep) + os.sep)):
        return f'Error: Cannot list \"{directory}\" as it is outside the permitted working directory"'

    # Ensure target path is actually a directory
    if not os.path.isdir(abs_target_dir):
        return f'Error: "{directory}" is not a directory'

    final_response = ""
    contents = os.listdir(abs_target_dir)
    for content in contents:
        content_path = os.path.join(abs_target_dir, content)
        is_dir = os.path.isdir(content_path)
        size = os.path.getsize(content_path)
        final_response += f"- {content}: file_size={size} bytes, is_dir={is_dir}\n"



    return final_response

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
