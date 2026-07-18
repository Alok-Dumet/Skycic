#Shared data prep for the model notebooks (train_LR / train_SVM / train_NN)
#Each notebook imports from here so every model sees the same load/split/transform/scoring logic
import glob
import os
import numpy as np
import pandas as pd
from scipy.sparse import hstack, csr_matrix
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler, OneHotEncoder, PolynomialFeatures
from sklearn.decomposition import TruncatedSVD
from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score
import store

NUMERIC = ["CRS_DEP_TIME", "CRS_ARR_TIME", "CRS_ELAPSED_TIME", "DISTANCE", "DISTANCE_GROUP"]
CATEGORICAL = ["YEAR", "MONTH", "DAY_OF_WEEK", "OP_UNIQUE_CARRIER", "ORIGIN", "DEST", "DEP_TIME_BLK", "ARR_TIME_BLK"]


def load():                                                                                             #loads every month's parquet, returns the full feature frame X and the ARR_DEL15 label y
    features_dir = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "data", "features_and_labels"))
    stems = sorted(
        os.path.basename(p).removesuffix("_features.parquet")
        for p in glob.glob(os.path.join(features_dir, "*_features.parquet"))
    )

    feature_dfs, label_dfs = [], []
    for stem in stems:
        X = store.load(f"features_and_labels/{stem}_features.parquet")
        y = store.load(f"features_and_labels/{stem}_labels.parquet")
        assert len(X) == len(y), f"Row mismatch for stem '{stem}': {len(X)} features vs {len(y)} labels"
        feature_dfs.append(X)
        label_dfs.append(y)

    X = pd.concat(feature_dfs, axis=0, ignore_index=True)
    y = pd.concat(label_dfs, axis=0, ignore_index=True)["ARR_DEL15"]                                     #1 = delayed 15+ min
    return X, y


def load_split(test_size=0.2, random_state=42):                                                         #loads the data and splits it. random_state is fixed so every model sees the same rows
    X, y = load()
    return train_test_split(X, y, test_size=test_size, random_state=random_state, stratify=y)


def build_feature_spaces(X_train, X_val):                                                               #builds the 4 feature spaces (performs no, log, polynomial, and SVD transformations). All data is turneded into Compressed Sparse Rows. Categorical data is one-hot encoded
    ohe = OneHotEncoder(handle_unknown="ignore")
    cat_tr = ohe.fit_transform(X_train[CATEGORICAL])
    cat_va = ohe.transform(X_val[CATEGORICAL])

    num_tr = X_train[NUMERIC].to_numpy(dtype=float)
    num_va = X_val[NUMERIC].to_numpy(dtype=float)

    scaler = StandardScaler()                                                                           #None -- just scale the numerical data
    num_tr_s = scaler.fit_transform(num_tr)
    num_va_s = scaler.transform(num_va)
    X_train_none = hstack([csr_matrix(num_tr_s), cat_tr]).tocsr()
    X_val_none = hstack([csr_matrix(num_va_s), cat_va]).tocsr()

    skew = pd.DataFrame(num_tr, columns=NUMERIC).skew()                                                 #Log -- log transform only the skewed numerical data, then scale
    skewed_pos = [i for i, c in enumerate(NUMERIC) if abs(skew[c]) > 0.5]
    num_tr_log = num_tr.copy()
    num_va_log = num_va.copy()
    num_tr_log[:, skewed_pos] = np.log1p(num_tr_log[:, skewed_pos])
    num_va_log[:, skewed_pos] = np.log1p(num_va_log[:, skewed_pos])
    log_scaler = StandardScaler()
    X_train_log = hstack([csr_matrix(log_scaler.fit_transform(num_tr_log)), cat_tr]).tocsr()
    X_val_log = hstack([csr_matrix(log_scaler.transform(num_va_log)), cat_va]).tocsr()

    poly = PolynomialFeatures(degree=2, interaction_only=True, include_bias=False)                      #Polynomial -- 2-degree polynomial transformations done on scaled numerical data only
    X_train_poly = hstack([csr_matrix(poly.fit_transform(num_tr_s)), cat_tr]).tocsr()
    X_val_poly = hstack([csr_matrix(poly.transform(num_va_s)), cat_va]).tocsr()

    svd = TruncatedSVD(n_components=100, random_state=42)                                               #SVD -- TruncatedSVD applied on the None-transformed matrices
    X_train_svd = svd.fit_transform(X_train_none)
    X_val_svd = svd.transform(X_val_none)
    print(f"SVD kept {svd.explained_variance_ratio_.sum():.1%} of variance in 100 components\n")

    return {
        "None":       (X_train_none, X_val_none),
        "Log":        (X_train_log,  X_val_log),
        "Polynomial": (X_train_poly, X_val_poly),
        "SVD":        (X_train_svd,  X_val_svd),
    }


def score(y_train, train_preds, y_val, val_preds, **extra):                                             #builds one metrics row
    return {
        **extra,
        "Train Accuracy": accuracy_score(y_train, train_preds),
        "Val Accuracy": accuracy_score(y_val, val_preds),
        "Precision": precision_score(y_val, val_preds),
        "Recall": recall_score(y_val, val_preds),
        "F1": f1_score(y_val, val_preds),
    }
