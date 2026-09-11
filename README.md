## Machine Learning Experiments

The `ml/` directory contains a collection of Jupyter notebooks used to evaluate several supervised learning approaches for flight delay prediction. Each notebook explores different feature transformations, hyperparameter settings, and levels of regularization to understand how model performance changes under varying conditions.

### Notebooks

| Notebook          | Description                                                                                                                                   |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| `train_LR.ipynb`  | Experiments with **Logistic Regression**, testing different regularization strengths (L1/L2), feature transformations, and model parameters.  |
| `train_SVM.ipynb` | Experiments with **Support Vector Machines (SVMs)** using different kernels and regularization values to evaluate classification performance. |
| `train_NN.ipynb`  | Experiments with **Neural Networks**, varying network architectures, training parameters, and regularization techniques.                      |

### Experiment Goals

The experiment was designed to see if a model could pick up a pattern in official flight records that could indicate whether a flight would be delayed or not.

### Results

Initial results showed poor predictive performance across all models, suggesting that the current feature set does not fully capture the factors that influence flight delays. Future improvements may include incorporating:

* Weather data
* Air traffic congestion metrics
* Airport operational statistics
* FAA SWIM data sources
* Additional temporal and geographic features
