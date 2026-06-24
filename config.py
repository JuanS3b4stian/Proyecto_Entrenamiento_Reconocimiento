from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
MODEL_PATH = BASE_DIR / "modeloCNN.h5"
EXCEL_LOG_PATH = BASE_DIR / "registro_envases.xlsx"
CLASS_FOLDERS = ["MrTea", "Sprite", "No_Identificados"]

CAMERA_WIDTH = 1280
CAMERA_HEIGHT = 720
CAPTURE_BOX_SIZE = 360
TARGET_IMAGE_SIZE = 224

CAPTURE_GUIDE = [
	"Luz uniforme, evita sombras y reflejos",
	"Fondo limpio y preferiblemente sólido",
	"Captura frontal, lateral, superior y diagonal",
	"Mantén la distancia y el enfoque constantes",
	"Evita manos, ruido y objetos extra",
]