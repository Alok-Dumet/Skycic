import os
import pandas as pd

import store

CURR_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(CURR_DIR, "data"))

CSV = "May2026.csv"

FEATURES = ["MONTH", "DAY_OF_WEEK", "OP_UNIQUE_CARRIER", "ORIGIN", "DEST", "CRS_DEP_TIME", "DEP_TIME_BLK", "CRS_ARR_TIME", "ARR_TIME_BLK", "CRS_ELAPSED_TIME", "DISTANCE", "DISTANCE_GROUP"]

LABELS = ["ARR_DEL15","ARR_DELAY_NEW"]                                                          #ARR_DEL15 is a yes or no for 15+ minutes delayed. ARR_DELAY_NEW is how many minutes delayed

FLAGS = ["CANCELLED", "DIVERTED"]

def split_features_labels(df):
    mask = (df["CANCELLED"] != 1) & (df["DIVERTED"] != 1)
    df = df[mask].copy()                                                                        #Cancelled/diverted flights never arrive, so those rows are dropped.

    X = df[FEATURES]
    y = df[LABELS]
    return X, y


if __name__ == "__main__":
    df = pd.read_csv(os.path.join(DATA_DIR, CSV), usecols=FEATURES + LABELS + FLAGS)
    print(f"loaded: {df.shape}")

    X, y = split_features_labels(df)
    print(f"features: {X.shape}, labels: {y.shape}")
    print(X.head())
    print(y.head())

    stem = os.path.splitext(CSV)[0]                                                             #Splits into [filename, extension]
    store.save(f"processed/{stem}_features.parquet", X)
    store.save(f"processed/{stem}_labels.parquet", y)
    print(f"saved to data/processed/{stem}_*.parquet")
