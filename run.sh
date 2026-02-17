#!/bin/bash

# UrbanFlow AI - Traffic Management System

if [ "$1" == "sumo" ]; then
    echo "Starting SUMO Traffic Controller..."
    cd python_control
    python sumo_controller.py
elif [ "$1" == "dashboard" ]; then
    echo "Starting Streamlit Dashboard..."
    cd dashboard
    streamlit run app.py
elif [ "$1" == "both" ]; then
    echo "Starting both SUMO and Dashboard..."
    echo "Open this in one terminal for SUMO:"
    echo "  python_control/sumo_controller.py"
    echo "Open this in another terminal for Dashboard:"
    echo "  dashboard/app.py"
else
    echo "UrbanFlow AI - Traffic Management System"
    echo ""
    echo "Usage: ./run.sh [command]"
    echo ""
    echo "Commands:"
    echo "  sumo       - Run SUMO traffic controller"
    echo "  dashboard  - Run Streamlit dashboard"
    echo "  both       - Instructions for running both"
    echo ""
    echo "Example:"
    echo "  ./run.sh sumo"
fi
