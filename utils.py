from sqlalchemy.exc import SQLAlchemyError

from models import local_secao, Pessoa, Atividade
from sqlalchemy import select

def criar_pessoas():
    db_session = local_secao()
    nome = input('Digite seu nome: ')
    cpf = input('Digite seu cpf: ')
    sobrenome = input('Digite seu sobrenome: ')
    nova_pessoa = Pessoa(nome=nome, cpf=cpf, sobrenome=sobrenome)
    db_session.add(nova_pessoa)
    db_session.commit()





def criar_atividades():
        db_session = local_secao()
        nome = input('Nome da atividade: ')
        pessoa = int(input('Pessoa: '))
        nova_atividade = Atividade(nome=nome, pessoa_id=pessoa)
        db_session.add(nova_atividade)
        db_session.commit()




def listar_pessoas():
    db_session = local_secao()
    dados_pessoas = select(Pessoa)
    resultado = db_session.execute(dados_pessoas).fetchall()
    print(resultado)

def buscar_pessoa():
    db_session = local_secao()
    listar_pessoas()
    cpf = input('CPF: ')
    dados_pessoa = select(Pessoa).where(Pessoa.cpf == cpf)
    resultado = db_session.execute(dados_pessoa).scalar()
    print(resultado)




def listar_atividades():
    db_session = local_secao()
    dados_atividades = select(Atividade)
    resultado = db_session.execute(dados_atividades).fetchall()
    print(resultado)

#if __name__ == '__main__':
    #listar_pessoas()

def buscar_atividade():
    db_session = local_secao()
    listar_atividades()
    id = input('ID PESSOA: ')
    dados_atividades = select(Atividade).where(Atividade.id == id)
    result = db_session.execute(dados_atividades).scalar()
    print(result)

#if __name__ == '__main__':
    #buscar_atividade()

def atualizar_pessoa():
    db_session = local_secao()
    listar_pessoas()
    id = int(input('ID PESSOA: '))
    pessoa_info = select(Pessoa).where(Pessoa.id == id)
    result = db_session.execute(pessoa_info).scalar()
    novo_nome = input(f'nome atual:{result.nome} - Nome Novo: ')
    novo_cpf = input(f'CPF atual:{result.cpf} - CPF: ')
    novo_sobr = input(f'Sobrenome atual:{result.sobrenome} - Sobrenome: ')
    if novo_nome:
        result.nome = novo_nome
    if novo_cpf:
        result.cpf = novo_cpf
    if novo_sobr:
        result.sobrenome = novo_sobr
    db_session.commit()



def atualizar_atividade():
    db_session = local_secao()
    listar_atividades()
    id = int(input('ID: '))
    atividade_info = select(Atividade).where(Atividade.id == id)
    result = db_session.execute(atividade_info).scalar()
    nova_atividade = input(f'Atividade atual: {result.nome} - Atividade Novo: ')
    nova_pessoa = input(f'Pessoa atual: {result.pessoa_id} - Pessoa Novo: ')

    if nova_atividade:
        result.nome = nova_atividade

    if nova_pessoa:
        result.pessoa_id = nova_pessoa

    db_session.commit()

#atualizar_pessoa()
#buscar_pessoa()

#atualizar_atividade()
#buscar_atividade()


def deletar_pessoa():
    db_session = local_secao()
    cpf = input('CPF: ')
    dados_pessoa = select(Pessoa).where(Pessoa.cpf == cpf)
    # one_or_none() ou first ()
    # pois eles retornam o objetivo completo ou None se não encontrado.
    resultado = db_session.execute(dados_pessoa).scalar_one_or_none()
    try:
        if resultado:
            db_session.delete(resultado)
            db_session.commit()
            print(f'Pessoa com CPF {cpf} deletada com sucesso.')
        else:
            print(f'Nenhuma pessoa encontrada com CPF: {cpf}.')
    except SQLAlchemyError as e:
        db_session.rollback()
        print(f'Erro ao tentar deletar pessoa: {e}')
    finally:
        db_session.close()

def deletar_atividade():
    db_session = local_secao()
    id = input('ID: ')
    dados_atividade = select(Atividade).where(Atividade.id == id)
    # one_or_none() ou first ()
    # pois eles retornam o objetivo completo ou None se não encontrado.
    resultado = db_session.execute(dados_atividade).scalar_one_or_none()
    try:
        if resultado:
            db_session.delete(resultado)
            db_session.commit()
            print(f'Pessoa com CPF {id} deletada com sucesso.')
        else:
            print(f'Nenhuma pessoa encontrada com CPF: {id}.')
    except SQLAlchemyError as e:
        db_session.rollback()
        print(f'Erro ao tentar deletar pessoa: {e}')
    finally:
        db_session.close()

if __name__ == '__main__':
    #deletar_pessoa()
    deletar_atividade()
