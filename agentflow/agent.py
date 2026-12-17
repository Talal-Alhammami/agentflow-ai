import json
from agentflow.config import MAX_STEPS

from agentflow.tools.registry import (
    TOOL_SCHEMAS,
    execute_tool,
)


def run_agent(client, model: str, question: str):

    messages = [
        {
            "role": "system",
            "content": "You are a helpful AI assistant. Use tools when needed."
        },
        {
            "role": "user",
            "content": question
        }
    ]

    max_rounds = MAX_STEPS

    for _ in range(max_rounds):
        # Get the agent's response for the current round
    
        response = client.chat.completions.create(
            model=model,
            messages=messages,
            tools=TOOL_SCHEMAS,
            tool_choice="auto"
        )
        # Extract the message from the agent's response

        message = response.choices[0].message

        # add the agent's message to the conversation history
        # model_dump make dictionary of the message content
        # exclude_none=True ensures that fields with None values are not included in the dictionary

        messages.append(message.model_dump(exclude_none=True))  
        # Check if the agent has made any tool calls
        if not message.tool_calls:
            return message.content or "No answer returned."
        # Process each tool call made by the agent
        for tool_call in message.tool_calls:
            # Get the name of the tool being called
            name = tool_call.function.name
            print(f"[TOOL] {name}")
            print(f"[TOOL] Arguments: {tool_call.function.arguments}")

            # Parse the tool arguments and execute the tool
            try:
                arguments = json.loads(
                    tool_call.function.arguments
                )

                if not isinstance(arguments, dict):
                    raise ValueError("Arguments must be an object")
                
                # save the parsed arguments for the tool call in result       
                result = execute_tool(name, arguments)

            except (ValueError, TypeError) as error:
                result = f"Invalid tool arguments: {error}"
            # Append the tool execution result and send back to LLM for the next round of reasoning
            messages.append({
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": str(result)
            })

    return "Agent stopped: maximum tool rounds reached."