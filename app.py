import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Panel de Inteligencia Administrativa",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ Panel de Inteligencia Administrativa")
st.caption("Sistema móvil para análisis de perfiles públicos y evidencias verificables.")

st.warning(
    "Este sistema solo debe utilizar información pública, verificable y autorizada. "
    "No determina culpabilidad ni responsabilidad legal."
)

st.header("1. Datos del perfil")

nombre = st.text_input("Nombre de la persona")
ciudad = st.text_input("Ciudad")
institucion = st.text_input("Institución pública o privada")
cargo = st.text_input("Cargo o función")
fecha_inicio = st.date_input("Fecha inicial", value=date.today())
fecha_final = st.date_input("Fecha final", value=date.today())

st.header("2. Registro de hallazgo público")

fuente = st.text_input("Fuente consultada")
tipo_fuente = st.selectbox(
    "Tipo de fuente",
    [
        "Red social pública",
        "Noticia",
        "Fuente oficial",
        "Registro público",
        "Documento institucional",
        "Otra fuente pública"
    ]
)

hallazgo = st.text_area("Resumen del hallazgo")
url = st.text_input("Enlace de la fuente")
imagen_url = st.text_input("URL de imagen pública, si aplica")

confiabilidad = st.slider("Confiabilidad de la fuente", 1, 5, 3)
riesgo = st.slider("Nivel de riesgo jurídico-reputacional", 1, 5, 1)

estado = st.selectbox(
    "Estado de verificación",
    ["Pendiente", "Verificado", "Descartado"]
)

if "hallazgos" not in st.session_state:
    st.session_state.hallazgos = []

if st.button("Agregar hallazgo"):
    st.session_state.hallazgos.append({
        "Nombre": nombre,
        "Ciudad": ciudad,
        "Institución": institucion,
        "Cargo": cargo,
        "Fecha inicial": fecha_inicio,
        "Fecha final": fecha_final,
        "Fuente": fuente,
        "Tipo de fuente": tipo_fuente,
        "Hallazgo": hallazgo,
        "URL": url,
        "Imagen": imagen_url,
        "Confiabilidad": confiabilidad,
        "Riesgo": riesgo,
        "Estado": estado
    })
    st.success("Hallazgo agregado correctamente.")

st.header("3. Resumen del análisis")

df = pd.DataFrame(st.session_state.hallazgos)

if df.empty:
    st.info("Aún no hay hallazgos registrados.")
else:
    total = len(df)
    riesgo_promedio = round(df["Riesgo"].mean(), 2)
    confiabilidad_promedio = round(df["Confiabilidad"].mean(), 2)
    verificadas = len(df[df["Estado"] == "Verificado"])

    col1, col2 = st.columns(2)
    col1.metric("Hallazgos", total)
    col2.metric("Verificados", verificadas)

    col3, col4 = st.columns(2)
    col3.metric("Riesgo promedio", f"{riesgo_promedio}/5")
    col4.metric("Confiabilidad", f"{confiabilidad_promedio}/5")

    if riesgo_promedio <= 2:
        nivel_riesgo = "Bajo"
    elif riesgo_promedio <= 3.5:
        nivel_riesgo = "Medio"
    else:
        nivel_riesgo = "Alto"

    st.subheader("Ficha resumida")
    st.write(f"**Nombre:** {nombre}")
    st.write(f"**Ciudad:** {ciudad}")
    st.write(f"**Institución:** {institucion}")
    st.write(f"**Cargo:** {cargo}")
    st.write(f"**Nivel preliminar de riesgo:** {nivel_riesgo}")

    st.subheader("Resumen narrativo")
    st.write(
        f"El análisis preliminar registra {total} hallazgo(s) público(s) asociados al perfil consultado. "
        f"De estos, {verificadas} se encuentran marcados como verificados. "
        f"El nivel de riesgo jurídico-reputacional preliminar es {nivel_riesgo}. "
        f"Este resultado no constituye determinación de responsabilidad penal, civil, administrativa ni disciplinaria."
    )

    st.subheader("Tabla de hallazgos")
    st.dataframe(df, use_container_width=True)

    st.subheader("Galería de imágenes públicas")
    imagenes = df["Imagen"].dropna()
    imagenes = imagenes[imagenes.astype(str).str.startswith("http")]

    if len(imagenes) == 0:
        st.write("No hay imágenes públicas registradas.")
    else:
        for img in imagenes:
            st.image(img, use_container_width=True)

    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button(
        "Descargar análisis en CSV",
        data=csv,
        file_name="analisis_perfil_publico.csv",
        mime="text/csv"
    )
