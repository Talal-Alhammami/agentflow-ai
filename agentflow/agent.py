from datetime import date
from ollama import Client

from agentflow.config import (
    OLLAMA_HOST,
    MODEL,
    MAX_STEPS
)

from agentflow.tools import (
    TOOLS,
    TOOL_SCHEMAS
)


client = Client(host=OLLAMA_HOST)


SYSTEM_PROMPT = f"""
You are AgentFlow, an AI research assistant.

Today's date is {date.today()}.

Instructions:
- Understand the user's request.
- Use web_search when current information is needed.
- Do not search for simple questions.
- Base factual claims on search results when available.
- Include source URLs when using web search.
- Never invent search results.
- Keep answers clear and concise.
"""


def run_agent(task: str) -> str:

    messages = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": task
        }
    ]

    for step in range(MAX_STEPS):

        response = client.chat(
            model=MODEL,
            messages=messages,
            tools=TOOL_SCHEMAS,
            options={"temperature": 0}
        )

        message = response.message

        messages.append(message)

        # No tool calls: final answer
        if not message.tool_calls:
            return message.content or "No answer generated."

        # Execute requested tools
        for tool_call in message.tool_calls:

            tool_name = tool_call.function.name
            arguments = tool_call.function.arguments

            print(f"\n[Step {step + 1}] Tool: {tool_name}")
            print(f"Arguments: {arguments}")

            tool_function = TOOLS.get(tool_name)

            if tool_function is None:
                result = f"ERROR: Unknown tool '{tool_name}'"

            else:
                try:
                    result = tool_function(**arguments)
                    print("\n -------- Tool result:---------")
                    print(str(result)[:1500])  # Print first 1500 characters of the result
                    print("---------------------")
                
                    
                except Exception as error:
                    result = f"ERROR: {error}"

            # Return tool result to the LLM
            messages.append({
                "role": "tool",
                "tool_name": tool_name,
                "content": str(result)
            })

    return "Agent stopped: maximum steps reached."