import glob
import os
import pandas as pd

import store

CURR_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(CURR_DIR, "data"))

FEATURES = ["YEAR", "MONTH", "DAY_OF_WEEK", "OP_UNIQUE_CARRIER", "ORIGIN", "DEST", "CRS_DEP_TIME", "DEP_TIME_BLK", "CRS_ARR_TIME", "ARR_TIME_BLK", "CRS_ELAPSED_TIME", "DISTANCE", "DISTANCE_GROUP"]

LABELS = ["ARR_DEL15","ARR_DELAY_NEW"]                                                          #ARR_DEL15 is a yes or no for 15+ minutes delayed. ARR_DELAY_NEW is how many minutes delayed

FLAGS = ["CANCELLED", "DIVERTED"]

def split_features_labels(df):
    mask = (df["CANCELLED"] != 1) & (df["DIVERTED"] != 1)
    df = df[mask].copy()                                                                        #Cancelled/diverted flights never arrive, so those rows are dropped.

    X = df[FEATURES]
    y = df[LABELS]
    return X, y


def process_one(path):
    frame = pd.read_csv(path, usecols=FEATURES + LABELS + FLAGS)
    X, y = split_features_labels(frame)
    return X, y


if __name__ == "__main__":
    csvs = sorted(glob.glob(os.path.join(DATA_DIR, "*.csv")))
    if not csvs:
        raise SystemExit(f"no CSVs found in {DATA_DIR}")

    for path in csvs:
        stem = os.path.splitext(os.path.basename(path))[0]
        feat_key = f"processed/{stem}_features.parquet"
        label_key = f"processed/{stem}_labels.parquet"

        if store.exists(feat_key) and store.exists(label_key):                                  #the output files are the cache — skip CSVs already processed
            print(f"skip {stem} (already processed)")
            continue

        X, y = process_one(path)
        store.save(feat_key, X)
        store.save(label_key, y)
        print(f"processed {stem}: features {X.shape}, labels {y.shape}")
