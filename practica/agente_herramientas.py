"""Sesión 7 · Un agente: un modelo, unas herramientas y un ciclo.

                       no
  START ► modelo ► ◇ ──────► END
            ▲      │ ¿pide una herramienta? sí
            └─── tools

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python agente_herramientas.py
"""
import os

from dotenv import find_dotenv, load_dotenv
from langchain.chat_models import init_chat_model
from langgraph.graph import MessagesState, StateGraph, START
from langgraph.prebuilt import ToolNode, tools_condition

from herramientas import herramientas

load_dotenv(find_dotenv(usecwd=True), override=True)
llm = init_chat_model(os.environ["LLM_MODEL"])
llm_h = llm.bind_tools(herramientas)          # el modelo ya conoce las fichas


def modelo(estado: MessagesState) -> dict:
    """Llama al modelo con toda la conversación; contesta o pide una herramienta."""
    return {"messages": [llm_h.invoke(estado["messages"])]}


a = StateGraph(MessagesState)
a.add_node("modelo", modelo)
a.add_node("tools", ToolNode(herramientas))   # la caja que ejecuta lo pedido
a.add_edge(START, "modelo")
a.add_conditional_edges("modelo", tools_condition)   # ¿ha pedido algo?
a.add_edge("tools", "modelo")                 # la vuelta
agente = a.compile()

if __name__ == "__main__":
    preguntas = ["¿Qué agencias hay en Tacna?",
                 "¿Cuánto pagaría al mes por S/ 8000 a 12 meses al 28 %?",
                 "¿Agencias en Arequipa? ¿Y el saldo de la cuenta AH-1001?"]
    for pregunta in preguntas:
        print("\nPERSONA:", pregunta)
        r = agente.invoke({"messages": [("user", pregunta)]}, {"recursion_limit": 10})
        for m in r["messages"]:
            if m.type == "tool":              # lo que ha hecho nuestro programa
                print("  herramienta:", m.name, "->", m.content)
        print("AGENTE:", r["messages"][-1].content)
