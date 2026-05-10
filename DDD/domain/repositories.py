# O Domain define O QUE precisa — não COMO é implementado
# Isso é o Dependency Inversion: a Infrastructure depende do Domain, não o contrário

from abc import ABC, abstractmethod
from uuid import UUID
from domain.aggregates import Pedido
from domain.entities import Produto

class PedidoRepository(ABC):
    @abstractmethod
    def salvar(self, pedido: Pedido) -> None: ...

    @abstractmethod
    def buscar(self, pedido_id: UUID) -> Pedido | None: ...

class ProdutoRepository(ABC):
    @abstractmethod
    def buscar(self, produto_id: UUID) -> Produto | None: ...
