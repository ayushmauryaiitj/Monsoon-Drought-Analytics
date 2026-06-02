import joblib
import pandas as pd

model = joblib.load(
    "models/drought_rf.pkl"
)

sample = pd.DataFrame([[
10,15,20,30,
40,80,100,90,
60,20,10,5
]], columns=[
"JAN","FEB","MAR","APR",
"MAY","JUN","JUL","AUG",
"SEP","OCT","NOV","DEC"
])

prediction = model.predict(sample)

if prediction[0] == 1:
    print("Drought Risk")
else:
    print("No Drought Risk")