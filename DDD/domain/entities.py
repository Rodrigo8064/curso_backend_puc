# Entity: tem identidade única (o ID importa)
# Value Object: definido pelos seus valores (sem ID)
# Nenhum deles sabe sobre banco de dados ou HTTP

from dataclasses import dataclass
from uuid import UUID, uuid4
from decimal import Decimal

# ── Value Object ──────────────────────────────────────
# Dois Precos com valor 10.00 são IGUAIS — sem identidade
@dataclass(frozen=True)  # imutável por definição
class Preco:
    valor: Decimal
    moeda: str = "BRL"

    def __post_init__(self):
        if self.valor < 0:
            raise ValueError("Preço não pode ser negativo")

    def __add__(self, outro: "Preco") -> "Preco":
        if self.moeda != outro.moeda:
            raise ValueError("Moedas diferentes")
        return Preco(self.valor + outro.valor, self.moeda)


# ── Entity ────────────────────────────────────────────
# Dois Produtos com IDs diferentes são DIFERENTES,
# mesmo que tenham nome e preço iguais
@dataclass
class Produto:
    id: UUID
    nome: str
    preco: Preco

    @staticmethod
    def criar(nome: str, preco: Decimal) -> "Produto":
        return Produto(id=uuid4(), nome=nome, preco=Preco(preco))


@dataclass
class ItemPedido:
    produto: Produto
    quantidade: int

    @property
    def subtotal(self) -> Preco:
        return Preco(self.produto.preco.valor * self.quantidade)
