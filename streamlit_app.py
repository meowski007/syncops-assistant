"""
Streamlit Community Cloud entry point for SyncOps Assistant.

Streamlit Cloud runs a single process, so this launcher prepares the synthetic
database, starts the FastAPI backend in a background thread, and then runs the
existing dashboard (dashboard/app.py) against it.
DISCLOSURE: ALL DATA IS DETERMINISTIC SYNTHETIC DATA.
"""

import runpy
import subprocess
import sys
import threading
import time
from pathlib import Path

import requests
import streamlit as st

ROOT = Path(__file__).resolve().parent
API_PORT = 8000


@st.cache_resource(show_spinner="Preparing synthetic data and starting the API...")
def bootstrap() -> bool:
    for step in (["scripts/seed_data.py"], ["-m", "pipeline.run"], ["-m", "forecasting.train"]):
        subprocess.run([sys.executable, *step], cwd=ROOT, check=True)

    import uvicorn

    def serve():
        uvicorn.run("app.main:app", host="127.0.0.1", port=API_PORT, log_level="warning")

    threading.Thread(target=serve, daemon=True).start()
    for _ in range(60):
        try:
            if requests.get(f"http://127.0.0.1:{API_PORT}/health", timeout=1).ok:
                return True
        except requests.exceptions.RequestException:
            time.sleep(0.5)
    return False


if not bootstrap():
    st.error("The backend API did not start. Please refresh in a minute.")
    st.stop()

sys.path.insert(0, str(ROOT))
runpy.run_path(str(ROOT / "dashboard" / "app.py"), run_name="__main__")
