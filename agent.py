def create_file(filename):
    with open(filename, "w") as f:
        f.write("")

import os

def list_files(directory):
    return [f for f in os.listdir(directory) if os.path.isfile(os.path.join(directory, f))]

def list_directory(directory):
    return os.listdir(directory)

def delete_file(filename):
    try:
        os.remove(filename)
    except FileNotFoundError:
        return "File not found."

