from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_PATH = BASE_DIR / "modeloCNN.h5"
EXCEL_LOG_PATH = BASE_DIR / "registro_envases.xlsx"
CLASS_FOLDERS = ["MrTea", "Pepsi", "No_Identificados"]

CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAPTURE_BOX_WIDTH = 250
CAPTURE_BOX_HEIGHT = 460
TARGET_IMAGE_WIDTH = 224
TARGET_IMAGE_HEIGHT = 320