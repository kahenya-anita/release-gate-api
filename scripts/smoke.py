"""Start the API locally and check the release smoke paths."""
import subprocess
import sys
import time
import urllib.error
import urllib.request

BASE_URL = "http://127.0.0.1:8000"
PATHS = ("/health", "/posts/42/status")
LIMIT_SECONDS = 0.5


def wait_until_ready(timeout=30):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        try:
            urllib.request.urlopen(BASE_URL + "/health", timeout=1).close()
            return True
        except (urllib.error.URLError, ConnectionError):
            time.sleep(0.5)
    return False


def check(path):
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(BASE_URL + path, timeout=5) as response:
            code = response.status
    except urllib.error.HTTPError as error:
        code = error.code
    elapsed = time.perf_counter() - start
    passed = code == 200 and elapsed < LIMIT_SECONDS
    result = "ok" if passed else "FAIL"
    print(f"{path} status={code} time={elapsed:.3f}s limit={LIMIT_SECONDS}s {result}")
    return passed


def main():
    server = subprocess.Popen(
        [sys.executable, "manage.py", "runserver", "127.0.0.1:8000", "--noreload"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    try:
        if not wait_until_ready():
            print("server did not start")
            return 1
        results = [check(path) for path in PATHS]
        return 0 if all(results) else 1
    finally:
        server.terminate()
        server.wait(timeout=10)


if __name__ == "__main__":
    sys.exit(main())
