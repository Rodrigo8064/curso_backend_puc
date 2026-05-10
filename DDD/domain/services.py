#coloque aqui existe para lógica de negócio que não pertence naturalmente a nenhuma Entity ou Aggregate.

from domain.aggregates import Pedido
from decimal import Decimal

class ServicoFrete:
    LIMITE_FRETE_GRATIS = Decimal("500.00")

    def calcular(self, pedido: Pedido, regiao: str) -> Decimal:
        if pedido.total.valor >= self.LIMITE_FRETE_GRATIS:
            return Decimal("0")  # frete grátis
        
        tarifas = {"sul": Decimal("15"), "nordeste": Decimal("35")}
        return tarifas.get(regiao, Decimal("25"))