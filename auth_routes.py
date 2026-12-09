from fastapi import APIRouter, Depends, HTTPException
from models import Usuario, db
from sqlalchemy.orm import Session
from dependencies import pegar_sessao
from main import bcrypt_context
from schemas import UsuarioSchema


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
async def criar_conta(usuario_schema: UsuarioSchema, session: Session = Depends(pegar_sessao)):
    """
    Essa é a rota de criação de conta do sistema
    """

    usuario = session.query(Usuario).filter(Usuario.email == usuario_schema.email).first()
    if usuario:
        # já existe um usuario com esse email
        raise HTTPException(status_code=400, detail="Já existe um usuário com esse email")
    else:
        senha_criptografada = bcrypt_context.hash(usuario_schema.senha)
        novo_usuario = Usuario(nome=usuario_schema.nome, email=usuario_schema.email, senha=senha_criptografada, ativo=usuario_schema.ativo, admin=usuario_schema.admin)
        session.add(novo_usuario)
        session.commit()
        return {
            "message": f"Usuário cadastrado com sucesso! {novo_usuario.nome} / {novo_usuario.email}",
        }
        
@auth_router.post("/login")