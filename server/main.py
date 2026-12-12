
from pathlib import Path

from mcp.server import MCPServer


# Initialize the MCP server
mcp = MCPServer("GuardMCP")

# Define the directory that the server is allowed to access
PROJECT_ROOT = Path(__file__).resolve().parent.parent
WORKSPACE_DIR = (PROJECT_ROOT / "workspace").resolve()


def get_safe_path(file_path: str) -> Path:
    """
    Resolve a file path and ensure it stays inside the workspace.
    """

    requested_path = Path(file_path)

    if requested_path.is_absolute():
        raise ValueError("Absolute paths are not allowed.")

    safe_path = (WORKSPACE_DIR / requested_path).resolve()

    if not safe_path.is_relative_to(WORKSPACE_DIR):
        raise ValueError("Access denied: Path is outside the workspace.")

    return safe_path


@mcp.tool()
def read_file(file_path: str) -> str:
    """
    Read a text file from the GuardMCP workspace.

    Args:
        file_path: Relative path of the file inside workspace.
    """

    try:
        safe_path = get_safe_path(file_path)

        if not safe_path.is_file():
            return "Error: File does not exist."

        return safe_path.read_text(encoding="utf-8")

    except (ValueError, OSError) as error:
        return f"Error: {error}"


@mcp.tool()
def write_file(file_path: str, content: str) -> str:
    """
    Write text content to a file inside the GuardMCP workspace.

    Args:
        file_path: Relative path of the file inside workspace.
        content: Text content to write.
    """

    try:
        safe_path = get_safe_path(file_path)

        safe_path.parent.mkdir(parents=True, exist_ok=True)
        safe_path = get_safe_path(file_path)

        safe_path.write_text(content, encoding="utf-8")

        return f"Successfully wrote to {file_path}"

    except (ValueError, OSError) as error:
        return f"Error: {error}"


if __name__ == "__main__":
    mcp.run()
