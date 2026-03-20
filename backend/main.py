from fastapi import FastAPI, HTTPException, status, Response, Depends
from models import ReceitasGourmet
from typing import Optional, Any
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Receitas Gourmet Simples")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

receitas = {
  1:{
    "nome": "Risoto de Cogumelos",
    "descricao": "Risoto cremoso com cogumelos frescos e parmesão.",
    "categoria": "Prato Principal",
    "ingredientes": [
      {"nome": "Arroz arbóreo", "quantidade": 1, "unidade": "xícara"},
      {"nome": "Cogumelos frescos", "quantidade": 200, "unidade": "g"},
      {"nome": "Caldo de legumes", "quantidade": 1, "unidade": "litro"},
      {"nome": "Cebola picada", "quantidade": 1, "unidade": "unidade"},
      {"nome": "Parmesão ralado", "quantidade": 50, "unidade": "g"},
      {"nome": "Manteiga", "quantidade": 1, "unidade": "colher"},
      {"nome": "Azeite", "quantidade": 1, "unidade": "colher"}
    ],
    "modo_preparo": [
      "Refogue a cebola no azeite.",
      "Adicione os cogumelos e cozinhe por 5 minutos.",
      "Coloque o arroz e mexa bem.",
      "Adicione o caldo aos poucos mexendo sempre.",
      "Finalize com manteiga e parmesão."
    ]
  },
  2:{
    "nome": "Salmão ao Molho de Maracujá",
    "descricao": "Filé de salmão grelhado com molho agridoce de maracujá.",
    "categoria": "Prato Principal",
    "ingredientes": [
      {"nome": "Filé de salmão", "quantidade": 2, "unidade": "unidades"},
      {"nome": "Polpa de maracujá", "quantidade": 1, "unidade": "xícara"},
      {"nome": "Mel", "quantidade": 2, "unidade": "colheres"},
      {"nome": "Manteiga", "quantidade": 1, "unidade": "colher"},
      {"nome": "Sal", "quantidade": 1, "unidade": "pitada"},
      {"nome": "Pimenta-do-reino", "quantidade": 1, "unidade": "pitada"}
    ],
    "modo_preparo": [
      "Tempere o salmão com sal e pimenta.",
      "Grelhe em uma frigideira com manteiga por cerca de 4 minutos de cada lado.",
      "Em outra panela, aqueça a polpa de maracujá com o mel.",
      "Deixe reduzir até formar um molho levemente espesso.",
      "Sirva o salmão com o molho por cima."
    ]
  },

  3:{
    "nome": "Filé Mignon ao Molho de Vinho",
    "descricao": "Filé mignon suculento com molho reduzido de vinho tinto.",
    "categoria": "Prato Principal",
    "ingredientes": [
      {"nome": "Filé mignon", "quantidade": 2, "unidade": "medalhões"},
      {"nome": "Vinho tinto seco", "quantidade": 1, "unidade": "xícara"},
      {"nome": "Manteiga", "quantidade": 2, "unidade": "colheres"},
      {"nome": "Alho picado", "quantidade": 1, "unidade": "dente"},
      {"nome": "Sal", "quantidade": 1, "unidade": "pitada"},
      {"nome": "Pimenta-do-reino", "quantidade": 1, "unidade": "pitada"}
    ],
    "modo_preparo": [
      "Tempere os medalhões com sal e pimenta.",
      "Sele em uma frigideira quente com manteiga.",
      "Retire a carne e reserve.",
      "Na mesma frigideira, adicione o alho e o vinho.",
      "Deixe reduzir até engrossar e sirva sobre o filé."
    ]
  },

  4:{
    "nome": "Bruschetta de Tomate e Manjericão",
    "descricao": "Entrada italiana com pão crocante, tomate fresco e manjericão.",
    "categoria": "Entrada",
    "ingredientes": [
      {"nome": "Pão italiano", "quantidade": 4, "unidade": "fatias"},
      {"nome": "Tomate picado", "quantidade": 2, "unidade": "unidades"},
      {"nome": "Manjericão fresco", "quantidade": 5, "unidade": "folhas"},
      {"nome": "Azeite", "quantidade": 2, "unidade": "colheres"},
      {"nome": "Alho", "quantidade": 1, "unidade": "dente"},
      {"nome": "Sal", "quantidade": 1, "unidade": "pitada"}
    ],
    "modo_preparo": [
      "Toste as fatias de pão no forno ou frigideira.",
      "Esfregue o alho no pão ainda quente.",
      "Misture tomate, manjericão, azeite e sal.",
      "Coloque a mistura sobre o pão.",
      "Sirva imediatamente."
    ]
  },

  5:{
    "nome": "Penne ao Molho Pesto",
    "descricao": "Massa italiana com molho pesto fresco de manjericão.",
    "categoria": "Prato Principal",
    "ingredientes": [
      {"nome": "Macarrão penne", "quantidade": 300, "unidade": "g"},
      {"nome": "Manjericão fresco", "quantidade": 1, "unidade": "xícara"},
      {"nome": "Parmesão ralado", "quantidade": 50, "unidade": "g"},
      {"nome": "Nozes", "quantidade": 30, "unidade": "g"},
      {"nome": "Alho", "quantidade": 1, "unidade": "dente"},
      {"nome": "Azeite", "quantidade": 4, "unidade": "colheres"}
    ],
    "modo_preparo": [
      "Cozinhe o penne conforme as instruções da embalagem.",
      "No liquidificador, bata manjericão, nozes, alho, parmesão e azeite.",
      "Misture o molho pesto ao macarrão já cozido.",
      "Finalize com mais parmesão por cima."
    ]
  },

  6:{
    "nome": "Cheesecake de Frutas Vermelhas",
    "descricao": "Sobremesa cremosa com base crocante e cobertura de frutas vermelhas.",
    "categoria": "Sobremesa",
    "ingredientes": [
      {"nome": "Biscoito maisena", "quantidade": 200, "unidade": "g"},
      {"nome": "Manteiga derretida", "quantidade": 100, "unidade": "g"},
      {"nome": "Cream cheese", "quantidade": 400, "unidade": "g"},
      {"nome": "Açúcar", "quantidade": 1, "unidade": "xícara"},
      {"nome": "Ovos", "quantidade": 2, "unidade": "unidades"},
      {"nome": "Frutas vermelhas", "quantidade": 200, "unidade": "g"}
    ],
    "modo_preparo": [
      "Triture o biscoito e misture com a manteiga.",
      "Forre o fundo de uma forma e leve ao forno por 10 minutos.",
      "Bata o cream cheese com açúcar e ovos.",
      "Despeje sobre a base e asse por 40 minutos.",
      "Finalize com frutas vermelhas por cima."
    ]
  }
}

