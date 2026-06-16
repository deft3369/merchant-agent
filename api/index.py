import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mangum import Mangum

from src.main import app

handler = Mangum(app)
