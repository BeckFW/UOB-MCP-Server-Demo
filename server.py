import json
import os

from mcp.server.mcpserver import MCPServer

# create the MCP server
mcp = MCPServer("test-server")

# config file name and directory - allows us to locate the file when run from another location 
CONFIG_FILENAME = "file-access-config.json"
CONFIG_FILEPATH = os.path.join(f"{os.path.dirname(__file__)}/config", CONFIG_FILENAME)

# get the allowed directory from the config file
with open(CONFIG_FILEPATH, "r") as file:
    config = json.load(file)

files_directory = config["files_directory"]

# Create the folder if it does not exist
os.makedirs(files_directory, exist_ok=True)


@mcp.tool()
def get_student_mark(module_code: str) -> str:
    """
    Look up the user's recent grades for a given module.
    """

    grades = {
        "CI111": "72%",
        "CI222": "95%",
        "CI333": "81%"
    }

    return grades.get(module_code, "Not Found")
print("Registered get_student_mark")

@mcp.tool()
def write_files(file_name: str, text: str) -> str:
    """
    Create a new text file in the allowed folder.
    """

    # Convert Windows paths to forward slashes
    file_name = file_name.replace("\\", "/")

    # Keep only the actual filename - prevent from writing in any other location
    file_name = file_name.split("/")[-1]

    file_path = os.path.join(files_directory, file_name)

    # Return early if a file with the same name exists in this location
    if os.path.exists(file_path):
        return "File already exists"

    # otherwise open the file and write to it with the text parameter
    with open(file_path, "w", encoding="utf-8") as file:
        file.write(text)

    return f"Created file: {file_path} / {file_name}"


@mcp.tool()
def read_files(file_name: str) -> str:
    """
    Read a text file from the allowed folder.
    """

    # Convert Windows paths to forward slashes
    file_name = file_name.replace("\\", "/")

    # Keep only the actual filename
    file_name = file_name.split("/")[-1]

    # Create the file path
    file_path = os.path.join(files_directory, file_name)

    # Return if we can't find the file
    if not os.path.exists(file_path):
        return "File not found"

    # Otherwise, open the file and return the contents
    with open(file_path, "r", encoding="utf-8") as file:
        return file.read()


if __name__ == "__main__":
    try:
        print("Starting MCP server...")
        mcp.run()

    except KeyboardInterrupt:
        print("Closing MCP server")

    except Exception as error:
        print(f"Server error: {error}")