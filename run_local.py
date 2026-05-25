import sys

from backend.app import app


if __name__ == "__main__":
    log = open("server.combined.log", "a", buffering=1)
    sys.stdout = log
    sys.stderr = log
    app.run(host="0.0.0.0", port=5000, debug=False, use_reloader=False)
