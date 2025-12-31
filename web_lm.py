import streamlit as st
import pandas as pd

# Configuración de la página
st.set_page_config(page_title="LM Tech - Recargas", page_icon="💎", layout="centered")

# --- AJUSTA TU NÚMERO AQUÍ ---
# Código de país (507 para Panamá) + tu número sin espacios
mi_numero = "50767758323" 
mensaje_predeterminado = "¡Hola LM Tech! 👋 Vi los precios en tu web y quiero hacer una recarga de diamantes 💎."

# Crear el link oficial de WhatsApp
link_wa = f"https://wa.me/{mi_numero}?text={mensaje_predeterminado.replace(' ', '%20')}"

st.title("💎 LM TECH: Catálogo de Recargas")
st.write("### Precios actualizados en tiempo real")

# Cargar los datos del Excel
try:
    df = pd.read_excel("Catalogo_Premium_LM_Tech.xlsx")
    df["PRECIO LM TECH ($)"] = df["PRECIO LM TECH ($)"].map("${:,.2f}".format)
    st.dataframe(df, hide_index=True, use_container_width=True)
except:
    st.error("No se encontró el archivo de precios. ¡Ejecuta el bot primero!")

# --- BOTÓN DE COMPRA PROFESIONAL ---
st.markdown(f"""
    <a href="{link_wa}" target="_blank" style="text-decoration: none;">
        <div style="
            background-color: #25D366;
            color: white;
            padding: 15px;
            text-align: center;
            border-radius: 10px;
            font-size: 20px;
            font-weight: bold;
            margin-top: 20px;
            box-shadow: 2px 2px 10px rgba(0,0,0,0.1);
        ">
            🟢 PEDIR RECARGA POR WHATSAPP
        </div>
    </a>
    """, unsafe_allow_html=True)

st.caption("Al tocar el botón se abrirá tu WhatsApp para atenderte de inmediato.")