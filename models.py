from sqlalchemy import Column, DateTime, func, ForeignKey ,Integer, String, create_engine

# importar bibliotecas
from sqlalchemy import create_engine, Column
from sqlalchemy.orm import sessionmaker, declarative_base
# conexão com base de dados
engine = create_engine('mysql+pymysql://root:senaisp@localhost:3306/portal')

# configurar seções locais
local_secao = sessionmaker(bind=engine)
base = declarative_base()

# base
class Pessoa(base):
    __tablename__ = 'pessoas'
    id = Column(Integer, primary_key=True)
    nome = Column(String(50), nullable=False)
    sobrenome = Column(String(100), nullable=True)
    cpf = Column(String(11), unique=True, nullable=False)
    criado_em = Column(DateTime, nullable=False, server_default=func.now())

    def __repr__(self):
        return f'<Usuario(nome={self.nome}, cpf={self.cpf}, criado_em={self.criado_em})>'


class Atividade(base):
    __tablename__ = 'atividades'
    id = Column(Integer, primary_key=True)
    nome = Column(String(80), nullable=False)
    pessoa_id = Column(Integer, ForeignKey('pessoas.id'))

    def __repr__(self):
        return f'<Atividade: {self.nome}, Pessoas: {self.pessoa_id}>, ID: {self.id}'