from pydantic import BaseModel

class TarefaResposta(BaseModel):
    id: int
    titulo: str
    concluida: bool
    resumo: str          # campo NOVO — gerado pelo ViewModel, não existe no Model

class ListaResposta(BaseModel):
    total: int           # campo NOVO
    pendentes: int       # campo NOVO
    tarefas: list[TarefaResposta]
