# Aggregate: agrupa entidades relacionadas em uma fronteira de consistência
# Regra: só se acessa o Aggregate pela raiz (Pedido), nunca pelos itens diretamente
# Toda lógica de negócio vive aqui

from dataclasses import dataclass, field
from uuid import UUID, uuid4
from enum import Enum
from domain.entities import ItemPedido, Produto, Preco
from decimal import Decimal

class StatusPedido(Enum):
    RASCUNHO   = "rascunho"
    CONFIRMADO = "confirmado"
    CANCELADO  = "cancelado"

@dataclass
class Pedido:
    id: UUID
    cliente_id: UUID
    itens: list[ItemPedido] = field(default_factory=list)
    status: StatusPedido = StatusPedido.RASCUNHO

    @staticmethod
    def criar(cliente_id: UUID) -> "Pedido":
        return Pedido(id=uuid4(), cliente_id=cliente_id)

    # ── Regras de negócio do domínio ──────────────────

    def adicionar_item(self, produto: Produto, quantidade: int) -> None:
        if self.status != StatusPedido.RASCUNHO:
            raise ValueError("Só é possível adicionar itens em pedidos em rascunho")
        if quantidade <= 0:
            raise ValueError("Quantidade deve ser maior que zero")
        self.itens.append(ItemPedido(produto=produto, quantidade=quantidade))

    def confirmar(self) -> None:
        if not self.itens:
            raise ValueError("Pedido não pode ser confirmado sem itens")
        if self.status != StatusPedido.RASCUNHO:
            raise ValueError("Apenas rascunhos podem ser confirmados")
        self.status = StatusPedido.CONFIRMADO

    def cancelar(self) -> None:
        if self.status == StatusPedido.CANCELADO:
            raise ValueError("Pedido já está cancelado")
        self.status = StatusPedido.CANCELADO

    @property
    def total(self) -> Preco:
        if not self.itens:
            return Preco(Decimal("0"))
        resultado = self.itens[0].subtotal
        for item in self.itens[1:]:
            resultado = resultado + item.subtotal
        return resultado
