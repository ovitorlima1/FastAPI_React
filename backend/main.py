import uvicorn
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List

# FastAPI tem a capacidade de validar automaticamente os dados de entrada.
# Ele pode validar automaticamente os dados de entrada e 
# pode formatar os dados de saída com base em modelos Pydantic.

"""
O que isso significa no contexto técnico?
Essa frase descreve uma das principais funcionalidades de 
frameworks modernos de Python (como o FastAPI). Aqui está uma breve explicação dos termos:

Validar dados de entrada: Garante que as informações enviadas 
pelo usuário (como um formulário ou um JSON) estejam no formato 
correto antes de serem processadas.

Formatar dados de saída: Garante que os dados enviados de 
volta para o usuário estejam limpos e estruturados corretamente.

Pydantic: É uma biblioteca de Python usada para definir como os dados devem ser, 
funcionando como um "molde" ou contrato para a aplicação.
"""

class Fruit(BaseModel):
    name: str

class Fruits(BaseModel):
    fruits: List[Fruits]


app = FastAPI()

origins = [
    "http://localhost"
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

memory_db = {"fruits": []}

@app.get(path="/fruits", response_model=Fruits)
def get_fruits():
    return Fruits(fruits=memory_db["fruits"])

@app.post(path="/fruits", response_model=Fruit)
def add_fruit(fruit=Fruit):
    memory_db["fruits"].append(fruit)
    return fruit



if __name__=='__main__':
    uvicorn.run(app, host="0.0.0.0", port=8000)


