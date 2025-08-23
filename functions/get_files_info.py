from math import comb
from google import genai
import os


def get_files_info(working_directory, directory="."):
    if not directory:
        return f'Error: "{directory}" is not a directory'

    try:
        working_directory = os.path.abspath(working_directory)
        combined = os.path.join(working_directory, directory)

        if not os.path.abspath(combined).startswith(working_directory):
            return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'

        if os.path.isdir(working_directory):
            combined = os.path.join(working_directory, directory)
            if not os.path.isdir(combined):
                return f'Error: "{directory}" is not a directory'

            output = ''

            for file in os.listdir(combined):
                output += f'- {file}: file_size={os.path.getsize(os.path.join(combined, file))} bytes, is_dir={os.path.isdir(os.path.join(combined, file))}\n'

            return output.strip()
        else:
            return f'Error: "{working_directory}" is not a directory'
    except Exception as e:
        return f'Error: {e}'


value = get_files_info('calculator', 'pkg')
if value:
    print(value)


schema_get_files_info = genai.types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files in the specified directory along with their sizes, constrained to the working directory.",
    parameters=genai.types.Schema(
        type=genai.types.Type.OBJECT,
        properties={
            "directory": genai.types.Schema(
                type=genai.types.Type.STRING,
                description="The directory to list files from, relative to the working directory. If not provided, lists files in the working directory itself.",
            ),
        },
    ),
)
