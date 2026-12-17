"""Sesión 6 · El grafo del banco: atiende una solicitud de principio a fin.

                                     ┌─ "reintentar" ─┐
                                     ▼                │
START ► clasificar ► consultar ► redactar ► revisar ► ◇ ─────── "fin" ───────► END
                                                      │                         ▲
                                                      └─ "escalar" ─► escalar ──┘

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python grafo_banco.py
"""
import os
import re
from typing import Literal, TypedDict

from dotenv import find_dotenv, load_dotenv
from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, START, END
from pydantic import BaseModel, Field

from buscador import buscar_vector

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])
MAX_INTENTOS = 3


# ------------------------------------------------ 1. El formulario que rellena el modelo
class Solicitud(BaseModel):
    """Solicitud de un cliente, clasificada."""
    tipo: Literal["consulta", "reclamo", "tramite", "otro"]
    producto: Literal["ahorro", "credito", "tarjeta", "cts", "otro"]
    urgente: bool = Field(description="Pide solución inmediata")


extractor = llm.with_structured_output(Solicitud)

# ------------------------------------------------ 2. La cadena que redacta con los documentos
prompt_rag = ChatPromptTemplate.from_messages([
    ("system", "Responde SOLO con el contexto. Indica la fuente de cada dato entre corchetes, "
               "tal como aparece. Si no está, di que no lo sabes."),
    ("human", "Contexto:\n{contexto}\n\nPregunta: {pregunta}"),
])
cadena_rag = prompt_rag | llm | StrOutputParser()


# ------------------------------------------------ 3. La carpeta que pasa de caja en caja
class Estado(TypedDict):
    solicitud: str                    # lo que escribe el cliente
    clasificacion: Solicitud | None   # el formulario relleno
    contexto: str                     # los trozos encontrados
    respuesta: str                    # el texto para el cliente
    aprobada: bool                    # ¿pasó la revisión?
    intentos: int                     # cuántas veces se redactó


# ------------------------------------------------ 4. Las cajas: cada una devuelve lo que apunta
def clasificar(estado: Estado) -> dict:
    formulario = extractor.invoke(estado["solicitud"])
    return {"clasificacion": formulario}


def consultar(estado: Estado) -> dict:
    contexto = ""
    for ficha in buscar_vector(estado["solicitud"], top=3):
        contexto += f"[{ficha['fuente']}] {ficha['contenido']}\n\n"
    return {"contexto": contexto}


def redactar(estado: Estado) -> dict:
    respuesta = cadena_rag.invoke({"contexto": estado["contexto"],
                                   "pregunta": estado["solicitud"]})
    return {"respuesta": respuesta}


def revisar(estado: Estado) -> dict:
    """Dos comprobaciones con código, sin modelo. En clase vimos la primera."""
    cita = "[" in estado["respuesta"]                                  # ¿dice la fuente?
    hay_dni = re.search(r"\b\d{8}\b", estado["respuesta"]) is not None   # ¿ocho cifras seguidas?
    return {"aprobada": cita and not hay_dni,
            "intentos": estado["intentos"] + 1}


def escalar(estado: Estado) -> dict:
    return {"respuesta": "Tu caso pasa a un asesor."}


# ------------------------------------------------ 5. El rombo: contesta una palabra
def tras_revisar(estado: Estado) -> str:
    if estado["aprobada"]:
        return "fin"
    if estado["intentos"] >= MAX_INTENTOS:
        return "escalar"
    return "reintentar"


# ------------------------------------------------ 6. Montar: hoja, cajas, flechas y revisar
g = StateGraph(Estado)
g.add_node("clasificar", clasificar)
g.add_node("consultar", consultar)
g.add_node("redactar", redactar)
g.add_node("revisar", revisar)
g.add_node("escalar", escalar)

g.add_edge(START, "clasificar")
g.add_edge("clasificar", "consultar")
g.add_edge("consultar", "redactar")
g.add_edge("redactar", "revisar")
g.add_conditional_edges("revisar", tras_revisar,
                        {"fin": END, "reintentar": "redactar", "escalar": "escalar"})
g.add_edge("escalar", END)
app = g.compile()


# ------------------------------------------------ 7. Ejecutar y ver por dónde pasa
if __name__ == "__main__":
    preguntas = ["¿Cuánto cuesta el duplicado de tarjeta?",
                 "¿Puedo adelantar cuotas de mi crédito?"]
    for pregunta in preguntas:
        print("\nPREGUNTA:", pregunta)
        for paso in app.stream({"solicitud": pregunta, "intentos": 0},
                               {"recursion_limit": 15}, stream_mode="updates"):
            for caja, cambios in paso.items():
                print("  pasa por:", caja)
                if "respuesta" in cambios:
                    respuesta = cambios["respuesta"]     # nos quedamos con la última
        print("RESPUESTA:", respuesta)
