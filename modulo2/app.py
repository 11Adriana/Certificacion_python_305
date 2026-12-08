
from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return """
    <h1>Hola, Flask</h1>
    <p>Bienvenido a la bitácora de pedidos.</p>
    <a href="/ayuda">Ir a Ayuda</a>
    """

@app.route("/acerca")
def acerca():
    return "<h1>Acerca</h1><p>Registro de pedidos.</p>"

@app.route("/ayuda")
def ayuda():
    return """
    <h1>Ayuda</h1>
    <p>Esta bitácora permitirá registrar, consultar y organizar los pedidos de manera sencilla.</p>
    """

if __name__ == "__main__":
    app.run(debug=True)
