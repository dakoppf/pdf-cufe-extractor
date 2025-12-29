import os
import re
import sqlite3
from PyPDF2 import PdfReader

PDF_FOLDER = "data/facturas"

DB_NAME = "database.db"

CUFE_REGEX = re.compile(r"\b([0-9a-fA-F]\n*){95,100}\b")

def init_db():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS facturas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre_archivo TEXT,
            numero_paginas INTEGER,
            cufe TEXT,
            peso_archivo INTEGER
        )
    """)
    conn.commit()
    conn.close()


def extract_cufe(text):
    match = CUFE_REGEX.search(text)
    return match.group(0).replace("\n", "") if match else None


def process_pdfs():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    for file in os.listdir(PDF_FOLDER):
        if not file.lower().endswith(".pdf"):
            continue

        file_path = os.path.join(PDF_FOLDER, file)

        reader = PdfReader(file_path)
        numero_paginas = len(reader.pages)

        texto_completo = ""
        for page in reader.pages:
            texto_completo += page.extract_text() or ""

        cufe = extract_cufe(texto_completo)
        peso_archivo = os.path.getsize(file_path)

        cursor.execute(
            "DELETE FROM facturas WHERE nombre_archivo = ?",
            (file,)
        )

        cursor.execute("""
            INSERT INTO facturas (nombre_archivo, numero_paginas, cufe, peso_archivo)
            VALUES (?, ?, ?, ?)
        """, (file, numero_paginas, cufe, peso_archivo))

    conn.commit()
    conn.close()


def print_results():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    print("\nResultados almacenados en la base de datos:\n")

    for row in cursor.execute("""
        SELECT nombre_archivo, numero_paginas, cufe, peso_archivo
        FROM facturas
    """):
        print(f"Archivo: {row[0]}")
        print(f"Páginas: {row[1]}")
        print(f"CUFE: {row[2]}")
        print(f"Peso (bytes): {row[3]}")
        print("-" * 50)

    conn.close()


if __name__ == "__main__":
    init_db()
    process_pdfs()
    print_results()
    print("Procesamiento finalizado.")