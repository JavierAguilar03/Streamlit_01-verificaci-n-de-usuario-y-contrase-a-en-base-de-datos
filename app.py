import streamlit as st
from src.my_library import conectar_bbdd, validar_usuario, saludar, sumar

st.title("Aplicación con autenticación MySQL")

# Sección de login
st.header("Acceso de usuario")
username = st.text_input("Usuario")
password = st.text_input("Contraseña", type="password")

if st.button("Iniciar sesión"):
    conexion = conectar_bbdd("localhost", "root", "1234", "usuarios_streamlit_01")
    if validar_usuario(conexion, username, password):
        st.success("Acceso concedido")
        st.session_state["autenticado"] = True
    else:
        st.error("Usuario o contraseña incorrectos")

# Interfaz post login
if st.session_state.get("autenticado"):
    st.subheader("Zona privada")

    nombre = st.text_input("Ingrese su nombre")
    if st.button("Saludar"):
        st.write(saludar(nombre))

    st.subheader("Suma de números")
    num1 = st.number_input("Ingrese el 1º número", value=0)
    num2 = st.number_input("Ingrese el 2º número", value=0)
    if st.button("Sumar"):
        st.write(f"Resultado: {sumar(num1, num2)}")
