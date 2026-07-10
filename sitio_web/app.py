from flask import Flask
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)


def crear_base_datos():

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    cursor.execute("CREATE TABLE IF NOT EXISTS usuarios (usuario TEXT, password TEXT)")

    usuario = "Erick"
    password = generate_password_hash("123456")

    cursor.execute("INSERT INTO usuarios VALUES (?, ?)", (usuario, password))

    conexion.commit()
    conexion.close()



def validar_usuario():

    usuario = input("Ingrese el usuario: ")
    clave = input("Ingrese la contraseña: ")

    conexion = sqlite3.connect("usuarios.db")
    cursor = conexion.cursor()

    cursor.execute("SELECT password FROM usuarios WHERE usuario = ?", (usuario,))
    dato = cursor.fetchone()

    if dato:
        if check_password_hash(dato[0], clave):
            print("Usuario válido")
        else:
            print("Contraseña incorrecta")
    else:
        print("Usuario no existe")

    conexion.close()


@app.route("/")
def inicio():
    return "<h1>Sitio Web DRY7122</h1><p>Servidor funcionando correctamente.</p>"


if __name__ == "__main__":
    crear_base_datos()
    validar_usuario()
    app.run(host="0.0.0.0", port=5800, debug=True)
