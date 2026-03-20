from pydantic import BaseModel
from typing import List

class Ingrediente(BaseModel):
    nome: str
    quantidade: int
    unidade: str

class ReceitasGourmet(BaseModel):
    id: int | None = None
    nome: str
    descricao: str
    categoria: str
    ingredientes: List[Ingrediente]
    modo_preparo: List[str]