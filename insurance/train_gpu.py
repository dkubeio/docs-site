import json
import os
import subprocess
import tempfile
import time

import mlflow
import numpy as np
import pandas as pd
import xgboost as xgb
from mlflow.entities import Metric
from mlflow.models import ModelSignature
from mlflow.tracking import MlflowClient
from mlflow.types.schema import ColSpec, Schema
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
import warnings
warnings.filterwarnings("ignore", message=".*mismatched devices.*")

CONFIG_PBTXT = """backend: "fil"
max_batch_size: 32768
input [
  {{
    name: "input__0"
    data_type: TYPE_FP32
    dims: [ {n_features} ]
  }}
]
output [
  {{
    name: "output__0"
    data_type: TYPE_FP32
    dims: [ 1 ]
  }}
]
instance_group [{{ kind: KIND_GPU }}]
parameters [
  {{
    key: "model_type"
    value: {{ string_value: "xgboost_json" }}
  }},
  {{
    key: "output_class"
    value: {{ string_value: "false" }}
  }}
]
dynamic_batching {{ }}
"""


class MlflowEpochLogger(xgb.callback.TrainingCallback):
    """Log RMSE, MAE and R2 to MLflow after every boosting round.

    RMSE and MAE come from XGBoost's own evaluation of the eval sets, so no
    extra predictions are needed. R2 is derived from the RMSE:
    R2 = 1 - MSE / Var(y), which is exactly sklearn's r2_score.
    Metrics are buffered and sent with log_batch (at most 1000 per call).
    """

    def __init__(self, run_id, datasets, flush_every=100):
        # datasets: [(xgboost eval name, metric prefix, y values), ...]
        self.client = MlflowClient()
        self.run_id = run_id
        self.datasets = [(name, prefix, float(np.var(y))) for name, prefix, y in datasets]
        self.flush_every = flush_every
        self.buffer = []

    def _flush(self):
        for i in range(0, len(self.buffer), 1000):
            self.client.log_batch(self.run_id, metrics=self.buffer[i:i + 1000])
        self.buffer = []

    def after_iteration(self, model, epoch, evals_log):
        ts = int(time.time() * 1000)
        for name, prefix, y_var in self.datasets:
            log = evals_log.get(name, {})
            rmse = float(log["rmse"][-1])
            mae = float(log["mae"][-1])
            self.buffer += [
                Metric(f"root_mean_squared_error", rmse, ts, epoch),
                Metric(f"mean_absolute_error", mae, ts, epoch),
                Metric(f"r_squared", 1.0 - rmse ** 2 / y_var, ts, epoch),
            ]
        if (epoch + 1) % self.flush_every == 0:
            self._flush()
            print(f"step:{epoch} rmse:{rmse} mae:{mae}")
        return False  # False = keep training

    def after_training(self, model):
        self._flush()
        return model


def check_gpu(device):
    if not device.startswith("cuda"):
        return
    try:
        gpus = subprocess.run(
            ["nvidia-smi", "-L"], capture_output=True, text=True, check=True
        ).stdout.strip()
    except (FileNotFoundError, subprocess.CalledProcessError):
        raise SystemExit(
            "No NVIDIA GPU found (nvidia-smi failed). Run this on a GPU node, "
            "or set DEVICE=cpu."
        )
    print("GPUs:\n" + gpus)


def column_signature(feature_names, target_name):
    """Signature with the feature names as inputs and the target as output.

    This is what MLflow's Schema section shows. Triton itself takes the same
    features as one FP32 tensor, input__0, in this column order, and returns
    output__0 (the target); those tensor names are kept in the "triton"
    flavor of the MLmodel.
    """
    return ModelSignature(
        inputs=Schema([ColSpec("double", c) for c in feature_names]),
        outputs=Schema([ColSpec("double", target_name)]),
    )


def write_triton_repo(root, model_name, booster, feature_names, target_name,
                      signature, run_id):
    """Lay out a Triton model repository for the FIL backend under root."""
    version_dir = os.path.join(root, model_name, "1")
    os.makedirs(version_dir)
    booster.save_model(os.path.join(version_dir, "xgboost.json"))
    with open(os.path.join(root, model_name, "config.pbtxt"), "w") as f:
        f.write(CONFIG_PBTXT.format(n_features=len(feature_names)))
    mlmodel = {
        "artifact_path": "triton",
        "flavors": {"triton": {
            "backend": "fil",
            "model_name": model_name,
            "input": {"name": "input__0", "dtype": "float32",
                      "columns": list(feature_names)},
            "output": {"name": "output__0", "dtype": "float32",
                       "columns": [target_name]},
        }},
        "run_id": run_id,
        "signature": signature.to_dict(),
        "mlflow_version": mlflow.__version__,
        "utc_time_created": time.strftime("%Y-%m-%d %H:%M:%S", time.gmtime()),
    }
    with open(os.path.join(root, "MLmodel"), "w") as f:
        # MLmodel is YAML; JSON is valid YAML.
        json.dump(mlmodel, f, indent=2)


