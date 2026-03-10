from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base


Base = declarative_base()

class Aluno(Base):
    __tablename__ = "informacao"

    id = Column(Integer, primary_key=True)
    nome = Column(String(100))
    idade = Column(Integer)
    curso = Column(String(300))

    def __init__(self, nome, idade, curso):
        self.nome = nome
        self.idade = idade
        self.curso = curso
    

engine = create_engine("sqlite:///informacao.db", echo=True)
Base.metadata.create_all(engine)


