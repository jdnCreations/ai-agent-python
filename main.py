import os
import sys
from typing import final
from dotenv import load_dotenv
from google import genai
from google.genai import types
from functions.get_files_info import get_files_info, schema_get_files_info
from functions.get_file_content import get_file_content, schema_get_file_content
from functions.run_python_file import run_python_file, schema_run_python_file
from functions.write_file import schema_write_file, write_file

load_dotenv()
api_key = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=api_key)
verbose = False

functions_dict = {
    "get_files_info": get_files_info,
    "get_file_content": get_file_content,
    "run_python_file": run_python_file,
    "write_file": write_file
}

system_prompt = """
You are a helpful AI coding agent.

When a user asks a question or makes a request, make a function call plan. You can perform the following operations:

- List files and directories
- Read file contents
- Execute Python files with optional arguments
- Write or overwrite files

All paths you provide should be relative to the working directory. You do not need to specify the working directory in your function calls as it is automatically injected for security reasons.
"""

available_functions = genai.types.Tool(
    function_declarations=[
        schema_get_files_info,
        schema_write_file,
        schema_get_file_content,
        schema_run_python_file
    ]
)


def call_function(function_call_part, verbose=False):
    if verbose:
        print(
            f"Calling function: {function_call_part.name}({function_call_part.args})")
    else:
        print(f" - Calling function: {function_call_part.name}")

    function_name = function_call_part.name
    if function_name in functions_dict:
        result = functions_dict[function_name](
            working_directory="./calculator", **function_call_part.args)
        if verbose:
            print(f" -> {result}")
    else:
        return types.Content(
            role="tool",
            parts=[
                types.Part.from_function_response(
                    name=function_name,
                    response={"error": f"Unknown function: {function_name}"},
                )
            ]
        )

    return types.Content(
        role="tool",
        parts=[
            types.Part.from_function_response(
                name=function_name,
                response={"result": result}
            )
        ]
    )


if sys.argv.__len__() == 1:
    print("you must pass an argument")
    exit(1)

if sys.argv.__len__() == 3:
    if sys.argv[2] == "--verbose":
        verbose = True

user_prompt = sys.argv[1]

messages = [
    genai.types.Content(role="user", parts=[
                        genai.types.Part(text=user_prompt)]),
]

for i in range(20):
    try:
        contents = client.models.generate_content(
            model="gemini-2.0-flash-001", contents=messages, config=genai.types.GenerateContentConfig(tools=[available_functions], system_instruction=system_prompt))

        final_answer = None
        done = False
        if contents.candidates:
            for candidate in contents.candidates:
                for part in candidate.content.parts:
                    if part.text and part.function_call is None:
                        final_answer = part.text

                messages.append(candidate.content)

        if contents.function_calls:
            for function_call in contents.function_calls:
                result = call_function(function_call, verbose)
                if not result.parts[0].function_response.response:
                    raise Exception("Response missing")

                converted = types.Content(
                    role="user", parts=[types.Part(text=str(result.parts[0].function_response.response))])
                messages.append(converted)

        if final_answer and not contents.function_calls:
            print(f'Final response: {final_answer}')
            break

    except Exception as e:
        print(f'Error: {e}')
