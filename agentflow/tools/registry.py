import inspect
import json

from pydantic import Field, create_model

from agentflow.tools.web_search import web_search
from agentflow.tools.calculator import calculator
from agentflow.tools.file_reader import read_file
from agentflow.tools.csv_analyzer import analyze_csv


# 1. Register tools
TOOLS = {
    "web_search": web_search,
    "calculator": calculator,
    "read_file": read_file,
    "analyze_csv": analyze_csv,
}


# 2. Tool descriptions
DESCRIPTIONS = {
    "web_search": "Search the web for current information.",
    "calculator": "Calculate arithmetic expressions.",
    "read_file": "Read a TXT or Markdown file from workspace.",
    "analyze_csv": "Analyze a numeric column in a workspace CSV file.",
}


# 3. Build tool schema
def build_schema(name, function):
    # extract  the parameter information from the function signature
    signature = inspect.signature(function)

    fields = {}

    for parameter in signature.parameters.values():

        annotation = parameter.annotation # get the type annotation of the parameter

        # create a Pydantic field for this parameter with a description
        fields[parameter.name] = (
            annotation,
            Field(description=f"Input: {parameter.name}") 
        )
    # create a Pydantic model for the tool input
    model = create_model(
        f"{name}_Input",
        **fields
    )
    # return the schema for this tool   
    return {
        "type": "function",
        "function": {
            "name": name,
            "description": DESCRIPTIONS[name],
            "parameters": model.model_json_schema()
        }
    }


# 4. Generate all schemas
TOOL_SCHEMAS = [
    build_schema(name, function)
    for name, function in TOOLS.items()
]


# 5. Execute selected tool
def execute_tool(name: str, arguments: dict) -> str:

    if name not in TOOLS:
        return f"Error: Unknown tool '{name}'"

    try:
        function = TOOLS[name]
        # extract the parameter information from the function signature
        schema = inspect.signature(function)

        fields = {
            parameter.name: (
                parameter.annotation,
                Field(...)
            )
            for parameter in schema.parameters.values()
        }
        # create a Pydantic model for the execution input
        model = create_model(
            f"{name}_ExecutionInput",
            **fields
        )
        # validate the input arguments against the execution model
        validated = model.model_validate(arguments)
        # execute the tool with validated arguments
        result = function(**validated.model_dump())
        # return the result as a string
        return str(result)

    except Exception as error:
        # handle any errors that occur during tool execution    
        return f"Tool error: {type(error).__name__}: {error}"