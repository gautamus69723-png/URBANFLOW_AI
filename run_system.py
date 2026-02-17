"""
UrbanFlow AI - System Runner
Unified script to launch SUMO simulation and dashboard
"""

import subprocess
import sys
import os

PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def run_sumo():
    sumo_script = os.path.join(PROJECT_ROOT, 'sumo_simulation', 'sumo_controller.py')
    print("Launching SUMO simulation...")
    return subprocess.Popen([sys.executable, sumo_script])


def run_dashboard():
    dashboard_script = os.path.join(PROJECT_ROOT, 'dashboard', 'app.py')
    print("Launching Streamlit dashboard...")
    return subprocess.Popen([sys.executable, '-m', 'streamlit', 'run', dashboard_script])


def main():
    print("UrbanFlow AI - Unified System Runner")
    sumo_proc = run_sumo()
    dashboard_proc = run_dashboard()
    print("Both SUMO simulation and dashboard launched.")
    print("Press Ctrl+C to terminate both.")
    try:
        sumo_proc.wait()
        dashboard_proc.wait()
    except KeyboardInterrupt:
        print("Terminating processes...")
        sumo_proc.terminate()
        dashboard_proc.terminate()
        print("Shutdown complete.")

if __name__ == "__main__":
    main()
