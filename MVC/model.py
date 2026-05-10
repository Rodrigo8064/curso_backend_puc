# Model: define os dados e as regras de negócio
# No MVC, o Model não sabe nada sobre HTTP ou JSON

from pydantic import BaseModel
from typing import Optional

# Simula um "banco de dados" em memória
_db: dict[int, dict] = {}
_next_id = 1

class Tarefa(BaseModel):
    titulo: str
    concluida: bool = False

def criar_tarefa(titulo: str) -> dict:
    global _next_id
    tarefa = {"id": _next_id, "titulo": titulo, "concluida": False}
    _db[_next_id] = tarefa
    _next_id += 1
    return tarefa

def listar_tarefas() -> list[dict]:
    return list(_db.values())

def buscar_tarefa(tarefa_id: int) -> Optional[dict]:
    return _db.get(tarefa_id)

def concluir_tarefa(tarefa_id: int) -> Optional[dict]:
    if tarefa_id in _db:
        _db[tarefa_id]["concluida"] = True
        return _db[tarefa_id]
    return None

def deletar_tarefa(tarefa_id: int) -> bool:
    if tarefa_id in _db:
        del _db[tarefa_id]
        return True
    return False
