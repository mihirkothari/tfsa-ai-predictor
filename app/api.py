from fastapi import FastAPI
import json

app = FastAPI()

@app.get("/latest")
def latest_report():
    with open("reports/latest_report.json") as f:
        data = json.load(f)
    return data
