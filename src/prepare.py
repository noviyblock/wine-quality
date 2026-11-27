"""Prepare the red wine table using versioned cleaning parameters."""

import json

import pandas as pd
import yaml

from src.get_data import DATA, ROOT


def main():
    settings = yaml.safe_load((ROOT / "params.yaml").read_text())["prepare"]
    frame = pd.read_csv(DATA, sep=";")
    original_rows = len(frame)
    if settings["drop_duplicates"]:
        frame = frame.drop_duplicates()
    output = ROOT / "data/processed"
    output.mkdir(parents=True, exist_ok=True)
    frame.to_csv(output / "wine.csv", index=False, float_format="%.10g")
    summary = {"input_rows": original_rows, "output_rows": len(frame), **settings}
    (output / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
