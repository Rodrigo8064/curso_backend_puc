# Controller: recebe as requisições HTTP, chama o Model
# e devolve a resposta usando o formato da View

from fastapi import APIRouter, HTTPException
from model import Tarefa, criar_tarefa, listar_tarefas, buscar_tarefa, concluir_tarefa, deletar_tarefa
from view import TarefaResposta, MensagemResposta

router = APIRouter()

@router.post("/tarefas", response_model=TarefaResposta, status_code=201)
def criar(tarefa: Tarefa):
    # Controller recebe o dado, chama o Model, retorna a View
    nova = criar_tarefa(tarefa.titulo)
    return nova

@router.get("/tarefas", response_model=list[TarefaResposta])
def listar():
    return listar_tarefas()

@router.get("/tarefas/{tarefa_id}", response_model=TarefaResposta)
def buscar(tarefa_id: int):
    tarefa = buscar_tarefa(tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@router.patch("/tarefas/{tarefa_id}/concluir", response_model=TarefaResposta)
def concluir(tarefa_id: int):
    tarefa = concluir_tarefa(tarefa_id)
    if not tarefa:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return tarefa

@router.delete("/tarefas/{tarefa_id}", response_model=MensagemResposta)
def deletar(tarefa_id: int):
    ok = deletar_tarefa(tarefa_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Tarefa não encontrada")
    return {"mensagem": "Tarefa deletada com sucesso"}