def fake_db():
  try:
      print("Conectando com o Banco de Dados")
  finally:
      print("Fechando a conexão com o Banco de Dados")

@app.get("/receitas")
async def get_receitas(db: Any = Depends(fake_db)):
    return list(receitas.values())

#Response_model = retorna tipo da variavel
@app.get("/receitas/{receitas_id}")
async def get_receitas_por_categoria(receitas_id: str):
  try:
      receita = receitas[receitas_id]
      return list(receitas.values())
  except KeyError:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                          detail="Receita não encontrado")

@app.get("/receitas/categoria/{receitas_categoria}")
async def get_receitas(receitas_categoria: str):
  try:
    resultado = [
        receita for receita in receitas.values()
        if receita["categoria"].lower() == receitas_categoria.lower()
    ]
    return resultado
  except KeyError:
    raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail="Receita não encontrada para essa categoria"
    )

@app.post("/receitas", status_code=status.HTTP_201_CREATED)
async def post_receitas(receita: ReceitasGourmet):
    next_id = len(receitas) + 1
    receita.id = next_id
    receitas[next_id] = receita.dict()
    return list(receitas.values())

@app.put("/receitas/{receitas_id}", status_code=status.HTTP_202_ACCEPTED)
async def put_receitas(receitas_id: int, receita: ReceitasGourmet):
  if receitas_id in receitas:
      receitas[receitas_id] = receita
      receita.id = receitas_id
      del receitas_id
      return list(receitas.values())
  
  else:
      raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                          detail="Receita não encontrado")
  
@app.delete("/receitas/{receitas_id}")
async def delete_receita(receitas_id: int):
    if receitas_id in receitas:
        del receitas[receitas_id]
        return Response(status_code=status.HTTP_204_NO_CONTENT)
    else:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail="Receita não encontrado")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="127.0.0.1", port=8000, log_level="info", reload=True)