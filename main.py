from sqlalchemy import create_engine
from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base
from sqlalchemy.orm import sessionmaker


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

    def __repr__(self):
        return f"Aluno (id={self.id}, nome={self.nome}, idade={self.idade}, curso={self.curso})"
    

engine = create_engine("sqlite:///informacao.db", echo=True)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)

session = Session()

aluno1 = Aluno("Cassio", 16, "Como fazer jogo no roblox")
aluno2 = Aluno("Balder", 17, "Como jogar de splashyard")
aluno3 = Aluno("Raul", 17, "Culinaria da Fogazza")
aluno4 = Aluno("Zamboni", 17, "ajudante de festa")
aluno5 = Aluno("Ana", 19, "Veterinario")
aluno6 = Aluno("Jorge", 32, "Fazandaria")
aluno7 = Aluno("Davi", 23, "Como virar BBB")
aluno8 = Aluno("Damas", 17, "Como sobreviver no mês com 12 reais")


# session.add(aluno2)
# session.add(aluno3)
# session.add(aluno4)
# session.add(aluno5)
# session.add(aluno6)
# session.add(aluno7)
# session.add(aluno8)

#session.commit()

classe = session.query(Aluno).all()
print(classe)


#atualizar_aluno1 = session.query(Aluno).filter_by(id=1).first()
#atualizar_aluno1.curso = "Back-end com Gabriel"
#session.commit()

#id = input("Digite o id de quem voce quer apagar")
#buscar_aluno = session.query(Aluno).filter_by(id=1).first()
#session.delete(buscar_aluno)
#session.commit()

alunos_velhos = session.query(Aluno).filter(Aluno.idade > 19).all()
for p in alunos_velhos:
    print(p)