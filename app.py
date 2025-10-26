from flask import Flask, render_template, request, redirect, url_for

# Inicializar a aplicação Flask
app = Flask(__name__)

# Lista para armazenar as tarefas (em uma aplicação real, usaria um banco de dados)
tarefas = []
id_counter = 1

# Função para adicionar uma nova tarefa
def adicionar_tarefa(texto):
    global id_counter
    tarefa = {
        'id': id_counter,
        'texto': texto,
        'completa': False
    }
    tarefas.append(tarefa)
    id_counter += 1

# Função para marcar uma tarefa como completa
def completar_tarefa(id):
    for tarefa in tarefas:
        if tarefa['id'] == id:
            tarefa['completa'] = True
            break

# Página principal (/): exibe a lista de tarefas e formulário para adicionar nova tarefa
@app.route('/', methods=['GET'])
def index():
    return render_template('index.html', tarefas=tarefas)

# Ação /adicionar: processa formulário de nova tarefa (POST) e redireciona para /
@app.route('/adicionar', methods=['POST'])
def adicionar():
    texto = request.form.get('texto')
    if texto:
        adicionar_tarefa(texto)
    return redirect(url_for('index'))

# Ação /completar/<id>: marca tarefa como concluída e redireciona para /
@app.route('/completar/<int:id>', methods=['GET'])
def completar(id):
    completar_tarefa(id)
    return redirect(url_for('index'))

# Executar a aplicação
if __name__ == '__main__':
    app.run(debug=True)
