
import os
import subprocess
from google.genai import types


def run_python_file(working_directory, file_path, args=[]):
    try:
        working_directory_path = os.path.abspath(working_directory)
        combined_path = os.path.join(working_directory_path, file_path)

        if os.path.isabs(file_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.abspath(combined_path).startswith(working_directory_path):
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(combined_path):
            return f'Error: File "{file_path}" not found.'

        if not file_path.endswith(".py"):
            return f'Error: "{file_path} is not a Python file.'

        arguments = ["uv", "run", file_path] + args
        completed_process = subprocess.run(args=arguments, stdout=subprocess.PIPE,
                                           stderr=subprocess.PIPE, timeout=30, cwd=working_directory)

        if completed_process.returncode != 0:
            return f'STDOUT:{completed_process.stdout}, STDERR:{completed_process.stderr}, Process exited with code {completed_process.returncode}'
        elif completed_process.stdout == None and completed_process.stderr == None:
            return f'No output produced.'
        else:
            return f'STDOUT:{completed_process.stdout}, STDERR:{completed_process.stderr}'

    except Exception as e:
        return f'Error: executing Python file: {e}'


schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Execute Python files with optional arguments",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to run to the file, relative to the working directory. If not provided, runs file in the working directory itself.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Arguments to pass when running the Python file."
            )
        },
    ),
)
