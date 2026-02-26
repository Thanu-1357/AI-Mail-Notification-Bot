import pickle
from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Load trained model
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

class Mail(BaseModel):
    message: str

@app.post("/classify")
def classify_mail(mail: Mail):
    data = vectorizer.transform([mail.message])
    prediction = model.predict(data)
    return {"Priority": prediction[0]}