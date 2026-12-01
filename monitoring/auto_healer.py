
import subprocess
import time
import urllib.request
import logging

CONTAINER_NAME = "auto-healing-container"
HEALTH_URL = "http://localhost:5000/health"
CHECK_INTERVAL = 10

logging.basicConfig(
    filename="logs/recovery.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def get_container_status():
    result = subprocess.run(
        ["docker", "inspect", "-f",
         "{{.State.Status}}", CONTAINER_NAME],
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        return "not_found"

    return result.stdout.strip()


def check_health():
    try:
        with urllib.request.urlopen(HEALTH_URL, timeout=5) as response:
            return response.status == 200
    except Exception:
        return False


def heal_container():
    status = get_container_status()

    if status == "not_found":
        logging.error("Container not found!")
        print("Container not found!")
        return

    if status != "running":
        print("Container stopped! Starting container...")
        logging.warning("Container stopped. Starting recovery.")

        subprocess.run(["docker", "start", CONTAINER_NAME])

        return

    if not check_health():
        print("Application unhealthy! Restarting...")
        logging.warning("Health check failed. Restarting container.")

        subprocess.run(["docker", "restart", CONTAINER_NAME])

        return

    print("Application Status: HEALTHY")
    logging.info("Container is healthy.")


if __name__ == "__main__":
    print("Auto-Healing Engine Started!")

    while True:
        heal_container()
        time.sleep(CHECK_INTERVAL)
