import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from fpdf import FPDF


context_prompt = "You're an expert in recruiting. Summarize the next CV standing out key skills, experience and education"

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")
print(f"¿La API Key se ha cargado?: {api_key is not None}")

def requestFile():
    # Creamos una variable para almacenar el nombre del archivo, con input le pedimos al usuario el nombre del archivo
    file = input("Please, enter the file name to read (example: 'CV.pdf')")

    # Comprobar si el archivo introducido por el usuario contiene la extensión
    if not file.endswith(".pdf"):
        file = file + ".pdf"

    try:
        # Creamos el objeto cargador apuntando al archivo
        loader = PyPDFLoader(file)

        # Ejecutamos lo cargado en el loader
        paginas = loader.load()

        print("File correctly loaded!")
        return paginas
    except:
        print("There was an error trying to load the file. Make sure that it exists!")
        return None

def readFile(paginas):
    full_text = ""
    for pagina in paginas:
        full_text += pagina.page_content + "\n"

    print(f"{len(full_text)} characters have been extracted from the pdf")
    
    return full_text

def summarize_cv(text):
    # Definimos el modelo
    llm = ChatOpenAI(model = "gpt-4o-mini", temperature = 0)

    # Le insertamos el prompt a ejecutar
    prompt = ChatPromptTemplate.from_messages([
        ("system", context_prompt),
        ("user", "{input}")
    ])

    # Cadena de ejecución (Chain)
    chain = prompt | llm | StrOutputParser()

    return chain.invoke({"input": text})

def create_pdf(text_content, filename = "CV_Summary.pdf"):
    # Creamos el objeto PDF
    pdf = FPDF()

    # Añadimos una página
    pdf.add_page()

    # Configuración de fuente para el archivo
    pdf.set_font("Arial", "B", 16)
    pdf.cell(40, 10, "Resumen del CV")
    pdf.ln(10)

    # Cambiar a fuente normal para el cuerpo del texto
    pdf.set_font("Arial", size = 12)

    # Usamos multi_cell para que el texto largo se adapte al largo de la página
    pdf.multi_cell(0, 10, text_content)

    # Guardamos el archivo
    pdf.output(filename)
    print(f"PDF generado con éxito:: {filename}")

paginas = requestFile()
if paginas:
    text_content = readFile(paginas)
    text_content = summarize_cv(text_content)
    create_pdf(text_content)
else: 
    print("Execution stopped cause the file could not be read")
