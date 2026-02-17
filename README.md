# UrbanFlow AI - Traffic Management System

An intelligent traffic management system using SUMO simulation and AI-powered dashboard.

## Project Structure

- `python_control/`: SUMO traffic controller
- `dashboard/`: Streamlit web dashboard
- `sumo_simulation/`: SUMO network and route configuration
- `report/`: Output reports and logs

## Installation

### Prerequisites
- Python 3.8+
- SUMO (Simulation of Urban MObility) - Download from https://sumo.dlr.de/

### Setup

1. Install Python dependencies:
```bash
pip install -r requirements.txt
```

## Running the Project

### Quick Start (Windows)
Use the provided run.bat script:

```bash
# Run SUMO controller
run.bat sumo

# Run Dashboard
run.bat dashboard
```

### Quick Start (Mac/Linux)
Use the provided run.sh script:

```bash
# Make it executable
chmod +x run.sh

# Run SUMO controller
./run.sh sumo

# Run Dashboard
./run.sh dashboard
```

### Manual Setup

#### Option 1: Run SUMO Controller (Simulation)
```bash
cd python_control
python sumo_controller.py
```

#### Option 2: Run Dashboard (Real-time visualization)
```bash
cd dashboard
streamlit run app.py
```

#### Option 3: Run Both (Recommended)
Open two terminals:

**Terminal 1 - Start SUMO Simulation:**
```bash
cd python_control
python sumo_controller.py
```

**Terminal 2 - Start Dashboard:**
```bash
cd dashboard
streamlit run app.py
```

## Configuration

- SUMO network: `sumo_simulation/urban.net.xml`
- Routes: `sumo_simulation/urban.rou.xml`
- SUMO config: `sumo_simulation/urban.sumocfg`

## Features

- Real-time traffic light optimization
- Vehicle density detection
- Swarm-based cooperative traffic management
- Live dashboard monitoring
