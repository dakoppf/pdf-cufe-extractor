# PDF CUFE Extractor

Prueba técnica para vacante de **Desarrollador Junior**.  
Consiste en crear un script en **Python** que extraiga la información del **CUFE** con la siguiente expresión regular **(\b([0-9a-fA-F]\n*){95,100}\b)** de los archivos. Almacene el resultado en una base de datos **SQLite** con la siguiente información:
    a. Nombre del archivo
    b. Numero de paginas
    c. CUFE
    d. Peso del archivo


## Tecnologías utilizadas

- Python 3.11.0
- PyPDF2 3.0.1
- SQLite


## Requisitos

- Python 3.8 o superior


## Instalación

1. Clonar o descargar el repositorio

        git clone https://github.com/dakoppf/pdf-cufe-extractor.git
        cd pdf_cufe_extractor

2. Crear y activar un entorno virtual

    ## Windows

        python -m venv venv
        venv\Scripts\activate

    ## macOS / Linux

        python3 -m venv venv
        source venv/bin/activate

3. Instalar dependencias

        pip install -r requirements.txt

4. Ejecución
    
    Colocar los archivos PDF en la carpeta:
    
    data/facturas/

5. Ejecutar el script desde la raíz del proyecto:

        python extractor.py


Al finalizar, se generará automáticamente el archivo:

database.db
Se crea una base de datos SQLite con una tabla llamada facturas que contiene los siguientes campos:

    nombre_archivo: Nombre del archivo PDF
    numero_paginas: Número total de páginas del PDF
    cufe: Código Único de Facturación Electrónica extraído
    peso_archivo: Tamaño del archivo en bytes


## Consideraciones

Si un archivo PDF no contiene un CUFE válido, el registro se guarda con el campo cufe en NULL.
