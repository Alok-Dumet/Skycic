import os
import pickle
import pandas as pd


                                                                                                        #all keys resolve under the repo's data/ tree
STORE_DIR = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data"))
def _path(key):                                                                                         #returns an absolute path to specified path and reject keys that escape the data directory
    full = os.path.normpath(os.path.join(STORE_DIR, key))
    if not full.startswith(STORE_DIR + os.sep):
        raise ValueError(f"key escapes storage root: {key}")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    return full


def save(key, data):                                                                                    #saves dataframe "data" as a parquet/csv/pkl file at path "path" within the data directory
    path = _path(key)
    if key.endswith(".parquet"):
        data.to_parquet(path)
    elif key.endswith(".csv"):
        data.to_csv(path, index=False)
    elif key.endswith(".pkl"):
        with open(path, "wb") as file:
            pickle.dump(data, file)
    else:
        raise ValueError(f"unsupported extension for save: {key}")


def exists(key):                                                                                        #True if something is already stored at this key
    return os.path.exists(_path(key))


def load(key):                                                                                          #returns a dataframe loaded from a parquet/csv/pkl file located at path "path" within the data folder
    path = _path(key)
    if not os.path.exists(path):
        raise FileNotFoundError(f"no object stored at key: {key}")
    if key.endswith(".parquet"):
        return pd.read_parquet(path)
    elif key.endswith(".csv"):
        return pd.read_csv(path)
    elif key.endswith(".pkl"):
        with open(path, "rb") as file:
            return pickle.load(file)
    else:
        raise ValueError(f"unsupported extension for load: {key}")
