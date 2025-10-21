import streamlit as st
import sqlite3
import pandas as pd

# --- FUNCIONES PARA LA BASE DE DATOS ---
def conectar():
    return sqlite3.connect('invitados.db')

def crear_invitado(nombre, apellidos, telefono, correo, asistira, acompanantes):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO invitados (nombre, apellidos, telefono, correo, asistira, acompanantes) VALUES (?, ?, ?, ?, ?, ?)",
                   (nombre, apellidos, telefono, correo, asistira, acompanantes))
    conn.commit()
    conn.close()

def leer_invitados():
    conn = conectar()
    df = pd.read_sql_query("SELECT * FROM invitados", conn)
    conn.close()
    return df

def actualizar_invitado(id_, nombre, apellidos, telefono, correo, asistira, acompanantes):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("""
        UPDATE invitados
        SET nombre=?, apellidos=?, telefono=?, correo=?, asistira=?, acompanantes=?
        WHERE id=?
    """, (nombre, apellidos, telefono, correo, asistira, acompanantes, id_))
    conn.commit()
    conn.close()

def eliminar_invitado(id_):
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM invitados WHERE id=?", (id_,))
    conn.commit()
    conn.close()


# --- INTERFAZ STREAMLIT ---
st.set_page_config(page_title="Gestión de Invitados", page_icon="🎉", layout="centered")
st.title("🎉 Lista de invitados - Aniversario")

menu = ["Registrar", "Ver lista", "Editar / Eliminar"]
opcion = st.sidebar.selectbox("Menú", menu)

# --- REGISTRAR INVITADO ---
if opcion == "Registrar":
    st.subheader("Agregar nuevo invitado")

    with st.form("form_invitado"):
        nombre = st.text_input("Nombre")
        apellidos = st.text_input("Apellidos")
        telefono = st.text_input("Teléfono")
        correo = st.text_input("Correo electrónico")
        asistira = st.selectbox("¿Asistirá?", ["Sí", "No", "No ha confirmado"])
        acompanantes = st.number_input("Número de acompañantes", min_value=0, step=1)

        submitted = st.form_submit_button("Guardar invitado")

        if submitted:
            if nombre and apellidos:
                crear_invitado(nombre, apellidos, telefono, correo, asistira, acompanantes)
                st.success(f"✅ Invitado {nombre} {apellidos} registrado correctamente.")
            else:
                st.warning("Por favor, llena los campos obligatorios: nombre y apellidos.")

# --- VER LISTA DE INVITADOS ---
elif opcion == "Ver lista":
    st.subheader("Lista de invitados")
    df = leer_invitados()
    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("Aún no hay invitados registrados.")

# --- EDITAR / ELIMINAR INVITADO ---
elif opcion == "Editar / Eliminar":
    st.subheader("Editar o eliminar invitado")
    df = leer_invitados()

    if not df.empty:
        id_seleccionado = st.selectbox("Selecciona un invitado", df["id"])
        invitado = df[df["id"] == id_seleccionado].iloc[0]

        with st.form("editar_invitado"):
            nombre = st.text_input("Nombre", invitado["nombre"])
            apellidos = st.text_input("Apellidos", invitado["apellidos"])
            telefono = st.text_input("Teléfono", invitado["telefono"])
            correo = st.text_input("Correo electrónico", invitado["correo"])
            asistira = st.selectbox("¿Asistirá?", ["Sí", "No", "No ha confirmado"], 
                                    index=["Sí", "No", "No ha confirmado"].index(invitado["asistira"]))
            acompanantes = st.number_input("Número de acompañantes", min_value=0, value=int(invitado["acompanantes"]), step=1)

            col1, col2 = st.columns(2)
            with col1:
                actualizar = st.form_submit_button("💾 Actualizar")
            with col2:
                eliminar = st.form_submit_button("🗑️ Eliminar")

            if actualizar:
                actualizar_invitado(id_seleccionado, nombre, apellidos, telefono, correo, asistira, acompanantes)
                st.success("✅ Invitado actualizado correctamente.")
            if eliminar:
                eliminar_invitado(id_seleccionado)
                st.warning("🗑️ Invitado eliminado correctamente.")
    else:
        st.info("No hay invitados para editar o eliminar.")
