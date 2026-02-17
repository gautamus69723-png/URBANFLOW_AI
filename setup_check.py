#!/usr/bin/env python
"""
UrbanFlow AI Setup Checker
Verifies all dependencies and provides setup guidance
"""

import sys
import subprocess
import os

def check_python_version():
    """Check if Python version is 3.8+"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print(f"❌ Python 3.8+ required (you have {version.major}.{version.minor})")
        return False
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    return True

def check_package(package_name, import_name=None):
    """Check if a package is installed"""
    if import_name is None:
        import_name = package_name
    try:
        __import__(import_name)
        print(f"✓ {package_name}")
        return True
    except ImportError:
        print(f"❌ {package_name} - Not installed")
        return False

def check_file(filepath):
    """Check if a required file exists"""
    if os.path.exists(filepath):
        print(f"✓ {filepath}")
        return True
    else:
        print(f"❌ {filepath} - Missing")
        return False

def check_sumo():
    """Check if SUMO is installed"""
    try:
        result = subprocess.run(['sumo', '--version'], 
                              capture_output=True, text=True, timeout=5)
        if result.returncode == 0:
            print(f"✓ SUMO - {result.stdout.split()[0]}")
            return True
    except (FileNotFoundError, subprocess.TimeoutExpired):
        pass
    print("⚠ SUMO not found - Needed for sumo_controller.py")
    print("  Download from: https://sumo.dlr.de/")
    return False

print("\n" + "="*50)
print("UrbanFlow AI - Setup Verification")
print("="*50 + "\n")

print("Python Environment:")
python_ok = check_python_version()

print("\nRequired Packages:")
packages_ok = all([
    check_package("streamlit"),
    check_package("opencv-python", "cv2"),
    check_package("numpy"),
    check_package("traci"),
])

print("\nConfiguration Files:")
files_ok = all([
    check_file("sumo_simulation/urban.net.xml"),
    check_file("sumo_simulation/urban.rou.xml"),
    check_file("sumo_simulation/urban.sumocfg"),
    check_file("python_control/sumo_controller.py"),
    check_file("dashboard/app.py"),
])

print("\nOptional Dependencies:")
sumo_ok = check_sumo()

print("\n" + "="*50)
if python_ok and packages_ok and files_ok:
    print("✓ Setup complete! Ready to run.")
    print("\nQuick Start:")
    print("  1. Run SUMO Controller:")
    print("     cd python_control && python sumo_controller.py")
    print("  2. Run Dashboard (in another terminal):")
    print("     cd dashboard && streamlit run app.py")
    if not sumo_ok:
        print("\n⚠ Note: Install SUMO from https://sumo.dlr.de/ to run sumo_controller.py")
else:
    print("❌ Setup incomplete. Please install missing packages:")
    print("   pip install -r requirements.txt")
print("="*50 + "\n")
