# A Application orquestra o domínio para realizar casos de uso
# Ela não tem regras de negócio — apenas coordena quem faz o quê

from uuid import UUID
from domain.aggregates import Pedido
from domain.repositories import PedidoRepository, ProdutoRepository
from domain.services import ServicoFrete

class CriarPedidoUseCase:
    def __init__(self, pedido_repo: PedidoRepository):
        self.pedido_repo = pedido_repo

    def executar(self, cliente_id: UUID) -> Pedido:
        pedido = Pedido.criar(cliente_id)
        self.pedido_repo.salvar(pedido)
        return pedido

class AdicionarItemUseCase:
    def __init__(self, pedido_repo: PedidoRepository, produto_repo: ProdutoRepository):
        self.pedido_repo = pedido_repo
        self.produto_repo = produto_repo

    def executar(self, pedido_id: UUID, produto_id: UUID, quantidade: int) -> Pedido:
        pedido = self.pedido_repo.buscar(pedido_id)
        if not pedido:
            raise ValueError("Pedido não encontrado")

        produto = self.produto_repo.buscar(produto_id)
        if not produto:
            raise ValueError("Produto não encontrado")

        pedido.adicionar_item(produto, quantidade)  # regra de negócio no domínio!
        self.pedido_repo.salvar(pedido)
        return pedido

class ConfirmarPedidoUseCase:
    def __init__(self, pedido_repo: PedidoRepository):
        self.pedido_repo = pedido_repo

    def executar(self, pedido_id: UUID) -> Pedido:
        pedido = self.pedido_repo.buscar(pedido_id)
        if not pedido:
            raise ValueError("Pedido não encontrado")

        pedido.confirmar()  # regra de negócio no domínio!
        self.pedido_repo.salvar(pedido)
        return pedido

class CalcularFreteUseCase:
    def executar(self, pedido_id: UUID, regiao: str):
        pedido = self.pedido_repo.buscar(pedido_id)
        servico = ServicoFrete()
        return servico.calcular(pedido, regiao)
