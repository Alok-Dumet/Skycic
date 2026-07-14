import numpy as np
import pandas as pd
import os


CURR_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(CURR_DIR, "..", "data", "historical"))

CSV = "May2026.csv"

df = pd.read_csv(os.path.join(DATA_DIR, CSV))

print(f"shape: {df.shape}")
print(f"columns: {list(df.columns)}")
print(df.head())
print(df["DEP_DEL15"].value_counts(dropna=False))

