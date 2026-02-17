"""
UrbanFlow AI - Intelligent Traffic Management System
Main entry point for the application
"""

import sys
from pathlib import Path

# Add project root to path
PROJECT_ROOT = Path(__file__).parent
sys.path.insert(0, str(PROJECT_ROOT))

from config.settings import LOG_FILE, LOGS_DIR
from utils.logger import get_logger
from ai_engine.congestion_model import CongestionModel
from ai_engine.swarm_logic import SwarmLogic
from detection.yolo_detection import YOLODetector
from utils.traffic_data import TrafficDataCollector


def initialize_system():
    """Initialize the UrbanFlow AI system"""
    logger = get_logger()
    logger.info("Initializing UrbanFlow AI System...")
    
    # Initialize components
    congestion_model = CongestionModel()
    swarm_logic = SwarmLogic()
    detector = YOLODetector()
    data_collector = TrafficDataCollector(log_file=LOG_FILE)
    
    logger.info("System initialized successfully")
    return {
        'congestion_model': congestion_model,
        'swarm_logic': swarm_logic,
        'detector': detector,
        'data_collector': data_collector,
        'logger': logger
    }


def main():
    """Main application entry point"""
    try:
        logger = get_logger()
        logger.info("=" * 60)
        logger.info("UrbanFlow AI - Intelligent Traffic Management System")
        logger.info("=" * 60)
        
        # Initialize system
        system = initialize_system()
        
        logger.info("System is ready to accept commands")
        logger.info("Available modules:")
        logger.info("  - Congestion Model")
        logger.info("  - Swarm Logic")
        logger.info("  - Vehicle Detection (YOLO)")
        logger.info("  - Traffic Data Collector")
        logger.info("")
        logger.info("Run 'python dashboard/app.py' to start the dashboard")
        logger.info("Run sumo_controller.py to start SUMO simulation")
        
    except Exception as e:
        logger = get_logger()
        logger.error(f"Fatal error during initialization: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
