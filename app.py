# isso é um comentario

# essa linha importa 
from flask import Flask

# cria a aplicação flask
app = Flask(__name__)

# define rota para a pagina inicial
@app.route("/")
def hello_world():
    # rotorna uma resposta rapida
    return "<p>Hello, World!</p>"

@app.route("/meunome")
def meu_nome():
    return "<h1>Me chame de:</h1><p>Rian<p>"

#faz a aplicação rodar - ultima coisa
if __name__ == "__main__":
    app.run(debug=True)
