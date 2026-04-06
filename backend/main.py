from fastapi import FastAPI, HTTPException, status, Response
from pydantic import BaseModel
from typing import List, Optional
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

# IDs adicionados dentro do objeto para o Front-end conseguir identificar cada item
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
        "id": 3,
        "nome": "Filé Mignon ao Molho de Vinho",
        "descricao": "Medalhões suculentos com redução de vinho tinto e ervas.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Filé Mignon", "quantidade": 400, "unidade": "g"},
            {"nome": "Vinho Tinto Seco", "quantidade": 200, "unidade": "ml"},
            {"nome": "Manteiga", "quantidade": 2, "unidade": "colheres"}
        ],
        "modo_preparo": ["Sele a carne", "Adicione o vinho na frigideira", "Deixe reduzir", "Finalize com manteiga"]
    },
    4: {
        "id": 4,
        "nome": "Bruschetta Italiana",
        "descricao": "Pão tostado com tomates frescos, alho e manjericão.",
        "categoria": "Entrada",
        "ingredientes": [
            {"nome": "Pão Italiano", "quantidade": 4, "unidade": "fatias"},
            {"nome": "Tomate", "quantidade": 2, "unidade": "unidades"},
            {"nome": "Azeite", "quantidade": 3, "unidade": "colheres"}
        ],
        "modo_preparo": ["Toste o pão", "Esfregue alho no pão", "Pique os tomates", "Tempere e coloque sobre o pão"]
    },
    5: {
        "id": 5,
        "nome": "Penne ao Pesto",
        "descricao": "Massa grano duro com molho artesanal de manjericão e nozes.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Macarrão Penne", "quantidade": 250, "unidade": "g"},
            {"nome": "Manjericão", "quantidade": 1, "unidade": "maço"},
            {"nome": "Azeite", "quantidade": 100, "unidade": "ml"}
        ],
        "modo_preparo": ["Cozinhe a massa", "Bata o manjericão com azeite e nozes", "Misture tudo", "Sirva com queijo"]
    },
    6: {
        "id": 6,
        "nome": "Cheesecake de Frutas Vermelhas",
        "descricao": "Sobremesa cremosa com calda de morango e amora.",
        "categoria": "Sobremesa",
        "ingredientes": [
            {"nome": "Cream Cheese", "quantidade": 300, "unidade": "g"},
            {"nome": "Biscoito Maizena", "quantidade": 150, "unidade": "g"},
            {"nome": "Geleia de Morango", "quantidade": 100, "unidade": "g"}
        ],
        "modo_preparo": ["Truture o biscoito", "Misture com manteiga", "Adicione o creme", "Leve para gelar"]
    },
    7: {
        "id": 7,
        "nome": "Ceviche de Tilápia",
        "descricao": "Peixe branco marinado no limão com cebola roxa.",
        "categoria": "Entrada",
        "ingredientes": [
            {"nome": "Tilápia", "quantidade": 300, "unidade": "g"},
            {"nome": "Limão", "quantidade": 4, "unidade": "unidades"},
            {"nome": "Cebola Roxa", "quantidade": 1, "unidade": "unidade"}
        ],
        "modo_preparo": ["Corte o peixe em cubos", "Fatie a cebola", "Misture com limão e sal", "Deixe marinar"]
    },
    8: {
        "id": 8,
        "nome": "Espaguete à Carbonara",
        "descricao": "Receita original com ovos, queijo pecorino e guanciale.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Espaguete", "quantidade": 200, "unidade": "g"},
            {"nome": "Gema de Ovo", "quantidade": 3, "unidade": "unidades"},
            {"nome": "Bacon", "quantidade": 100, "unidade": "g"}
        ],
        "modo_preparo": ["Frite o bacon", "Cozinhe a massa", "Misture gemas e queijo", "Misture tudo fora do fogo"]
    },
    9: {
        "id": 9,
        "nome": "Petit Gâteau",
        "descricao": "Bolinho de chocolate com interior líquido.",
        "categoria": "Sobremesa",
        "ingredientes": [
            {"nome": "Chocolate Amargo", "quantidade": 100, "unidade": "g"},
            {"nome": "Manteiga", "quantidade": 50, "unidade": "g"},
            {"nome": "Ovos", "quantidade": 2, "unidade": "unidades"}
        ],
        "modo_preparo": ["Derreta o chocolate", "Bata ovos e açúcar", "Asse por apenas 8 minutos"]
    },
    10: {
        "id": 10,
        "nome": "Risoto de Alho Poró",
        "descricao": "Risoto vegetariano leve e muito aromático.",
        "categoria": "Prato Principal",
        "ingredientes": [
            {"nome": "Arroz Arbóreo", "quantidade": 1, "unidade": "xícara"},
            {"nome": "Alho Poró", "quantidade": 1, "unidade": "unidade"},
            {"nome": "Caldo de Legumes", "quantidade": 1, "unidade": "litro"}
        ],
        "modo_preparo": ["Refogue o alho poró", "Adicione o arroz", "Vá colocando o caldo aos poucos", "Mexa sempre"]
    },
    11: {
        "id": 11,
        "nome": "Dadinho de Tapioca",
        "descricao": "Dadinhos fritos servidos com geleia de pimenta.",
        "categoria": "Entrada",
        "ingredientes": [
            {"nome": "Tapioca Granulada", "quantidade": 250, "unidade": "g"},
            {"nome": "Queijo Coalho", "quantidade": 250, "unidade": "g"},
            {"nome": "Leite Quente", "quantidade": 500, "unidade": "ml"}
        ],
        "modo_preparo": ["Misture tudo", "Deixe esfriar", "Corte em cubos", "Frite ou asse"]
    },
    12: {
        "id": 12,
        "nome": "Guacamole Clássica",
        "descricao": "Dip de abacate mexicano com coentro e limão.",
        "categoria": "Entrada",
        "ingredientes": [
            {"nome": "Abacate", "quantidade": 1, "unidade": "unidade"},
            {"nome": "Tomate", "quantidade": 1, "unidade": "unidade"},
            {"nome": "Coentro", "quantidade": 1, "unidade": "maço"}
        ],
        "modo_preparo": ["Amasse o abacate", "Pique o tomate e cebola", "Misture limão e temperos"]
    }
}

@app.get("/receitas")
async def get_receitas():
    return list(receitas.values())

@app.post("/receitas", status_code=status.HTTP_201_CREATED)
async def post_receitas(receita: ReceitasGourmet):
    next_id = max(receitas.keys()) + 1 if receitas else 1
    receita.id = next_id
    receitas[next_id] = receita.dict()
    return receitas[next_id]

@app.delete("/receitas/{receitas_id}")
async def delete_receita(receitas_id: int):
    if receitas_id in receitas:
        del receitas[receitas_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    raise HTTPException(status_code=404, detail="Receita não encontrada")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)