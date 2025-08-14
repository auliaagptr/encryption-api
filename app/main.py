from fastapi import FastAPI, Form
from app.encryption import EncryptionService

app = FastAPI()
crypto = EncryptionService()

@app.get("/get_key")
def get_key():
    return {"key": crypto.get_key()}

@app.post("/encrypt")
def encrypt(message: str = Form(...)):
    return {"token": crypto.encrypt(message)}

@app.post("/decrypt")
def decrypt(token: str = Form(...)):
    return {"message": crypto.decrypt(token)}
