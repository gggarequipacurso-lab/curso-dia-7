"""Sesión 6 · El buscador: encuentra las secciones más parecidas a una pregunta.

Es la búsqueda por significado de la sesión 5, en versión corta y sin Chroma.
No se ejecuta solo: lo usa grafo_banco.py.
"""
import os
from pathlib import Path

import numpy as np
from dotenv import find_dotenv, load_dotenv
from openai import OpenAI

load_dotenv(find_dotenv(usecwd=True), override=True)
CORPUS = Path(__file__).resolve().parents[1] / "datos" / "corpus"   # los cuatro documentos
client = OpenAI()


def vectorizar(textos):
    """Un vector por texto. Se ajustan a largo 1 para poder compararlos multiplicando."""
    r = client.embeddings.create(model=os.environ["EMBEDDINGS_DEPLOYMENT"], input=textos)
    vectores = np.array([d.embedding for d in r.data])
    return vectores / np.linalg.norm(vectores, axis=1, keepdims=True)


def leer_secciones():
    """Corta cada documento por sus títulos (##). Cada sección es una ficha."""
    fichas = []
    for ruta in sorted(CORPUS.glob("*.md")):
        partes = ruta.read_text(encoding="utf-8").split("\n## ")
        for parte in partes[1:]:                       # la parte 0 es el título del documento
            titulo, texto = parte.split("\n", 1)       # la primera línea es el título
            fichas.append({"fuente": f"{ruta.name} §{titulo.strip()}", "contenido": texto.strip()})
    return fichas


SECCIONES = leer_secciones()
VECTORES = vectorizar([f["fuente"] + "\n" + f["contenido"] for f in SECCIONES])   # una sola vez


def buscar_vector(pregunta, top=3):
    """Las «top» secciones más parecidas a la pregunta, de más a menos."""
    similitudes = VECTORES @ vectorizar([pregunta])[0]   # un número por sección: cuánto se parece
    orden = np.argsort(-similitudes)                     # posiciones, de mayor a menor parecido
    return [SECCIONES[i] for i in orden[:top]]
