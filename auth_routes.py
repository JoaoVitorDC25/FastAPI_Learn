from fastapi import APIRouter, Depends
from models import Usuario, db
from sqlalchemy.orm import sessionmaker
from dependencies import pegar_sessao

auth_router = APIRouter(prefix="/auth", tags=["auth"])

@auth_router.get("/") #Endpoint padrão
async def home():
    """
    Essa é a rota padrão de autenticação do sistema
    """
    
    return {
            "message": "Bem-vindo à API de autenticação!, você acessou a rota padrão",
            "autenticado": False
            }
    
@auth_router.post("/criar_conta")
async def criar_conta(email: str, senha: str, nome: str, session = Depends(pegar_sessao)):
    """
    Essa é a rota de criação de conta do sistema
    """

    usuario = session.query(Usuario).filter(Usuario.email == email).first()
    if usuario:
        # já existe um usuario com esse email
        return {
            "message": "Já existe um usuário com esse email!"
        }
    else:
        novo_usuario = Usuario(nome, email, senha, ativo=True, admin=False)
        session.add(novo_usuario)
        session.commit()
        return {
            "message": "Usuário cadastrado com sucesso!"
        }