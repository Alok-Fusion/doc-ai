import json
import pandas as pd

def export_json(data, path):
    with open(path, "w") as f:
        json.dump(data, f, indent=2)

def export_excel(matches, path):
    pd.DataFrame(matches).to_excel(path, index=False)
