import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Configuración inicial de la página
st.set_page_config(page_title="Omnia Hotels - Management", layout="wide")

# Estilos CSS
st.markdown("""
    <style>
    .estrella-amarilla { color: #FFD700 !important; }
    div.stButton > button {
        background-color: transparent !important;
        border: 1px solid #D4AF37 !important;
        color: #8B4513 !important;
        font-weight: 600 !important;
        padding: 8px 20px !important;
        border-radius: 50px !important;
    }
    div.stButton > button:hover {
        background-color: #D4AF37 !important;
        color: white !important;
    }
    </style>
    """, unsafe_allow_html=True)

# Título con estrellas amarillas
st.markdown("<h1>📅 Gestione Turni | OMNIA HOTELS <span class='estrella-amarilla'>★★★★</span></h1>", unsafe_allow_html=True)

# Gestión de nombre y fechas
nombre_hotel = st.text_input("Nombre del Hotel para la imagen:", value="Hotel San Martín")

if 'fecha_inicio' not in st.session_state:
    st.session_state.fecha_inicio = datetime(2026, 7, 6)

def cambiar_semana(dias):
    st.session_state.fecha_inicio += timedelta(days=dias)

# Botones de navegación
col1, col2, _ = st.columns([2, 2, 8])
with col1:
    if st.button("⬅️ Settimana precedente"): cambiar_semana(-7)
with col2:
    if st.button("Settimana prossima ➡️"): cambiar_semana(7)

# Carga o creación de datos
archivo_datos = "base_turnos.csv"
dias_it = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
cols_actuales = [(st.session_state.fecha_inicio + timedelta(days=i)).strftime(f'{dias_it[i]} %d/%m') for i in range(7)]

if os.path.exists(archivo_datos):
    df = pd.read_csv(archivo_datos, index_col=0)
    df = df.reindex(columns=cols_actuales, fill_value="/")
else:
    empleados = ["Lingur", "Stoian", "Ali", "Francesco", "Frank", "Manjol", "Tolentino", "Jimmy"]
    df = pd.DataFrame("/", index=empleados, columns=cols_actuales)

# Editor interactivo
df_editado = st.data_editor(df, use_container_width=True)

if st.button("💾 Salva le impostazioni"):
    df_editado.to_csv(archivo_datos)
    st.success("Dati aggiornati.")

# Generador de imagen
if st.button("📸 Genera Imagen"):
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.patch.set_facecolor('#FDF5E6') # Fondo crema
    ax.axis('off')
    
    # Título en negro
    plt.text(0.5, 0.95, f"{nombre_hotel} - Programmazione", fontsize=28, ha='center', fontweight='bold', color='black')
    
    tabla = ax.table(cellText=df_editado.values, colLabels=df_editado.columns, 
                     rowLabels=df_editado.index, loc='center', cellLoc='center')
    tabla.scale(1.2, 3)
    
    # Aplicar diseño: Fuentes grandes, negritas, bordes negros y P negra
    for (i, j), cell in tabla.get_celld().items():
        cell.set_edgecolor('black') 
        cell.get_text().set_fontsize(14) 
        cell.get_text().set_weight('bold') 
        
        if i > 0 and j >= 0:
            val = str(df_editado.iloc[i-1, j])
            # Colores de celda y lógica de color de letra
            if val == 'N': 
                cell.set_facecolor('#2C3E50')
                cell.get_text().set_color('white')
            elif val == 'M': 
                cell.set_facecolor('#A9CCE3')
            elif val == 'P': 
                cell.set_facecolor('#D4AF37')
                cell.get_text().set_color('black') # P en negro para resaltar
            else: 
                cell.set_facecolor('#FFFFFF')

    plt.savefig("orario_definitivo.jpg", bbox_inches='tight', dpi=600)
    st.image("orario_definitivo.jpg")