import pandas as pd
from app.config import settings
import os
from typing import List, Dict


def to_excel(data: List[Dict], token: str) -> str:
    df = pd.json_normalize(data, sep='_')
    path = os.path.join(settings.OUTPUT_DIR, f"{token}.xls")
    df.to_excel(path, index=False)
    return path


def to_csv(data: List[Dict], token: str) -> str:
    df = pd.json_normalize(data, sep='_')
    path = os.path.join(settings.OUTPUT_DIR, f"{token}.csv")
    df.to_csv(path, index=False)
    return path