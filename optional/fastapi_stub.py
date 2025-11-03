from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import time
import sys

app = FastAPI(
    title="Robot Driver API",
    description="Trigger the Playwright robot_driver.py task remotely and return its output.",
    version="1.0.0",
)

class TaskRequest(BaseModel):
    message: str = "Run robot task"


@app.get("/")
def root():
    return {
        "message": "FastAPI robot server is running.",
        "usage": "Send POST /launch with a JSON body like {'message': 'start robot'}"
    }


@app.post("/launch")
async def launch_task(request: TaskRequest):
    """
    Run robot_driver.py directly and return its stdout, stderr, and duration.
    Example:
      POST /launch
      Body: {"message": "start robot"}
    """
    start_time = time.time()

    try:
        result = subprocess.run(
            [sys.executable, "./robot_driver.py"],  # path to your robot script
            capture_output=True,
            text=True,
            timeout=120  # 2 minutes safety timeout
        )

        duration = round(time.time() - start_time, 2)

        return {
            "message": f"Task executed: {request.message}",
            "status": "success" if result.returncode == 0 else "failed",
            "return_code": result.returncode,
            "duration_seconds": duration,
            "stdout": result.stdout.strip(),
            "stderr": result.stderr.strip(),
        }

    except subprocess.TimeoutExpired:
        return {"status": "error", "message": "robot_driver.py timed out."}
    except Exception as e:
        return {"status": "error", "message": str(e)}
