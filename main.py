import os
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import schema_get_files_info
from functions.get_file_content import schema_get_file_content
from functions.write_file import schema_write_file
from functions.run_python_file import schema_run_python_file
from functions.call_function import call_function
import sys

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
After each tool call, examine the function_response and determine if more information is needed to satisfy the question. If so, use the next appropriate tool.
"""



available_functions = types.Tool(
    function_declarations=[
        schema_get_files_info, schema_run_python_file, schema_get_file_content, schema_write_file
    ]
    )


def main():

    # Loads the API key from Gemini
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)

    #Sets program to require a prompt and sets the prompt to the content variable
    if len(sys.argv) < 2:
        print("I need a prompt!")
        sys.exit(1)

    #Provides an option to use Verbose Flag for more information
    verbose_flag = False
    if len(sys.argv) == 3 and sys.argv[2] == "--verbose":
        verbose_flag = True
    prompt = sys.argv[1]

    #Organizes prompt into a list so LLM can review entire conversation
    messages = [
        types.Content(role="user", parts=[types.Part(text=prompt)]),
    ]
    
    max_iters = 20
    try:
        for i in range(0, max_iters):
            response = generate_content(client, messages, verbose_flag)
            if response != "":
                print(response)
                break
    except Exception as e:
        f"Error: {e}"
        
        

def generate_content(client,messages,verbose=False):

    config=types.GenerateContentConfig(
    tools=[available_functions], system_instruction=system_prompt)
    response = client.models.generate_content(
        model='gemini-2.5-flash',
        contents=messages,
        config = config
    )

    #Provides safety escape if None type if passed as prompt
    if response is None or response.usage_metadata is None:
        print("response is malformed")
        return ""

    for candidate in response.candidates:
        messages.append(candidate.content)


    
    if verbose == True:
        print(f"User prompt: {messages[-1]}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")

    function_response = []
    if response.function_calls:
        for function_call_part in response.function_calls:
            result = call_function(function_call_part)
            if not result.parts or not hasattr(result.parts[0], 'function_response'):
                raise Exception("Fatal Error: No Content")
            else: function_response.append(result.parts[0])

            if verbose:
                print(f"-> {result.parts[0].function_response.response}")
            
        messages.append(
            types.Content(role="user", parts=function_response)
            )
        return ""
            
    else:
        return response.text or ""




main()