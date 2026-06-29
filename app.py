import streamlit as st
import pandas as pd
import os
import matplotlib.pyplot as plt
from datetime import datetime, timedelta

# Configuración de página con estilo de lujo
st.set_page_config(page_title="Omnia Hotels Management", layout="wide")

# --- DISEÑO DEL "MEJOR DISEÑADOR DEL MUNDO" ---
st.markdown("""
    <style>
    /* Estilo general y fuentes */
    @import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700&family=Lato:wght@300;400&display=swap');
    
    .main { background-color: #0e1117; }
    
    /* Estrellas amarillas */
    .estrella-amarilla { color: #D4AF37 !important; font-size: 24px; }
    
    /* Título elegante */
    .titulo-luxury {
        font-family: 'Playfair Display', serif;
        color: white;
        text-align: center;
        padding-bottom: 20px;
        border-bottom: 1px solid #333;
    }

    /* Botones de navegación personalizados */
    div.stButton > button {
        background-color: transparent !important;
        border: 1px solid #D4AF37 !important;
        color: #D4AF37 !important;
        font-family: 'Lato', sans-serif;
        font-weight: 300 !important;
        letter-spacing: 2px;
        text-transform: uppercase;
        padding: 10px 25px !important;
        border-radius: 2px !important; /* Cuadrado elegante */
        transition: all 0.4s ease;
        width: 100%;
    }
    
    div.stButton > button:hover {
        background-color: #D4AF37 !important;
        color: black !important;
        box-shadow: 0px 0px 15px rgba(212, 175, 55, 0.4);
    }
    
    /* Estilo de la tabla editora */
    .stDataEditor {
        border: 1px solid #333 !important;
        border-radius: 5px;
    }
    </style>
    """, unsafe_allow_html=True)

# --- ENCABEZADO ---
st.markdown(f"""
    <div class='titulo-luxury'>
        <h1>🛎️ OMNIA HOTELS <span style='font-size:15px; vertical-align:middle; opacity:0.6;'>LUXURY MANAGEMENT</span></h1>
        <p><span class='estrella-amarilla'>★★★★</span></p>
    </div>
    """, unsafe_allow_html=True)

# Gestión de fechas
if 'fecha_inicio' not in st.session_state:
    st.session_state.fecha_inicio = datetime(2026, 7, 6)

def cambiar_semana(dias):
    st.session_state.fecha_inicio += timedelta(days=dias)

st.write("") # Espacio

# --- NAVEGACIÓN PROFESIONAL ---
col_izq, col_centro, col_der = st.columns([4, 2, 4])

with col_izq:
    if st.button("« Precedente"):
        cambiar_semana(-7)

with col_centro:
    st.markdown("<p style='text-align:center; color:#D4AF37; padding-top:10px;'>PIANIFICAZIONE</p>", unsafe_allow_html=True)

with col_der:
    if st.button("Prossima »"):
        cambiar_semana(7)

st.write("")

# --- CUERPO DE LA APP ---
nombre_hotel = st.text_input("Nome dell'Hotel:", value="Hotel San Martín")

# Configurar fechas de la tabla
dias_it = ["Lunedì", "Martedì", "Mercoledì", "Giovedì", "Venerdì", "Sabato", "Domenica"]
cols_actuales = [(st.session_state.fecha_inicio + timedelta(days=i)).strftime(f'{dias_it[i]} %d/%m') for i in range(7)]

archivo_datos = "base_turnos.csv"
if os.path.exists(archivo_datos):
    df = pd.read_csv(archivo_datos, index_col=0)
    df = df.reindex(columns=cols_actuales, fill_value="/")
else:
    empleados = ["Lingur", "Stoian", "Ali", "Francesco", "Frank", "Manjol", "Tolentino", "Jimmy"]
    df = pd.DataFrame("/", index=empleados, columns=cols_actuales)

# Editor
df_editado = st.data_editor(df, use_container_width=True)

# Botón Guardar con estilo
if st.button("💾 SALVA PROGRAMMAZIONE"):
    df_editado.to_csv(archivo_datos)
    st.success("Cambios guardados en la nube.")

# --- GENERADOR DE IMAGEN ---
if st.button("📸 GENERA ANTEPRIMA"):
    fig, ax = plt.subplots(figsize=(16, 9))
    fig.patch.set_facecolor('#FDF5E6') 
    ax.axis('off')
    
    plt.text(0.5, 0.95, f"{nombre_hotel} - Orario Settimanale", fontsize=28, ha='center', fontweight='bold', color='black', family='serif')
    
    tabla = ax.table(cellText=df_editado.values, colLabels=df_editado.columns, 
                     rowLabels=df_editado.index, loc='center', cellLoc='center')
    tabla.scale(1.2, 3)
    
    for (i, j), cell in tabla.get_celld().items():
        cell.set_edgecolor('#333333')
        cell.get_text().set_fontsize(13)
        cell.get_text().set_weight('bold')
        
        if i > 0 and j >= 0:
            val = str(df_editado.iloc[i-1, j])
            if val == 'N': 
                cell.set_facecolor('#2C3E50')
                cell.get_text().set_color('white')
            elif val == 'M': cell.set_facecolor('#A9CCE3')
            elif val == 'P': 
                cell.set_facecolor('#D4AF37')
                cell.get_text().set_color('black')
            else: cell.set_facecolor('#FFFFFF')

    plt.savefig("report.jpg", bbox_inches='tight', dpi=300)
    st.image("report.jpg")
