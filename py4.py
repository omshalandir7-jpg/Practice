import os

def print_directory_contents(path='.'):
    """
    Print all entries (files and directories) in the specified directory.
    Defaults to the current directory if no path is provided.
    """
    try:
        entries = os.listdir(path)
    except FileNotFoundError:
        print(f"Error: The directory '{path}' does not exist.")
        return
    except NotADirectoryError:
        print(f"Error: '{path}' is not a directory.")
        return
    except PermissionError:
        print(f"Error: Permission denied when accessing '{path}'.")
        return

    print(f"Contents of '{path}':")
    for name in entries:
        print(name)

if __name__ == "__main__":
    # Replace with any path you want, or leave empty to use current directory
    print_directory_contents('/')
