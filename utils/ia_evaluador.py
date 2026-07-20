import os
import json

from openai import OpenAI
from dotenv import load_dotenv

from PyPDF2 import PdfReader
from docx import Document
from PIL import Image


load_dotenv()


API_KEY = os.getenv("OPENROUTER_API_KEY")


if not API_KEY:

    try:
        API_KEY = st.secrets["OPENROUTER_API_KEY"]

    except Exception:
        API_KEY = None


if not API_KEY:
    raise Exception(
        "No se encontró OPENROUTER_API_KEY"
    )


client = OpenAI(
    api_key=API_KEY,
    base_url="https://openrouter.ai/api/v1"
)


def leer_pdf(pdf_file):

    texto = ""

    try:

        lector = PdfReader(pdf_file)

        for pagina in lector.pages:

            contenido = pagina.extract_text()

            if contenido:

                texto += contenido + "\n"

    except Exception as e:

        texto = f"Error leyendo PDF: {e}"

    return texto

def leer_docx(docx_file):

    texto = ""

    try:

        documento = Document(docx_file)

        for parrafo in documento.paragraphs:

            texto += parrafo.text + "\n"

    except Exception as e:

        texto = f"Error leyendo DOCX: {e}"

    return texto

def leer_txt(txt_file):

    try:

        return txt_file.read().decode("utf-8")

    except:

        return ""
    
def leer_imagen(imagen):

    try:

        img = Image.open(imagen)

        return (
            f"""
Nombre del archivo: {imagen.name}

Formato: {img.format}

Resolución: {img.size}

Modo de color: {img.mode}
"""
        )

    except Exception as e:

        return f"Error leyendo imagen: {e}"
    
def procesar_archivo(archivo):

    nombre = archivo.name.lower()

    if nombre.endswith(".pdf"):

        return leer_pdf(archivo)

    elif nombre.endswith(".docx"):

        return leer_docx(archivo)

    elif nombre.endswith(".txt"):

        return leer_txt(archivo)

    elif nombre.endswith(".png"):

        return leer_imagen(archivo)

    elif nombre.endswith(".jpg"):

        return leer_imagen(archivo)

    elif nombre.endswith(".jpeg"):

        return leer_imagen(archivo)

    return ""

def obtener_texto_archivos(lista_archivos):

    texto_total = ""

    if not lista_archivos:

        return ""

    for archivo in lista_archivos:

        texto_total += "\n"

        texto_total += "====================\n"

        texto_total += archivo.name

        texto_total += "\n====================\n"

        texto_total += procesar_archivo(archivo)

        texto_total += "\n"

    return texto_total

CASO = """
CASO:

Fraude informático ocurrido en Ecuador.

En julio de 2011 se denunció el desvío ilícito de dinero perteneciente a
47 funcionarios del Consejo de Participación Ciudadana y Control Social.

La investigación determinó el uso de páginas falsas para capturar
credenciales bancarias.

También existieron indicios de skimming.

Instituciones involucradas:

Banco Pichincha

Banco del Pacífico

Banco de Guayaquil

Banco Machala

Produbanco

Banco Amazonas

El principal delito informático identificado corresponde al PHISHING.

El estudiante debe analizar el caso utilizando los conceptos del capítulo 10
del libro de Derecho Informático de Tello.
"""

RUBRICA = """
Califique sobre 100 puntos.

1.
Identificación de amenazas
20 puntos

Debe identificar correctamente:

Spam

Scam

Spim

Phishing

El caso corresponde principalmente a PHISHING.

--------------------------------------

2.
Aplicación del capítulo 10

20 puntos

--------------------------------------

3.
Análisis jurídico ecuatoriano

25 puntos

Debe relacionar:

COIP

Delitos informáticos

Protección de datos

Responsabilidad legal

--------------------------------------

4.
Propuesta de solución

20 puntos

Debe incluir

Medidas técnicas

Medidas legales

Prevención

--------------------------------------

5.
Calidad de argumentación

15 puntos

Claridad

Coherencia

Fundamentación
"""

def construir_prompt(
    amenaza,
    tipo,
    procedimiento,
    afectados,
    evidencias,
    juridico,
    solucion,
    texto_archivos
):
    prompt = f"""
Eres un profesor universitario experto en:

- Derecho Informático
- Ciberseguridad
- Delitos Informáticos
- Legislación ecuatoriana
- COIP
- Evidencia Digital

Tu trabajo consiste en evaluar objetivamente la resolución de un estudiante.

==========================================================
CASO DE ESTUDIO
==========================================================

{CASO}

==========================================================
RÚBRICA
==========================================================

{RUBRICA}

==========================================================
RESPUESTA DEL ESTUDIANTE
==========================================================

1. Amenaza identificada

{amenaza}

----------------------------------------------------------

2. Tipo de ataque

{tipo}

----------------------------------------------------------

3. Procedimiento del ataque

{procedimiento}

----------------------------------------------------------

4. Afectados

{afectados}

----------------------------------------------------------

5. Evidencias digitales

{evidencias}

----------------------------------------------------------

6. Análisis jurídico

{juridico}

----------------------------------------------------------

7. Propuesta de solución

{solucion}

==========================================================
ARCHIVOS ADJUNTOS
==========================================================

{texto_archivos}

==========================================================
INSTRUCCIONES IMPORTANTES
==========================================================

Evalúa utilizando EXCLUSIVAMENTE la rúbrica.

El caso corresponde principalmente a PHISHING.

La nota debe estar entre 0 y 100.

No inventes información.

Devuelve únicamente un JSON válido.

No escribas texto antes.

No escribas texto después.

El formato debe ser exactamente:

{{
    "nota":95,
    "nivel":"Excelente",
    "fortalezas":[
        "...",
        "..."
    ],
    "errores":[
        "...",
        "..."
    ],
    "recomendaciones":[
        "...",
        "..."
    ],
    "retroalimentacion":"..."
}}

"""
    return prompt


def evaluar_resolucion(
    amenaza,
    tipo,
    procedimiento,
    afectados,
    evidencias,
    juridico,
    solucion,
    archivos
):
    
    texto_archivos = obtener_texto_archivos(archivos)

    prompt = construir_prompt(
        amenaza,
        tipo,
        procedimiento,
        afectados,
        evidencias,
        juridico,
        solucion,
        texto_archivos
    )

    try:

        respuesta = client.chat.completions.create(

            model="openrouter/free",

            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ],

            temperature=0.2

        )


        texto = respuesta.choices[0].message.content.strip()

        
        
        texto = texto.replace("```json", "")
        texto = texto.replace("```", "")
        texto = texto.strip()

        datos = json.loads(texto)

        resultado = {

            "nota": datos.get("nota",0),

            "nivel": datos.get("nivel","Sin evaluar"),

            "fortalezas": datos.get("fortalezas",[]),

            "errores": datos.get("errores",[]),

            "recomendaciones": datos.get("recomendaciones",[]),

            "retroalimentacion": datos.get(
                "retroalimentacion",
                ""
            )

        }

        return resultado
    
    except Exception as e:

        return {

            "nota":0,

            "nivel":"Error",

            "fortalezas":[],

            "errores":[
                str(e)
            ],

            "recomendaciones":[
                "Verifique la API de Gemini."
            ],

            "retroalimentacion":
                "No fue posible realizar la evaluación."

        }