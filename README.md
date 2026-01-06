# FastAPI React Project

Este é um projeto full-stack com backend em FastAPI (Python) e frontend em React (JavaScript).

## Estrutura do Projeto

- `backend/`: Contém o código do servidor FastAPI.
  - `main.py`: Arquivo principal da aplicação FastAPI.
  - `requirements.txt`: Dependências Python.

## Instalação

### Backend

1. Navegue para a pasta `backend`:
   ```
   cd backend
   ```

2. Ative o ambiente virtual (se existir):
   ```
   venv\Scripts\activate  # No Windows
   ```

3. Instale as dependências:
   ```
   pip install -r requirements.txt
   ```

### Frontend

(O frontend ainda não foi implementado. Adicione uma pasta `frontend` com o código React.)

## Uso

### Executando o Backend

1. Na pasta `backend`, execute:
   ```
   uvicorn main:app --reload
   ```

2. Acesse a documentação da API em `http://localhost:8000/docs`.

## Tecnologias

- **Backend**: FastAPI, Uvicorn, Pydantic
- **Frontend**: React (planejado)