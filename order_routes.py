from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from dependencies import pegar_sessao
from schemas import PedidoSchema
from models import Pedido

order_router = APIRouter(prefix="/pedidos", tags=["pedidos"])

@order_router.get("/") #Endpoint padrão
async def pedidos():
    """
    Essa é a rota padrão de pedidos do sistema.
    Todas as rotas dos pedidos precisam de autenticação
    """
    return {
            "message": "Bem-vindo à API de pedidos!, você acessou a rota padrão"
            }
    
@order_router.post("/pedido")
async def criar_pedido(pedido_schema: PedidoSchema, session: Session = Depends(pegar_sessao)):
    """
    Essa é a rota de criação de pedidos do sistema.
    """
    
    novo_pedido = Pedido(usuario_id=pedido_schema.usuario_id)
    session.add(novo_pedido)
    session.commit()
    
    return {
        "message": f"Pedido criado com sucesso! ID do pedido: {novo_pedido.id}"
    }
    