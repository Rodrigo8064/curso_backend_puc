# A camada Interface é a mais fina de todas
# Só converte HTTP → Use Case → resposta

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from uuid import UUID, uuid4
from decimal import Decimal

from infrastructure.repositories import PedidoRepositoryMemoria, ProdutoRepositoryMemoria
from application.use_cases import CriarPedidoUseCase, AdicionarItemUseCase, ConfirmarPedidoUseCase
from domain.entities import Produto, Preco

app = FastAPI(title="Pedidos DDD")

# Injeção de dependência manual (em projetos reais usaria uma lib)
pedido_repo  = PedidoRepositoryMemoria()
produto_repo = ProdutoRepositoryMemoria()

# Seed: produto de exemplo
_produto_exemplo = Produto.criar("Teclado Mecânico", Decimal("350.00"))
produto_repo.adicionar(_produto_exemplo)
PRODUTO_ID = _produto_exemplo.id

class ItemInput(BaseModel):
    produto_id: UUID
    quantidade: int

@app.post("/pedidos")
def criar_pedido():
    uc = CriarPedidoUseCase(pedido_repo)
    pedido = uc.executar(cliente_id=uuid4())
    return {"pedido_id": pedido.id, "status": pedido.status.value}

@app.post("/pedidos/{pedido_id}/itens")
def adicionar_item(pedido_id: UUID, body: ItemInput):
    uc = AdicionarItemUseCase(pedido_repo, produto_repo)
    try:
        pedido = uc.executar(pedido_id, body.produto_id, body.quantidade)
        return {"total": str(pedido.total.valor), "itens": len(pedido.itens)}
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.post("/pedidos/{pedido_id}/confirmar")
def confirmar(pedido_id: UUID):
    uc = ConfirmarPedidoUseCase(pedido_repo)
    try:
        pedido = uc.executar(pedido_id)
        return {"status": pedido.status.value, "total": str(pedido.total.valor)}
    except ValueError as e:
        raise HTTPException(400, str(e))

@app.get("/produtos/exemplo")
def produto_exemplo():
    return {"produto_id": str(PRODUTO_ID), "nome": _produto_exemplo.nome}
