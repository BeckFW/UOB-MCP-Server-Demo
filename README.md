# University of Brighton Computing Workshops: MCP Server Demo
A simple implementation of an MCP Server using Python and the mcp package. 

# Setup Instructions
Install and setup [llama](https://llama.app) and download a model appropriate for your machine.  

## Python
Download a copy of the server code and choose a location to store it. This will be where the MCP server executes from. 

## Venv
Recommend using venv to create a virtual environment for the project so the mcp package is isolated. To create a virtual environment: 

1. Open the folder:
```
cd C:\<PATH_TO_MCP_SERVER>
```
2. Create a virtual environment:
```
python -m venv .venv
```
_On MacOS, use ```python3``` to avoid using old system installations._

3. Activate the virtual environment: 
Windows:
```
.venv\Scripts\activate
```
MacOS:
```
source ./venv/bin/activate
```

5. You should see `(.venv)` in your terminal prompt prefix or after commands when active.

## Package Installation
1. With the virtual environment active, install mcp 
```
pip install mcp
```

## Config Setup

1. Update `config\mcp-config.json` with the path to your MCP server project.
This tells llama which python version to use and which script to run.
```
{
  "mcpServers": {
    "test-server": {
      "command": "C:\\<PATH_TO_MCP_SERVER>\\.venv\\Scripts\\python.exe",
      "args": [
        "C:\\<PATH_TO_MCP_SERVER>\\server.py"
      ]
    }
  }
}
```
2. Create a folder called 'files' inside the project. 

3. Update ```file-access.json``` with the path to the new folder.

## Test Run 
Run the server without llama to check the setup is working correctly:
```python server.py```

You should see:
```Starting MCP server...```

Use CTRL+C to close.

## Llama Run
In your terminal, run:
```
llama serve -hf <MODEL_NAME> -c <CONFIG_SIZE> --mcp-servers-config <PATH_TO_MCP_SERVER>\config\mcp.json
```

You will see `start: MCP warmup` in the command output.

If the next line is: 
```
Added 3 MCP tools
```
the setup has worked.

Otherwise, something is wrong with the configuration.


## Test!

Ask the model what grade you got for `CI111`, `CI222` or `CI333`. Or, ask it to create an `html` file.
