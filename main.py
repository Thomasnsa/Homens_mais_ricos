from fastapi import FastAPI
from dados import ricos

app = FastAPI()

@app.get("/")
def home():
    return ricos