# Insurance Charges Prediction (XGBoost + MLflow)

Trains an XGBoost regressor on `dataset.csv` to predict insurance charges, and logs the run and model to MLflow.

## 1. Go to the example directory

```bash
cd docs-site/insurance
```

## 2. Create and activate a virtual environment

```bash
uv venv myenv --python 3.11
source myenv/bin/activate
```

## 3. Install requirements

```bash
uv pip install -r requirements.txt
```

## 4. Set environment variables

```bash
export EXPERIMENT_NAME=ins_demo_exp
export REGISTERED_MODEL_NAME=ins_model
export MLFLOW_TRACKING_TOKEN=$(cat $MLFLOW_TOKEN_PATH)
```

Optional training parameters:

| Variable        | Default | Description                     |
|-----------------|---------|---------------------------------|
| `DATASET_PATH`  | `.`     | Directory containing `dataset.csv` |
| `EPOCHS`        | `100`   | Number of boosting rounds       |
| `LEARNING_RATE` | `0.1`   | Learning rate                   |
| `MAX_DEPTH`     | `6`     | Maximum tree depth              |

## 5. Train the model

```bash
python train.py
```
