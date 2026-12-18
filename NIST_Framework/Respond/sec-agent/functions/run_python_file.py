import subprocess
from pathlib import Path
from google.genai import types

def run_python_file(working_directory: str, file_path: str, args: list[str] = None):
    """
    Safely executes a Python file and returns the resulting output.
    """
    try:
        # 1. Path Safety & Validation
        work_dir = Path(working_directory).resolve()
        # Join and resolve to catch '..' or symlink tricks
        full_path = (work_dir / file_path).resolve()

        if not full_path.is_relative_to(work_dir):
            return f"Error: Access denied. '{file_path}' is outside the working directory."
        
        if not full_path.suffix == ".py":
            return f"Error: '{file_path}' is not a Python file."
        
        if not full_path.is_file():
            return f"Error: '{file_path}' does not exist."

        # 2. Execution
        cmd = ["python", str(full_path)] + (args or [])
        
        result = subprocess.run(
            cmd,
            cwd=str(work_dir),
            capture_output=True,
            text=True,
            timeout=30,
        )

        # 3. Formatted Response
        output_parts = []
        if result.returncode != 0:
            output_parts.append(f"Process failed with exit code {result.returncode}")
        
        # strip() removes unnecessary trailing newlines for cleaner logs
        if result.stdout.strip():
            output_parts.append(f"STDOUT:\n{result.stdout.strip()}")
            
        if result.stderr.strip():
            output_parts.append(f"STDERR:\n{result.stderr.strip()}")

        return "\n\n".join(output_parts) if output_parts else "Success (No output)."

    except subprocess.TimeoutExpired:
        return "Error: Script execution timed out (30s limit)."
    except Exception as e:
        return f"Error executing Python file: {e}"

# 4. Tool Schema
schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Runs a Python script in the secure working directory and returns the output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The relative path of the .py file to execute.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="Optional arguments to pass to the script.",
            ),
        },
        required=["file_path"],
    ),
)
