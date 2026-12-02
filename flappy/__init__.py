from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
ASSETS_DIR = BASE_DIR / "assets"
CONFIG_PATH = BASE_DIR / "config" / "config-feedforward.txt"
MODEL_PATH = BASE_DIR / "models" / "best_genome.pkl"
