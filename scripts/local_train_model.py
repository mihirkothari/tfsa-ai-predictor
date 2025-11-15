import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
import xgboost as xgb
import joblib

df = pd.read_csv('data/all_tickers.csv')
df['dummy_feature1'] = 0.5
df['dummy_feature2'] = 1.0
df['target'] = 1

X = df[['dummy_feature1','dummy_feature2']]
y = df['target']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2)

xgb_model = xgb.XGBClassifier(use_label_encoder=False, eval_metric='logloss')
xgb_model.fit(X_train, y_train)
joblib.dump(xgb_model, 'data/xgb_model.pkl')

rf_model = RandomForestClassifier(n_estimators=50)
rf_model.fit(X_train, y_train)
joblib.dump(rf_model, 'data/rf_model.pkl')

blend_model = lambda X: (xgb_model.predict_proba(X)[:,1] + rf_model.predict_proba(X)[:,1])/2
joblib.dump(blend_model, 'data/blend_model.pkl')

print("Models trained and saved.")
