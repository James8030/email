from fastapi import FastAPI
import subprocess

app = FastAPI()

@app.get("/")
def home():
    return {"status": "Holehe API Running"}

@app.get("/check")
def check(email: str):
    result = subprocess.getoutput(f"holehe {email}")
    return {"result": result}
