# ViewModel: faz a ponte entre Model e View
# Responsabilidades:
#   1. Chamar o Model para buscar/salvar dados
#   2. Transformar e enriquecer os dados para a View
#   3. Expor o "estado" da aplicação (contagens, filtros, etc.)
#
# O que ele NÃO faz: não sabe nada sobre HTTP, rotas ou JSON

import model
from view import TarefaResposta, ListaResposta

def _enriquecer(tarefa: dict) -> TarefaResposta:
    """Transforma um dict cru do Model no formato que a View espera."""
    status = "concluida" if tarefa["concluida"] else "pendente"
    return TarefaResposta(
        id=tarefa["id"],
        titulo=tarefa["titulo"],
        concluida=tarefa["concluida"],
        resumo=f"[{status}] {tarefa['titulo']}"  # lógica de apresentação
    )

class TarefaViewModel:
    """Estado e operações relacionadas a tarefas."""

    def criar(self, titulo: str) -> TarefaResposta:
        nova = model.criar_tarefa(titulo)
        return _enriquecer(nova)

    def listar(self, apenas_pendentes: bool = False) -> ListaResposta:
        todas = model.listar_tarefas()

        # Lógica de filtragem e contagem — responsabilidade do ViewModel
        pendentes = [t for t in todas if not t["concluida"]]
        exibir = pendentes if apenas_pendentes else todas

        return ListaResposta(
            total=len(todas),
            pendentes=len(pendentes),
            tarefas=[_enriquecer(t) for t in exibir]
        )

    def buscar(self, tarefa_id: int) -> TarefaResposta | None:
        tarefa = model.buscar_tarefa(tarefa_id)
        return _enriquecer(tarefa) if tarefa else None

    def concluir(self, tarefa_id: int) -> TarefaResposta | None:
        tarefa = model.concluir_tarefa(tarefa_id)
        return _enriquecer(tarefa) if tarefa else None

    def deletar(self, tarefa_id: int) -> bool:
        return model.deletar_tarefa(tarefa_id)
