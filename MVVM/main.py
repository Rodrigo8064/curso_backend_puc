# No MVVM, as rotas são apenas um "adaptador" HTTP fino.
# Elas não contêm lógica — apenas delegam ao ViewModel.

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from viewmodel import TarefaViewModel
from view import TarefaResposta, ListaResposta

app = FastAPI(title="To-Do MVVM")
vm = TarefaViewModel()

class EntradaTarefa(BaseModel):
    titulo: str

@app.post("/tarefas", response_model=TarefaResposta, status_code=201)
def criar(entrada: EntradaTarefa):
    return vm.criar(entrada.titulo)

@app.get("/tarefas", response_model=ListaResposta)
def listar(apenas_pendentes: bool = False):
    return vm.listar(apenas_pendentes)

@app.get("/tarefas/{tarefa_id}", response_model=TarefaResposta)
def buscar(tarefa_id: int):
    tarefa = vm.buscar(tarefa_id)
    if not tarefa:
        raise HTTPException(404, "Tarefa não encontrada")
    return tarefa

@app.patch("/tarefas/{tarefa_id}/concluir", response_model=TarefaResposta)
def concluir(tarefa_id: int):
    tarefa = vm.concluir(tarefa_id)
    if not tarefa:
        raise HTTPException(404, "Tarefa não encontrada")
    return tarefa

@app.delete("/tarefas/{tarefa_id}")
def deletar(tarefa_id: int):
    if not vm.deletar(tarefa_id):
        raise HTTPException(404, "Tarefa não encontrada")
    return {"mensagem": "Deletada"}
