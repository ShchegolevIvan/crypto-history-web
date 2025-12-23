from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from ciphers import (
    gronsfeld_encrypt, gronsfeld_decrypt,
    keyword_table_encrypt, keyword_table_decrypt
)

app = FastAPI(title="Lab5 Historical Ciphers")

# Чтобы фронт (открытый как файл или отдельный сервер) мог дергать API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class CipherRequest(BaseModel):
    algorithm: str = Field(..., description="gronsfeld | keyword_table")
    mode: str = Field(..., description="encrypt | decrypt")
    key: str
    text: str


class CipherResponse(BaseModel):
    result: str


@app.post("/api/transform", response_model=CipherResponse)
def transform(req: CipherRequest):
    alg = req.algorithm
    mode = req.mode
    key = req.key
    text = req.text

    if alg == "gronsfeld":
        if mode == "encrypt":
            return {"result": gronsfeld_encrypt(text, key)}
        if mode == "decrypt":
            return {"result": gronsfeld_decrypt(text, key)}
        raise ValueError("mode должен быть encrypt или decrypt")

    if alg == "keyword_table":
        if mode == "encrypt":
            return {"result": keyword_table_encrypt(text, key)}
        if mode == "decrypt":
            return {"result": keyword_table_decrypt(text, key, trim_padding=True)}
        raise ValueError("mode должен быть encrypt или decrypt")

    raise ValueError("algorithm должен быть gronsfeld или keyword_table")
