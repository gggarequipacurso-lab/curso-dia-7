"""Sesión 7 · Un expediente que recuerda y que se para a preguntar.

No llama a ninguna API: funciona sin .env y sin internet.
Ejecutar con:  python expediente.py

Palabras de hoy: la «foto» es un checkpoint, el «número de expediente» es el
thread_id y la «parada» es interrupt.
"""
import operator
from typing import Annotated, TypedDict

from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt


def numero(texto):
    """El número de expediente, en el formato que espera LangGraph."""
    return {"configurable": {"thread_id": texto}}


# ------------------------------------------------------------------ 1. Recordar
#   START ──► contar ──► END      (y una foto después de cada caja)
class Expediente(TypedDict):
    documentos: Annotated[list, operator.add]   # esta casilla acumula
    total: int


def contar(estado: Expediente) -> dict:
    return {"total": len(estado["documentos"])}


e = StateGraph(Expediente)
e.add_node("contar", contar)
e.add_edge(START, "contar")
e.add_edge("contar", END)
contador = e.compile(checkpointer=InMemorySaver())   # con quien hace las fotos


# ------------------------------------------------------------------ 2. Pararse a preguntar
#   START ──► preparar ──► decidir (se para) ──► END
class Revision(TypedDict):
    documento: str
    pregunta: str
    aprobado: bool


def preparar(estado: Revision) -> dict:
    return {"pregunta": "¿Apruebo: " + estado["documento"] + "?"}


def decidir(estado: Revision) -> dict:
    respuesta = interrupt(estado["pregunta"])   # aquí se para; después entrega la respuesta
    return {"aprobado": respuesta == "si"}


r = StateGraph(Revision)
r.add_node("preparar", preparar)
r.add_node("decidir", decidir)
r.add_edge(START, "preparar")
r.add_edge("preparar", "decidir")
r.add_edge("decidir", END)
casos = r.compile(checkpointer=InMemorySaver())


# ------------------------------------------------------------------ Ejecutar
if __name__ == "__main__":
    print("1 · El expediente recuerda")
    ana, luis = numero("credito-001"), numero("credito-002")
    print("  Ana, llega el DNI:     total", contador.invoke({"documentos": ["DNI"]}, ana)["total"])
    print("  Ana, llega la boleta:  total", contador.invoke({"documentos": ["boleta"]}, ana)["total"])
    print("  Luis, llega el DNI:    total", contador.invoke({"documentos": ["DNI"]}, luis)["total"])

    print("\n2 · El expediente se para y espera")
    for respuesta in ["si", "no"]:
        caso = numero("exp-" + respuesta)
        parada = casos.invoke({"documento": "contrato"}, caso)          # empezar
        print("  Pregunta:", parada["__interrupt__"][0].value)
        print("  Espera en:", casos.get_state(caso).next)               # mirar
        final = casos.invoke(Command(resume=respuesta), caso)           # responder
        print("  Respuesta:", respuesta, "-> aprobado:", final["aprobado"])