def train_and_log_model():
    INPUT_FILE = os.path.join(os.getenv("DATASET_PATH", "."), "dataset.csv")
    EXPERIMENT_NAME = os.getenv("EXPERIMENT_NAME") or os.getenv("PROJECT_NAME", "Default")
    MAX_ITER = int(os.getenv("EPOCHS", 5000))
    LEARNING_RATE = float(os.getenv("LEARNING_RATE", 0.1))
    MAX_DEPTH = int(os.getenv("MAX_DEPTH", 10))
    REGISTERED_MODEL_NAME = os.getenv("REGISTERED_MODEL_NAME", "insurance-gpu-triton")
    TRITON_MODEL_NAME = os.getenv("TRITON_MODEL_NAME", "insurance")
    DEVICE = os.getenv("DEVICE", "cuda")
    check_gpu(DEVICE)

    df = pd.read_csv(INPUT_FILE)
    X = df.drop(columns=["charges"]).astype("float64")
    y = df["charges"]
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=1211
    )
    n_features = X.shape[1]
    print("Feature order for input__0:", list(X.columns))

    mlflow.set_experiment(EXPERIMENT_NAME)
    with mlflow.start_run() as run:
        run_id = run.info.run_id
        mlflow.set_tags({"experiment_name": EXPERIMENT_NAME, "serving": "triton-fil-gpu"})
        client = MlflowClient()

        # XGBoost names the (only) eval set validation_0; the callback logs
        # its metrics as val_* after every epoch.
        epoch_logger = MlflowEpochLogger(run_id, [
            ("validation_0", "val", y_test),
        ])
        model = XGBRegressor(
            n_estimators=MAX_ITER,
            learning_rate=LEARNING_RATE,
            max_depth=MAX_DEPTH,
            random_state=42,
            objective="reg:squarederror",
            eval_metric=["rmse", "mae"],
            tree_method="hist",
            device=DEVICE,
            callbacks=[epoch_logger],
        )

        X_test_np = X_test.to_numpy()
        t_start = time.time()
        model.fit(
            X_train.to_numpy(), y_train.to_numpy(),
            eval_set=[(X_test_np, y_test.to_numpy())],
            verbose=False,
        )
        train_seconds = time.time() - t_start
        print(f"Trained {MAX_ITER} rounds on {DEVICE} in {train_seconds:.2f}s")

        preds = model.predict(X_test_np)
        r2 = r2_score(y_test, preds)
        mae = mean_absolute_error(y_test, preds)
        print(f"Evaluation  R2: {r2:.3f}  MAE: {mae:.2f}")

        mlflow.log_params({
            "n_estimators": MAX_ITER, "learning_rate": LEARNING_RATE,
            "max_depth": MAX_DEPTH, "device": DEVICE,
            "train_seconds": round(train_seconds, 2), "serving": "triton-fil",
            "feature_order": ",".join(X.columns),
        })
        #mlflow.log_metrics({"r2": r2, "mae": mae})

        # Log the Triton repository as an MLflow 3 logged model, so the
        # registered version has a models:/ source and its Schema shows.
        signature = column_signature(list(X.columns), "charges")
        logged = mlflow.initialize_logged_model(
            name="triton", source_run_id=run_id, model_type="triton"
        )
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "triton")
            write_triton_repo(repo, TRITON_MODEL_NAME, model.get_booster(),
                              list(X.columns), "charges", signature, run_id)
            # The logged model (what gets registered; Models tab of the run).
            client.log_model_artifacts(logged.model_id, repo)
            # The same files in the run's Artifacts tab, under triton/.
            mlflow.log_artifacts(repo, artifact_path="triton")
        mlflow.finalize_logged_model(logged.model_id, "READY")

    version = mlflow.register_model(
        f"models:/{logged.model_id}", REGISTERED_MODEL_NAME
    ).version
    MlflowClient().update_model_version(
        REGISTERED_MODEL_NAME, version,
        description=(
            "Triton FIL model on GPU.\n\n"
            f"Request: input__0, FP32, shape [batch, {n_features}], columns in "
            f"this order: {', '.join(X.columns)}.\n"
            "Response: output__0, FP32, shape [batch, 1] = predicted charges."
        ),
    )
    print(f"Registered {REGISTERED_MODEL_NAME} version {version}")
    print("Deploy it from ModelStudio's ML Registry with a GPU profile;")
    print("the format is detected as 'triton'.")
    return {"r2": r2, "mae": mae, "version": version}


if __name__ == "__main__":
    print("Training finished:", train_and_log_model())
