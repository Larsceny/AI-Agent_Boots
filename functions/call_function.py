import os
from functions.get_file_content import get_file_content
from functions.get_files_info import get_files_info
from functions.write_file import write_file
from functions.run_python_file import run_python_file
from google.genai import types

working_directory = "calculator"

def call_function(function_call_part, verbose=False):
    functions = {
        "get_file_content": get_file_content, 
        "get_files_info": get_files_info, 
        "write_file": write_file, 
        "run_python_file": run_python_file
    }
    
    # Print first
    if verbose:
        print(f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")
    
    # Prepare args
    args = dict(function_call_part.args)
    args["working_directory"] = working_directory
    
    # Check if function exists
    if function_call_part.name not in functions:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_call_part.name,
                    response={"error": f"Unknown function: {function_call_part.name}"},
                )
            ],
        )
    
    # Call the function using the dictionary lookup
    result = functions[function_call_part.name](**args)
    
    # Return success response
    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_call_part.name,
                response={"result": result},
            )
        ],
    )