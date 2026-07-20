import streamlit as st
from pathlib import Path

from utils.ia_evaluador import evaluar_resolucion
from datetime import datetime
import json

st.set_page_config(
    page_title="CyberLaw Case Analyzer",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded"
)
if "resultado" not in st.session_state:
    st.session_state.resultado = None

st.markdown("""
<style>

.main{
    background:#F5F7FA;
}

h1,h2,h3{
    color:#143D59;
}

.card{
    background:white;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 4px 15px rgba(0,0,0,0.08);
    margin-bottom:20px;
}

.titulo{
    font-size:42px;
    font-weight:bold;
    color:#0B3C5D;
}

.subtitulo{
    font-size:22px;
    color:#4F5D75;
}

.section{
    background:white;
    padding:25px;
    border-radius:15px;
    box-shadow:0px 5px 12px rgba(0,0,0,.08);
    margin-top:20px;
}

hr{
    margin-top:30px;
    margin-bottom:30px;
}

.stButton>button{
    background:#0B3C5D;
    color:white;
    border-radius:10px;
    border:none;
    height:50px;
    font-size:17px;
    width:100%;
}

.stButton>button:hover{
    background:#145DA0;
    color:white;
}

.info{
    background:#EAF4FC;
    padding:15px;
    border-radius:10px;
    border-left:6px solid #145DA0;
}

.success{
    background:#EEF8F2;
    padding:15px;
    border-radius:10px;
    border-left:6px solid green;
}

.warning{
    background:#FFF8E7;
    padding:15px;
    border-radius:10px;
    border-left:6px solid orange;
}

</style>
""", unsafe_allow_html=True)

st.markdown(
"""
<div class="card">

<div class="titulo">

⚖️ CyberLaw Case Analyzer

</div>

<div class="subtitulo">

Evaluación inteligente de casos de delitos informáticos

</div>

<br>

La plataforma permite analizar casos reales relacionados con amenazas digitales aplicando conceptos jurídicos e informáticos.

</div>
""",
unsafe_allow_html=True
)

st.divider()

st.header("📖 Contexto del caso")

st.markdown("""
<div class="section">

<h3>Antecedentes</h3>

En julio de 2011 se denunció el desvío ilícito de dinero perteneciente a funcionarios del Consejo de Participación Ciudadana y Control Social (CPCCS).

<hr>

<h3>Hechos relevantes</h3>

<ul>

<li>47 funcionarios resultaron afectados.</li>

<li>Se comprometieron cuentas bancarias.</li>

<li>Participaron diversas instituciones financieras ecuatorianas.</li>

<li>Se detectó el uso de sitios web fraudulentos.</li>

<li>También existieron indicios de clonación de tarjetas.</li>

</ul>

<hr>

<h3>Amenazas identificadas</h3>

<ul>

<li>Phishing</li>

<li>Skimming</li>

<li>Robo de credenciales</li>

<li>Acceso no autorizado</li>

<li>Fraude financiero</li>

</ul>

<hr>

<h3>Marco Jurídico</h3>

<ul>

<li>COIP</li>

<li>Delitos informáticos</li>

<li>Acceso no autorizado</li>

<li>Protección de información</li>

<li>Responsabilidad penal</li>

</ul>

</div>
""",
unsafe_allow_html=True)

st.header("📥 Material de referencia")

pdf_path = Path("resources/caso_universidad_cuenca.pdf")

st.info(
"""
Antes de responder el caso se recomienda revisar el documento académico completo.
"""
)

if pdf_path.exists():

    with open(pdf_path,"rb") as file:

        st.download_button(

            "📥 Descargar documento completo del caso",

            file,

            file_name="caso_universidad_cuenca.pdf",

            mime="application/pdf"

        )

else:

    st.error("No se encontró el documento PDF.")


st.header("✍️ Resolución del estudiante")

amenaza = st.text_area(
"1️⃣ Identificación de la amenaza informática",
height=120
)

