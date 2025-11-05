import mysql.connector 
from mysql.connector import Error
import sys
import os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))


def conectar_bbdd(host, user, password, database):
    try:
        conexion = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=database
        )
        if conexion.is_connected():
            return conexion
    except Error:
        return None

def validar_usuario(conexion, username, password):
    if not conexion:
        return False
    cursor = conexion.cursor(dictionary=True)
    query = "SELECT * FROM usuarios WHERE username = %s AND password = %s"
    cursor.execute(query, (username, password))
    resultado = cursor.fetchone()
    cursor.close()
    return resultado is not None

def saludar(nombre):
    return f"Hola, {nombre}!"

def sumar(a, b):
    return a + b
