from langchain_community.document_loaders import PyPDFLoader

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


paginas = requestFile()
if paginas:
    readFile(paginas)

