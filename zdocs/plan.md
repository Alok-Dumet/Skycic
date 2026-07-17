## Phase 1 — build it locally

### 1. Project setup
- [x] Git repo, `.gitignore`, `requirements.txt`

### 2. Load the data
- [x] `bts_loader.py` — read the BTS CSV files into pandas

### 3. Storage helper
- [x] `store.py` — one small helper with `save(key, data)` and `load(key)`. Every file
      read/write goes through it, so switching to cloud storage later is a tiny change
      instead of a rewrite

### 4. Turn raw data into model inputs
- [x] `feature_engineering.py` — for each CSV: drop cancelled/diverted flights, split the
      columns into **inputs** (features) and **answers** (labels), and save them as
      `.parquet` files through the storage helper

### 5. Train the model
- [ ] `ml/train.py` — load the features, train a model to predict "late 15+ min?" (and, as a
      stretch, "how many minutes?"). Save the trained model through the storage helper
- [ ] `ml/evaluate.py` — score the model (accuracy / F1 for yes-no, MAE / RMSE for minutes)
      and show which inputs mattered most

### 6. Serve predictions
- [ ] `api/app.py` — a small FastAPI service with a `/predict` endpoint that loads the model
      and returns a prediction, plus a `/health` check
- [ ] `api/Dockerfile` — package the API so it runs the same everywhere
- [ ] Run it locally and confirm `/predict` returns a real answer

### 7. Web interface
- [ ] `streamlit_app.py` — a form where you pick a flight (airports, airline, date/time) and
      see the predicted delay, plus a page showing the model's accuracy
- [ ] Run it locally against the API

### 8. Automated checks
- [ ] `.github/workflows/ci.yml` — on each push, lint the code, run tests, and build the
      Docker image (no deploying yet)

**Done when:** you can open the Streamlit app, enter a flight, and get a real prediction —
model, API, and UI all running on your machine.

## Phase 1.5 — move it to the cloud (only when ready)

### 1. Create cloud resources (Terraform)
- [ ] An S3 bucket to hold data and models
- [ ] A permission role limited to just that bucket
- [ ] A registry (ECR) to store the Docker image

### 2. Point storage at the cloud
- [ ] Add an S3 option inside `store.py` (a flag picks local vs. cloud). Nothing else in the
      code has to change
- [ ] Re-run training using S3

### 3. Deploy
- [ ] Have CI push the Docker image to the registry
- [ ] Run the API + UI on a small server (EC2 or ECS Fargate)
- [ ] Confirm it works at a public URL

**Done when:** a public URL where anyone can enter a flight and get a prediction, all set up
through Terraform and CI.

## Phase 2 — optional

### 1. Streaming
- [ ] Kafka in Docker; replay flight records as if they were a live feed

### 2. Caching
- [ ] Redis to remember recent predictions

### 3. Kubernetes
- [ ] Test locally with `kind`/`minikube`, then a brief EKS deploy — record a demo, then
      tear it down right away (EKS costs ~$72/month if left running)

### 4. Monitoring
- [ ] Prometheus + Grafana dashboard: request rate, latency, cache hits

**Done when:** you have a recorded demo of the streaming/monitoring setup, with nothing left
running that costs money.

## Stretch ideas (if time allows)

- **Congestion features** — count how many other flights share the same airport and hour on
  the same day (`OriginDepVolume` / `DestArrVolume`). Safe to use because it's built only
  from scheduled info. Add it behind a toggle and keep it only if it improves accuracy — the
  airport/time inputs may already capture most of this. (Needs the flight-date column, so
  re-download the data with `FL_DATE` included first.)
- **Weather** — join in NOAA/METAR weather by airport, date, and hour; measure how much it
  helps over the weatherless model.
- **Previous-flight delay** — a plane running late on its earlier leg tends to stay late.
  Feed the prior leg's delay in as an input (carefully, to avoid leaking the answer).
- **Better minute predictions** — group delays into buckets, or use a two-step "late?
  → how late?" model.

## Repo structure

A file sits at the top level unless there are two or more related files, which then go in a
folder. Only `data/` needs to exist up front.

```
Skycic/
├── store.py                    # save(key)/load(key) storage helper
├── bts_loader.py               # reads the BTS CSVs
├── feature_engineering.py      # turns CSVs into feature + label files
├── streamlit_app.py            # web UI
├── ml/
│   ├── train.py                # trains the model
│   ├── evaluate.py             # scores the model
│   └── model.pkl               # the trained model
├── api/
│   ├── app.py                  # FastAPI /predict + /health
│   └── Dockerfile              # packages the API
├── zdocs/
│   ├── plan.md                 # this file
│   ├── bts-columns.md          # every column the data offers
│   └── phase1-columns.md       # the columns we actually use
├── data/                       # CSVs + generated files (git-ignored)
├── infra/                      # Terraform, added in Phase 1.5
├── opensky/                    # archived earlier approach — not used
├── .github/workflows/ci.yml    # automated checks
└── README.md
```

## Tech stack

| Layer | Phase 1 (core) | Phase 2 (optional) |
|---|---|---|
| Data | DOT/BTS on-time performance dataset | — |
| Processing | pandas, numpy | Kafka (simulated streaming) |
| Modeling | scikit-learn or XGBoost, matplotlib | — |
| Storage | Local filesystem (S3 in Phase 1.5) | Redis (caching) |
| Serving | FastAPI | — |
| Interface | Streamlit | Grafana (+ Prometheus) |
| Infra | Terraform, Docker, EC2/ECS Fargate | Kubernetes (EKS) |
| CI/CD | GitHub Actions | — |
