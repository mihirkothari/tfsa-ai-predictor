import pandas as pd
import joblib
from tfsa_filter import tfsa_eligible
import datetime
import json

df = pd.read_csv('data/all_tickers.csv')
df = tfsa_eligible(df)

xgb_model = joblib.load('data/xgb_model.pkl')
rf_model = joblib.load('data/rf_model.pkl')
blend_model = joblib.load('data/blend_model.pkl')

df['dummy_feature1'] = 0.5
df['dummy_feature2'] = 1.0

df['xgb_pred'] = xgb_model.predict_proba(df[['dummy_feature1','dummy_feature2']])[:,1]
df['rf_pred'] = rf_model.predict_proba(df[['dummy_feature1','dummy_feature2']])[:,1]
df['blend_pred'] = blend_model(df[['dummy_feature1','dummy_feature2']])

today = datetime.date.today().strftime("%Y-%m-%d")
html_file = f'reports/report-{today}.html'
json_file = f'reports/latest_report.json'

df.to_html(html_file, index=False)
df.to_json(json_file, orient='records')
print(f"Reports generated: {html_file}, {json_file}")
