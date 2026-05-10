# A Infrastructure IMPLEMENTA as interfaces do domínio
# Aqui sim podemos usar banco de dados, ORMs, etc.
# Se amanhã trocarmos de banco, só esse arquivo muda

from uuid import UUID
from domain.aggregates import Pedido
from domain.entities import Produto
from domain.repositories import PedidoRepository, ProdutoRepository

# Simulando banco em memória
class PedidoRepositoryMemoria(PedidoRepository):
    def __init__(self):
        self._db: dict[UUID, Pedido] = {}

    def salvar(self, pedido: Pedido) -> None:
        self._db[pedido.id] = pedido

    def buscar(self, pedido_id: UUID) -> Pedido | None:
        return self._db.get(pedido_id)

class ProdutoRepositoryMemoria(ProdutoRepository):
    def __init__(self):
        self._db: dict[UUID, Produto] = {}

    def adicionar(self, produto: Produto) -> None:
        self._db[produto.id] = produto

    def buscar(self, produto_id: UUID) -> Produto | None:
        return self._db.get(produto_id)
