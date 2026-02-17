# Getting Started with UrbanFlow AI

## ✓ Setup Complete!

Your UrbanFlow AI project is fully configured and ready to run.

### Quick Start (Windows)

**Option 1: Using the Run Script**
```powershell
# Run SUMO Traffic Controller
.\run.bat sumo

# In another terminal, run Dashboard
.\run.bat dashboard
```

**Option 2: Manual Command Line**

Terminal 1 - SUMO Controller:
```powershell
cd python_control
python sumo_controller.py
```

Terminal 2 - Streamlit Dashboard:
```powershell
cd dashboard
streamlit run app.py
```

### Quick Start (Mac/Linux)

**Option 1: Using the Run Script**
```bash
# Make scripts executable (first time only)
chmod +x run.sh

# Run SUMO Traffic Controller
./run.sh sumo

# In another terminal, run Dashboard
./run.sh dashboard
```

**Option 2: Manual Command Line**

Terminal 1 - SUMO Controller:
```bash
cd python_control
python sumo_controller.py
```

Terminal 2 - Streamlit Dashboard:
```bash
cd dashboard
streamlit run app.py
```

## Project Structure

```
UrbanFlow_AI/
├── python_control/        # SUMO traffic controller
│   └── sumo_controller.py
├── dashboard/             # Streamlit web interface
│   └── app.py
├── sumo_simulation/       # SUMO network files
│   ├── urban.net.xml
│   ├── urban.rou.xml
│   └── urban.sumocfg
├── report/               # Output reports (generated)
├── requirements.txt      # Python dependencies
├── setup_check.py       # Dependency verification
├── run.bat             # Windows launcher
├── run.sh              # Linux/Mac launcher
└── README.md           # Full documentation
```

## System Components

### 1. SUMO Traffic Controller (`python_control/sumo_controller.py`)
- Connects to SUMO simulation
- Monitors vehicle density at traffic lights
- Implements adaptive traffic light control
- Uses swarm logic for cooperative traffic management
- **Run**: `python sumo_controller.py`

### 2. Streamlit Dashboard (`dashboard/app.py`)
- Real-time visualization of traffic data
- Vehicle count detection
- Green light timing recommendations
- Live camera feed processing (if camera available)
- **Run**: `streamlit run app.py`
- **Access**: http://localhost:8501

## Available Commands

### Verify Setup
```powershell
python setup_check.py
```

### View Configuration
- SUMO Network: `sumo_simulation/urban.net.xml`
- Routes: `sumo_simulation/urban.rou.xml`
- Config: `sumo_simulation/urban.sumocfg`

## Troubleshooting

### Dashboard appears blank
- Ensure camera permissions are enabled
- Check webcam is connected and working
- The app generates random vehicle counts if camera fails

### SUMO GUI doesn't appear
- Ensure SUMO is installed: https://sumo.dlr.de/
- Check SUMO is in system PATH
- The script will output errors if SUMO can't be found

### Module not found errors
- Run: `python -m pip install -r requirements.txt`
- Or run setup_check.py to see missing packages

## Key Features

✓ Adaptive traffic light control based on vehicle density
✓ Swarm-based cooperative traffic management
✓ Real-time dashboard visualization
✓ Vehicle detection and counting
✓ Exception handling and error recovery
✓ Cross-platform support (Windows, Mac, Linux)

## Next Steps

1. Run the SUMO controller: `cd python_control && python sumo_controller.py`
2. In another terminal, start the dashboard: `cd dashboard && streamlit run app.py`
3. Open http://localhost:8501 in your browser
4. Monitor traffic simulation and optimization in real-time

---
For more information, see README.md
