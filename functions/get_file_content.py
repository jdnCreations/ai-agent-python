import os
from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    try:
        working_directory_path = os.path.abspath(working_directory)
        combined_path = os.path.join(working_directory_path, file_path)

        if not os.path.abspath(combined_path).startswith(working_directory_path):
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(combined_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(combined_path, "r") as f:

            file_content_string = f.read(MAX_CHARS)
            if f.read(1) != "":
                return f'{file_content_string} [...File "{file_path}" truncated at 10000 characters]'

        return file_content_string

    except Exception as e:
        return f'Error: {e}'
