"""Train and save a deterministic regression baseline."""

import hashlib
import json
import pickle
from datetime import UTC, datetime

import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split

from src.get_data import DATA, ROOT


def main():
    if not DATA.is_file():
        raise FileNotFoundError("Run uv run python -m src.get_data first")
    frame = pd.read_csv(DATA, sep=";")
    x_train, x_test, y_train, y_test = train_test_split(
        frame.drop(columns="quality"), frame["quality"], test_size=0.2, random_state=42
    )
    model = RandomForestRegressor(n_estimators=150, random_state=42, n_jobs=1)
    model.fit(x_train, y_train)
    predictions = model.predict(x_test)
    output = ROOT / "artifacts"
    output.mkdir(exist_ok=True)
    model_bytes = pickle.dumps(model)
    metrics = {
        "mae": mean_absolute_error(y_test, predictions),
        "rmse": mean_squared_error(y_test, predictions) ** 0.5,
        "r2": r2_score(y_test, predictions),
        "train_rows": len(x_train),
        "test_rows": len(x_test),
        "random_state": 42,
        "created_at": datetime.now(UTC).isoformat(),
        "data_sha256": hashlib.sha256(DATA.read_bytes()).hexdigest(),
        "model_sha256": hashlib.sha256(model_bytes).hexdigest(),
    }
    (output / "model.pkl").write_bytes(model_bytes)
    (output / "metrics.json").write_text(json.dumps(metrics, indent=2) + "\n")
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
