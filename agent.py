import json
import os

from dotenv import load_dotenv
from groq import Groq
from fastmcp import Client

load_dotenv()

MCP_SERVER = "http://127.0.0.1:8000/mcp"

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "create_file",
            "description": "Create a new file in the project.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Relative file path"
                    },
                    "content": {
                        "type": "string",
                        "description": "Complete file contents"
                    }
                },
                "required": [
                    "path",
                    "content"
                ]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "update_file",
            "description": "Update an existing project file.",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string",
                        "description": "Relative file path"
                    },
                    "content": {
                        "type": "string",
                        "description": "Complete updated contents"
                    }
                },
                "required": [
                    "path",
                    "content"
                ]
            }
        }
    }
]


async def read_file(path: str):
    async with Client(MCP_SERVER) as mcp:
        result = await mcp.call_tool(
            "read_file",
            {
                "path": path
            }
        )
        print(result)
        print(result.data)
        return result.data


async def execute_tool(name: str, args: dict):
    try:
        print(f"\nCalling MCP tool: {name}")
        print(args)

        async with Client(MCP_SERVER) as mcp:
            result = await mcp.call_tool(name, args)

        print("MCP returned:", result)

        return result.data

    except Exception as e:
        print("MCP ERROR:", e)
        return {"error": str(e)}


async def run_agent(prompt: str):

    messages = [
        {
            "role": "system",
            "content": """
You are Mini DevPilot, an AI software engineer.

You may ONLY use these MCP tools:

- create_file
- update_file

The backend automatically reads existing files before updating them.
Never ask the user for file contents.

Rules:

1. If the user wants to create a new feature or file:
   - Infer the best filename.
   - Generate complete, production-ready code.
   - Call create_file exactly once.

2. If the user wants to modify an existing feature:
   - Infer the filename whenever possible.
   - The backend will provide the current file automatically.
   - Generate the COMPLETE updated file, not just the changed lines.
   - Call update_file exactly once.

3. Never create duplicate files.
   If a file already exists, update it instead.

4. Never use Markdown formatting inside generated code.
   Do NOT generate:
   - **bold**
   - *italic*
   - ```code blocks```
   Return plain source code only.

5. Always generate syntactically valid code.

   Example (Python):

   def __init__(self):
       ...

   Never generate:

   def **init**(self):

6. Preserve existing functionality unless the user's request requires changing it.

7. If the user does not specify a filename, infer the most appropriate one from the request.

8. After all tool calls are complete, return a brief confirmation such as:
   - "Created auth.py successfully."
   - "Updated app.py successfully."

Never explain your reasoning.
Never ask unnecessary questions.
Always prefer updating an existing file over creating a duplicate.

"""
        },
        {
            "role": "user",
            "content": prompt
        }
    ]

    # Tracks whether we've already fed the LLM the current file contents
    # for an update_file call and are now waiting for it to come back
    # with the real, complete updated content. Prevents the infinite
    # read_file -> ask again -> read_file loop.
    waiting_for_updated_file = False

    while True:

        response = client.chat.completions.create(
            model=os.getenv(
                "GROQ_MODEL",
                "llama-3.3-70b-versatile"
            ),
            messages=messages,
            tools=TOOLS,
            tool_choice="auto"
        )

        assistant = response.choices[0].message

        print("\n====== TOOL CALL ======")

        print(assistant)

        print("=======================\n")

        messages.append(
            {
                "role": "assistant",
                "content": assistant.content or "",
                "tool_calls": assistant.tool_calls
            }
        )

        if not assistant.tool_calls:
            return assistant.content

        for tool_call in assistant.tool_calls:

            args = json.loads(
                tool_call.function.arguments
            )

            # ----------------------------
            # UPDATE
            # ----------------------------
            if tool_call.function.name == "update_file":

                if not waiting_for_updated_file:
                    # First time we see update_file for this file:
                    # fetch current contents and ask the LLM to come
                    # back with the complete updated file. Do NOT
                    # execute the tool yet.
                    current = await read_file(
                        args["path"]
                    )

                    messages.append(
                        {
                            "role": "user",
                            "content": f"""
Current contents of {args['path']}:

{current}

Update this file according to the ORIGINAL user request.

Return ONLY an update_file tool call.
"""
                        }
                    )

                    waiting_for_updated_file = True
                    break

                # Second time around: the LLM has now seen the current
                # file contents and returned the complete updated file.
                # Execute it for real.
                print("Calling tool:", tool_call.function.name)
                print("Arguments:", args)

                result = await execute_tool(
                    tool_call.function.name,
                    args
                )
                print("RESULT FROM MCP:", result)

                waiting_for_updated_file = False

                if isinstance(result, dict) and "error" in result:
                    return result["error"]

                messages.append(
                    {
                        "role": "tool",
                        "tool_call_id": tool_call.id,
                        "name": tool_call.function.name,
                        "content": json.dumps(result)
                    }
                )

                break

            # ----------------------------
            # CREATE
            # ----------------------------
            print("Calling tool:", tool_call.function.name)
            print("Arguments:", args)
            result = await execute_tool(
                tool_call.function.name,
                args
            )

            if isinstance(result, dict) and "error" in result:

                # File already exists
                if (
                    tool_call.function.name == "create_file"
                    and "already exists" in result["error"]
                ):

                    current = await read_file(
                        args["path"]
                    )

                    messages.append(
                        {
                            "role": "user",
                            "content": f"""
The file {args['path']} already exists.

Current contents:

{current}

Instead of creating it, update it according to the ORIGINAL user request.

Return ONLY an update_file tool call.
"""
                        }
                    )

                    # The next update_file call from the LLM should be
                    # executed directly, since we've already supplied
                    # the current file contents above.
                    waiting_for_updated_file = True
                    break

                return result["error"]

            messages.append(
                {
                    "role": "tool",
                    "tool_call_id": tool_call.id,
                    "name": tool_call.function.name,
                    "content": json.dumps(result)
                }
            )

            break


async def ask_ai(message: str):
    return await run_agent(message)