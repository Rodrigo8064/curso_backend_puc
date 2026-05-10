# View: define como os dados são apresentados ao cliente
# Em APIs REST, a "view" é o schema da resposta JSON
# (Em apps web tradicionais, seria um template HTML)

from pydantic import BaseModel

class TarefaResposta(BaseModel):
    id: int
    titulo: str
    concluida: bool

class MensagemResposta(BaseModel):
    mensagem: str
