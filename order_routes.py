from fastapi import APIRouter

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