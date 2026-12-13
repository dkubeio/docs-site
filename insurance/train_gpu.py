import os
import subprocess
import time
import pandas as pd
import mlflow
import mlflow.xgboost
from mlflow.models import infer_signature
from mlflow.entities import Metric
from mlflow.tracking import MlflowClient

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error
from xgboost import XGBRegressor


# -------------------------------------------------
# Training
# -------------------------------------------------
def train_and_log_model():

    # -----------------------------
    # Config
    # -----------------------------
    INPUT_DATA_PATH = os.getenv("DATASET_PATH", ".")
    INPUT_FILE = os.path.join(INPUT_DATA_PATH, "dataset.csv")

    MLFLOW_EXPERIMENT_NAME = (
        os.getenv("EXPERIMENT_NAME")
        or os.getenv("PROJECT_NAME", "Default")
    )

    USER = os.getenv("USER", "unknown")

    MAX_ITER = int(os.getenv("EPOCHS", 5000))
    LEARNING_RATE = float(os.getenv("LEARNING_RATE", 0.1))
    MAX_DEPTH = int(os.getenv("MAX_DEPTH", 10))

    REGISTERED_MODEL_NAME = os.getenv("REGISTERED_MODEL_NAME")

    DEVICE = os.getenv("DEVICE", "cuda")
    if DEVICE.startswith("cuda"):
        try:
            gpus = subprocess.run(
                ["nvidia-smi", "-L"], capture_output=True, text=True, check=True
            ).stdout.strip()
        except (FileNotFoundError, subprocess.CalledProcessError):
            raise SystemExit(
                "No NVIDIA GPU found (nvidia-smi failed). Run this on a GPU "
                "node, or set DEVICE=cpu."
            )
        print("GPUs:\n" + gpus)

    # -----------------------------
    # Load Dataset
    # -----------------------------
    df = pd.read_csv(INPUT_FILE)

    # Cast features to float64 so the MLflow signature uses doubles instead of
    # integers; integer columns can't hold missing values at inference time.
    X = df.drop(columns=["charges"]).astype("float64")
    y = df["charges"]

    # -----------------------------
    # Train-Test Split
    # -----------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.2,
        random_state=1211
    )

    tags = {
        "experiment_name": MLFLOW_EXPERIMENT_NAME
    }

    # -----------------------------
    # Model
    # -----------------------------
    model = XGBRegressor(
        n_estimators=MAX_ITER,
        learning_rate=LEARNING_RATE,
        max_depth=MAX_DEPTH,
        random_state=42,
        objective="reg:squarederror",
        eval_metric="rmse",
        tree_method="hist",
        device=DEVICE
    )

    # -----------------------------
    # MLflow Tracking
    # -----------------------------
    mlflow.set_experiment(MLFLOW_EXPERIMENT_NAME)

    with mlflow.start_run():

        mlflow.set_tags(tags)

        # Train Model
        t_start = time.time()
        model.fit(
            X_train.to_numpy(),
            y_train.to_numpy(),
            eval_set=[(X_test.to_numpy(), y_test.to_numpy())],
            verbose=False
        )
        train_seconds = time.time() - t_start
        print(f"Trained on {DEVICE} in {train_seconds:.2f}s")
        model.set_params(device="cpu")
        X_test_np = X_test.to_numpy()
        now_ms = int(time.time() * 1000)
        step_metrics = []
        for step, rmse in enumerate(val_rmse):
            step_preds = model.predict(X_test_np, iteration_range=(0, step + 1))
            step_metrics += [
                Metric("val_rmse", float(rmse), now_ms, step),
                Metric("val_r2", float(r2_score(y_test, step_preds)), now_ms, step),
                Metric("val_mae", float(mean_absolute_error(y_test, step_preds)), now_ms, step),
            ]
        client = MlflowClient()
        run_id = mlflow.active_run().info.run_id
        for i in range(0, len(step_metrics), 1000):
            client.log_batch(run_id, metrics=step_metrics[i:i + 1000])

        # -----------------------------
        # Prediction
        # -----------------------------
        preds = model.predict(X_test.to_numpy())

        # -----------------------------
        # Evaluation
        # -----------------------------
        r2 = r2_score(y_test, preds)
        mae = mean_absolute_error(y_test, preds)

        print("Evaluation results")
        print(f"R2  : {r2:.3f}")
        print(f"MAE : {mae:.2f}")

        # -----------------------------
        # Log Parameters
        # -----------------------------
        mlflow.log_param("n_estimators", MAX_ITER)
        mlflow.log_param("learning_rate", LEARNING_RATE)
        mlflow.log_param("max_depth", MAX_DEPTH)
        mlflow.log_param("device", DEVICE)
        mlflow.log_param("train_seconds", round(train_seconds, 2))

        # -----------------------------
        # Log XGBoost Model
        # -----------------------------
        signature = infer_signature(X_train, preds)
        mlflow.xgboost.log_model(
            model.get_booster(),
            artifact_path="model",
            model_format="json",
            signature=signature,
            registered_model_name=REGISTERED_MODEL_NAME
        )

    print("Model logged successfully")
    print("Registered model:", REGISTERED_MODEL_NAME)

    return {
        "r2": r2,
        "mae": mae
    }


# -------------------------------------------------
# Execute Training
# -------------------------------------------------
result = train_and_log_model()
print("Training finished:", result)