from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastmcp import Client
from agent import ask_ai
app = FastAPI(title="Mini DevPilot Bridge")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

MCP_SERVER = "http://127.0.0.1:8000/mcp"


async def call_mcp_tool(tool_name: str, arguments: dict):
    async with Client(MCP_SERVER) as client:
        result = await client.call_tool(tool_name, arguments)
        return result.data


@app.get("/files")
async def files():
    return {
        "files": await call_mcp_tool(
            "project_files",
            {}
        )
    }


@app.get("/git-status")
async def git_status():
    return await call_mcp_tool(
        "git_status",
        {}
    )


@app.get("/current-branch")
async def current_branch():
    return {
        "branch": await call_mcp_tool(
            "current_branch",
            {}
        )
    }


@app.get("/recent-commits")
async def recent_commits(limit: int = 5):
    return {
        "commits": await call_mcp_tool(
            "recent_commits",
            {
                "limit": limit
            }
        )
    }


@app.get("/summary")
async def summary(limit: int = 5):
    return {
        "summary": await call_mcp_tool(
            "summarize_work",
            {
                "limit": limit
            }
        )
    }


@app.get("/read-file")
async def read_file(path: str):
    return {
        "content": await call_mcp_tool(
            "read_file",
            {
                "path": path
            }
        )
    }


@app.get("/search")
async def search(keyword: str):
    return {
        "results": await call_mcp_tool(
            "search_files",
            {
                "keyword": keyword
            }
        )
    }


@app.post("/create-file")
async def create_file(data: dict):

    return {
        "result": await call_mcp_tool(
            "create_file",
            {
                "path": data["path"],
                "content": data["content"]
            }
        )
    }


@app.put("/update-file")
async def update_file(data: dict):

    return {
        "result": await call_mcp_tool(
            "update_file",
            {
                "path": data["path"],
                "content": data["content"]
            }
        )
    }



@app.delete("/delete-file")
async def delete_file(data: dict):

    return {
        "result": await call_mcp_tool(
            "delete_file",
            {
                "path": data["path"]
            }
        )
    }

from agent import ask_ai

@app.post("/agent")
async def agent(data: dict):

    result = await ask_ai(
        data["prompt"]
    )

    return {
        "result": result
    }

