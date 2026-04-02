from fastapi import FastAPI, HTTPException, status, Response, Depends
from pydantic import BaseModel
from typing import List, Optional, Any
from fastapi.middleware.cors import CORSMiddleware

class Ingrediente(BaseModel):
    nome: str
    quantidade: float
    unidade: str

class ReceitasGourmet(BaseModel):
    id: Optional[int] = None
    nome: str
    descricao: str
    categoria: str
    ingredientes: List[Ingrediente]
    modo_preparo: List[str]

app = FastAPI(title="Receitas Gourmet Simples")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

receitas = {
    1: {
        "id": 1,
        "nome": "Risoto de Cogumelos",
        "descricao": "Risoto cremoso com cogumelos frescos e parmesão.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Arroz arbóreo", "quantidade": 1, "unidade": "xícara"},
            {"nome": "Cogumelos frescos", "quantidade": 200, "unidade": "g"}
        ],
        "modo_preparo": ["Refogue a cebola", "Adicione o arroz", "Finalize com parmesão"]
    },
    2: {
        "id": 2,
        "nome": "Salmão ao Maracujá",
        "descricao": "Filé de salmão grelhado com molho de maracujá.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Filé de salmão", "quantidade": 2, "unidade": "unidades"},
            {"nome": "Polpa de maracujá", "quantidade": 1, "unidade": "xícara"}
        ],
        "modo_preparo": ["Tempere o salmão", "Grelhe o peixe", "Reduza o molho"]
    },
    3: {
      "nome": "Espaguete à Carbonara",
      "descricao": "Clássico italiano preparado com ovos, queijo pecorino e guanciale.",
      "categoria": "Prato Principal",
      "ingredientes": [
        {"nome": "Espaguete", "quantidade": 200, "unidade": "g"},
        {"nome": "Gema de ovo", "quantidade": 3, "unidade": "unidades"},
        {"nome": "Pancetta ou Bacon", "quantidade": 100, "unidade": "g"},
        {"nome": "Queijo Parmesão", "quantidade": 50, "unidade": "g"},
        {"nome": "Pimenta-do-reino", "quantidade": 1, "unidade": "pitada"}
      ],
      "modo_preparo": [
        "Cozinhe a massa em água salgada.",
        "Frite o bacon até ficar crocante.",
        "Misture as gemas com o queijo e pimenta.",
        "Adicione a massa à frigideira do bacon (fogo desligado).",
        "Despeje a mistura de ovos e mexa rápido para criar um creme."
      ]
    },
    4: {
      "nome": "Petit Gâteau de Chocolate",
      "descricao": "Bolinho de chocolate com recheio cremoso servido quente.",
      "categoria": "Sobremesa",
      "ingredientes": [
        {"nome": "Chocolate meio amargo", "quantidade": 100, "unidade": "g"},
        {"nome": "Manteiga", "quantidade": 50, "unidade": "g"},
        {"nome": "Açúcar", "quantidade": 2, "unidade": "colheres"},
        {"nome": "Ovo", "quantidade": 1, "unidade": "unidade"},
        {"nome": "Farinha de trigo", "quantidade": 2, "unidade": "colheres"}
      ],
      "modo_preparo": [
        "Derreta o chocolate com a manteiga.",
        "Bata o ovo com o açúcar até clarear.",
        "Misture o chocolate e adicione a farinha suavemente.",
        "Unte forminhas e asse em forno alto (200°C) por 7 minutos.",
        "O centro deve estar mole e as bordas firmes."
      ]
    },
    5: {
      "nome": "Ceviche Clássico",
      "descricao": "Peixe branco marinado no limão com cebola roxa e coentro.",
      "categoria": "Entrada",
      "ingredientes": [
        {"nome": "Filé de Tilápia", "quantidade": 300, "unidade": "g"},
        {"nome": "Limão", "quantidade": 3, "unidade": "unidades"},
        {"nome": "Cebola Roxa", "quantidade": 0.5, "unidade": "unidade"},
        {"nome": "Coentro picado", "quantidade": 1, "unidade": "colher"},
        {"nome": "Pimenta dedo-de-moça", "quantidade": 1, "unidade": "unidade"}
      ],
      "modo_preparo": [
        "Corte o peixe em cubos pequenos.",
        "Corte a cebola em tiras bem finas.",
        "Misture o peixe, a cebola e a pimenta.",
        "Adicione o suco de limão e o coentro.",
        "Deixe marinar por 5 minutos na geladeira e sirva."
      ]
  }
}

@app.get("/receitas")
async def get_receitas():
    return list(receitas.values())

@app.get("/receitas/{receitas_id}")
async def get_receita_id(receitas_id: int):
    if receitas_id in receitas:
        return receitas[receitas_id]
    raise HTTPException(status_code=404, detail="Receita não encontrada")

@app.post("/receitas", status_code=status.HTTP_201_CREATED)
async def post_receitas(receita: ReceitasGourmet):
    next_id = max(receitas.keys()) + 1 if receitas else 1
    receita.id = next_id
    receitas[next_id] = receita.dict()
    return receitas[next_id]

@app.put("/receitas/{receitas_id}")
async def put_receitas(receitas_id: int, receita: ReceitasGourmet):
    if receitas_id in receitas:
        receita.id = receitas_id
        receitas[receitas_id] = receita.dict()
        return receitas[receitas_id]
    raise HTTPException(status_code=404, detail="Receita não encontrada")

@app.delete("/receitas/{receitas_id}")
async def delete_receita(receitas_id: int):
    if receitas_id in receitas:
        del receitas[receitas_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=404, detail="Receita não encontrada")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)