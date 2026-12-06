from fastapi import APIRouter

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") #Endpoint padrão
async def autenticar():
    """
    Essa é a rota padrão de autenticação do sistema
    """
    
    return {
            "message": "Bem-vindo à API de autenticação!, você acessou a rota padrão",
            "autenticado": False
            }