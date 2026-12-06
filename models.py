from sqlalchemy import create_engine, Column, Integer, String, Boolean, Float, ForeignKey
from sqlalchemy.orm import declarative_base
#from sqlalchemy_utils.types import ChoiceType

# Cria a conexão
db = create_engine("sqlite:///mydatabase.db")

# Cria a base de dados
Base = declarative_base()

# Cria as classes / tabelas
# Usuario
class Usuario(Base):
    __tablename__ = "usuarios"
    
    id = Column("id", Integer, primary_key=True, autoincrement=True) 
    nome = Column("nome", String)
    email = Column("email", String, nullable=False) # Não pode criar um usuário sem email
    senha = Column("senha", String)
    ativo = Column("ativo", Boolean)
    admin = Column("admin", Boolean, default=False)
    
    def __init__(self, nome, email, senha, ativo, admin):
        self.nome = nome
        self.email = email
        self.senha = senha
        self.ativo = ativo
        self.admin = admin
    
# Pedido
class Pedido(Base):
    __tablename__ = "pedidos"
    
    # STATUS_PEDIDO = (
    #     ("PENDENTE","PENDENTE"),
    #     ("CANCELADO","CANCELADO"),
    #     ("FINALIZADO","FINALIZADO")
    # )
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    status = Column("status", String) # pendente, cancelado, finalizado
    usuario_id = Column("usuario_id", ForeignKey("usuarios.id"))
    preco = Column("preco", Float)
    #itens 
    
    def __init__(self, usuario_id, status="PENDENTE", preco=0):
        self.usuario_id = usuario_id
        self.status = status
        self.preco = preco
        
# ItensPedido
class ItemPedido(Base):
    __tablename__ = "itens_pedido"
    
    id = Column("id", Integer, primary_key=True, autoincrement=True)
    quantidade = Column("quantidade", Integer)
    sabor = Column("sabor", String)
    tamanho = Column("tamanho", String)
    preco_unitario = Column("preco_unitario", Float)
    pedido_id = Column("pedido_id", ForeignKey("pedidos.id"))
    
    def __init__(self, quantidade, sabor, tamanho, preco_unitario, pedido_id):
        self.quantidade = quantidade
        self.sabor = sabor
        self.tamanho = tamanho
        self.preco_unitario = preco_unitario
        self.pedido_id = pedido_id

# Executa a criação das tabelas no banco de dados