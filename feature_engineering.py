#Parses every csv in the data directory into a feature parquet and a label parquet (written to data/features_and_labels/)
#After a csv is processed, it is moved into data/processed/ so it won't be reprocessed on the next run
import glob
import os
import shutil
import pandas as pd
import store

CURR_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.normpath(os.path.join(CURR_DIR, "data"))
PROCESSED_DIR = os.path.join(DATA_DIR, "processed")

FEATURES = ["YEAR", "MONTH", "DAY_OF_WEEK", "OP_UNIQUE_CARRIER", "ORIGIN", "DEST", "CRS_DEP_TIME", "DEP_TIME_BLK", "CRS_ARR_TIME", "ARR_TIME_BLK", "CRS_ELAPSED_TIME", "DISTANCE", "DISTANCE_GROUP"]
                                                                                                        
LABELS = ["ARR_DEL15","ARR_DELAY_NEW"]                                                                  #ARR_DEL15 is a yes or no for 15+ minutes delayed. ARR_DELAY_NEW is how many minutes delayed

FLAGS = ["CANCELLED", "DIVERTED"]

def process_one(path):
    df = pd.read_csv(path, usecols=FEATURES + LABELS + FLAGS)
    mask = (df["CANCELLED"] != 1) & (df["DIVERTED"] != 1)                   
    filtered_df = df[mask].copy()                                                                       #cancelled/diverted flights never arrive, so those rows are dropped

    X = filtered_df[FEATURES]
    y = filtered_df[LABELS]
    return X, y


if __name__ == "__main__":
    csvs = sorted(glob.glob(os.path.join(DATA_DIR, "*.csv")))
    if not csvs:
        raise SystemExit(f"no CSVs found in {DATA_DIR}")

    for path in csvs:
        stem = os.path.splitext(os.path.basename(path))[0]                                              #splits a file into [filename, file extension]

        X, y = process_one(path)
        store.save(f"features_and_labels/{stem}_features.parquet", X)
        store.save(f"features_and_labels/{stem}_labels.parquet", y)

        shutil.move(path, os.path.join(PROCESSED_DIR, os.path.basename(path)))                          #move the csv aside so the next run won't reprocess it
        print(f"processed {stem}: features {X.shape}, labels {y.shape} -> moved csv to processed/")
