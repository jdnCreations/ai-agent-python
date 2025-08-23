from math import comb
import os


def get_files_info(working_directory, directory=None):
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
