"# FastAPI_Learn" 

Bibliotecas utilizadas:
FastAPI
Uvicorn
SQLAlchemy
Passlib
Python-Jose 
Python-Dotenv
Python=Multipart

Para rodar no terminal, executrar = uvicorn main:app --reload

auth_routes = Rotas de autenticação

O SQLAlchemy é utilizado par otimizar a conversão de classes (models) para o banco de dados

Para rodar o alembic e realizar a migração, no terminal = alembic revision --autogenerate -m ""

E para atualizar = alembic upgrade head