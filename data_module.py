import os
import json

data_dir = os.path.join(
    r"C:\Train_data",
    "model.joblib"
)

data_dir_json = os.path.join(
    r"C:\Train_data",
    "data.json"
)

with open(data_dir_json, "r") as f:
    data = json.load(f)

