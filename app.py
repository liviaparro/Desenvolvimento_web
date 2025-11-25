from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError

from models import local_secao, Pessoa, Atividade
from sqlalchemy import select
app = Flask(__name__)


#@app.route('/')
#def hello_world():
    #return 'Hello, World!/ Olá Mundo!'
@app.route('/')
def home():
    return redirect('/index')



@app.route('/index')
def index():
    return render_template('index.html')

@app.route('/pessoas')
def get_pessoas():
    db_session = local_secao()
    try:
        sql_pessoas = select(Pessoa)
        resultado = db_session.execute(sql_pessoas).fetchall()
        return render_template('pessoas.html', var_pessoas=resultado)
    except SQLAlchemyError as e:
        print(f'Erro na base de dados: {e}')
    except Exception as ex:
        print(f'Ocorreu um erro ao consultar pessoas: {ex}')
    finally:
        db_session.close()

@app.route('/detalhes/<var_id>' ,methods=['GET'])
def detalhes_pessoa(var_id):
    db_session = local_secao()
    try:
        detalhes_pessoa = select(Pessoa).where(Pessoa.id == var_id)
        resultado = db_session.execute(detalhes_pessoa).scalar_one_or_none()
        return render_template('detalhes_pessoa.html', var_detalhes=resultado)
    except SQLAlchemyError as e:
        print(f'Erro na base de dados: {e}')
        flash(f'Erro na base de dados')
        return redirect(url_for('get_pessoas'))
    except Exception as e:
        print(f'Erro: {e}')
        flash(f'Ocorreu um erro ao exibir detalhes')
        return redirect(url_for('get_pessoas'))
    finally:
        db_session.close()

@app.route('/criar_pessoa', methods=['GET', 'POST'])
def post_pessoa():
    if request.method == 'POST':
        if not request.form['form_nome']:
            flash("Preencha o nome", "error")
        if not request.form['form_sobrenome']:
            flash("Preencha o sobrenome", "error")
        if not request.form['form_cpf']:
            flash("Preencha o cpf", "error")


        dados_pessoa = Pessoa(nome=request.form['nome'], sobrenome=request.form['sobrenome'], cpf=request.form['cpf'])
        db_session = local_secao()
        try:
           db_session.add(dados_pessoa)
           db_session.commit()
           flash('Pessoa criada com sucesso', 'success')
           return redirect(url_for('get_pessoas'))
        except SQLAlchemyError as e:
            print(f'Erro ao cadastrar pessoa: {e}')
            db_session.rollback()
        finally:
            db_session.close()

    return render_template('criar_pessoa.html')

@app.route('/editar_pessoa/<var_id>', methods=['GET', 'POST'])
def editar_pessoa(var_id):
    db_session = local_secao()
    pessoa_editar = select(Pessoa).where(Pessoa.id == var_id)
    resultado = db_session.execute(pessoa_editar).scalar_one_or_none()
    if request.method == 'POST':
        nome = request.form.get('form_nome')
        sobrenome = request.form.get('form_sobrenome')
        cpf = request.form.get('form_cpf')
        if nome :
            resultado.nome = nome
        if sobrenome != '':
            resultado.sobrenome = sobrenome
        if cpf != '':
            resultado.cpf = cpf
        try:
            db_session.commit()
            flash('Pessoa atualizada com sucesso', 'success')
            return redirect(url_for('pessoas'))
        except SQLAlchemyError as e:
            print(f'Erro na base de dados: {e}')
            flash(f'Erro no banco ao atualizar: {e}', 'error')
            db_session.rollback()
            return redirect(url_for('pessoas'))
        except Exception as ex:
            print(f'Ocorreu um erro ao atualizar: {ex}')
            flash(f'Ocorreu um erro ao atualizar: {ex}', 'error')
            return redirect(url_for('pessoas'))
        finally:
            db_session.close()


    return render_template('editar_pessoa.html',dados_pessoa = resultado)



if __name__ == '__main__':
    app.run(debug=True)

#from flask import Flask, render_template, request, redirect, url_for