tipo = st.selectbox(

"2️⃣ Tipo principal del ataque",

[
"Spam",
"Scam",
"Spim",
"Phishing"
]

)


procedimiento = st.text_area(

"3️⃣ Describa el procedimiento del ataque",

height=180

)

afectados = st.text_area(

"4️⃣ Identifique los afectados",

height=120

)



evidencias = st.text_area(

"5️⃣ Evidencias digitales necesarias",

height=180

)

juridico = st.text_area(

"6️⃣ Análisis jurídico aplicable en Ecuador",

height=200

)

solucion = st.text_area(

"7️⃣ Propuesta de solución (técnica, legal y preventiva)",

height=220

)

st.subheader("📎 Evidencias opcionales")

archivos = st.file_uploader(

"Adjunte documentos que sustenten su resolución",

accept_multiple_files=True,

type=[

"pdf",

"docx",

"txt",

"png",

"jpg",

"jpeg"

]

)

if archivos:

    st.success("Archivos cargados correctamente.")

    for archivo in archivos:

        st.write("📄", archivo.name)

st.divider()

st.header("📋 Resumen de la resolución")


st.markdown(f"""

**Amenaza identificada**

{amenaza}

---

**Tipo de ataque**

{tipo}

---

**Procedimiento**

{procedimiento}

---

**Afectados**

{afectados}

---

**Evidencias**

{evidencias}

---

**Marco jurídico**

{juridico}

---

**Propuesta de solución**

{solucion}

""")

st.divider()

if st.button("🤖 Evaluar resolución con IA"):

    if amenaza.strip() == "":
        st.error("Debe ingresar la identificación de la amenaza.")
        st.stop()

    with st.spinner("🤖 Analizando la resolución con Inteligencia Artificial..."):

        st.session_state.resultado = evaluar_resolucion(

            amenaza,
            tipo,
            procedimiento,
            afectados,
            evidencias,
            juridico,
            solucion,
            archivos

        )

    st.success("Evaluación finalizada correctamente.")

    st.divider()

st.header("🏆 Resultado de la evaluación")


if st.session_state.resultado:


    resultado = st.session_state.resultado


    st.metric(
        label="Nota Final",
        value=f"{resultado['nota']} /100"
    )


    st.subheader("Nivel obtenido")

    nivel = resultado["nivel"]


    if nivel == "Excelente":

        st.success(f"🏅 {nivel}")


    elif nivel == "Bueno":

        st.info(f"🥈 {nivel}")


    elif nivel == "Regular":

        st.warning(f"🥉 {nivel}")


    else:

        st.error(f"⚠️ {nivel}")



    st.subheader("💪 Fortalezas")


    for fortaleza in resultado["fortalezas"]:

        st.success(fortaleza)



    st.subheader("⚠ Aspectos por mejorar")


    for error in resultado["errores"]:

        st.warning(error)



    st.subheader("📚 Recomendaciones")


    for recomendacion in resultado["recomendaciones"]:

        st.info(recomendacion)



    st.subheader("📝 Retroalimentación final")


    st.write(resultado["retroalimentacion"])



else:


    st.info(
        "🤖 Aún no existe una evaluación. Presiona 'Evaluar resolución con IA'."
    )


if st.session_state.resultado:


    resultado = st.session_state.resultado


    informe = f"""
CyberLaw Case Analyzer

Fecha:
{datetime.now()}


NOTA FINAL:
{resultado["nota"]}/100


NIVEL:
{resultado["nivel"]}


FORTALEZAS:

{chr(10).join(resultado["fortalezas"])}


ASPECTOS POR MEJORAR:

{chr(10).join(resultado["errores"])}


RECOMENDACIONES:

{chr(10).join(resultado["recomendaciones"])}


RETROALIMENTACIÓN:

{resultado["retroalimentacion"]}

"""


    st.download_button(

        "📄 Descargar informe",

        informe,

        file_name="evaluacion_cyberlaw.txt",

        mime="text/plain"

    )
    