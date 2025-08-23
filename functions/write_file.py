import os
from google.genai import types


def write_file(working_directory, file_path, content):
    try:
        working_directory_path = os.path.abspath(working_directory)
        combined_path = os.path.join(working_directory_path, file_path)

        if os.path.isabs(file_path):
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

        if not os.path.abspath(combined_path).startswith(working_directory_path):
            return f'Error: Cannot write "{file_path}" as it is outside the permitted working directory'

        if not os.path.exists(os.path.dirname(combined_path)):
            os.makedirs(os.path.dirname(combined_path), exist_ok=True)

        with open(combined_path, "w") as f:
            f.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'

    except Exception as e:
        return f'Error: {e}'


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write or overwrite files",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path of the file to write to, relative to the working directory. If not provided, do not do anything."
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The text to write to the provided file."
            )
        },
    ),
)
