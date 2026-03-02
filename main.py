from flask import Flask

app = Flask(__name__)

@app.route("/")
def inicio():
    return "Sistema de clasificación activo"

@app.route("/operador")
def operador():
    return "Interfaz del operador"

@app.route("/tecnico")
def tecnico():
    return "Interfaz del técnico"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)