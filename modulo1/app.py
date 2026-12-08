from flask import Flask
app = Flask(__name__)
@app.route('/')
def inicio():
    return '<a href="/acerca">acerca</a>'

@app.route('/acerca')
def acerca():
    return "<h1>Sección acerca</h1>"

if __name__ == '__main__':
    app.run(debug=True)