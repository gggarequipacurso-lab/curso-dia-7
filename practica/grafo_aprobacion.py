"""Sesión 7 · El grafo del banco se para en los reclamos y pregunta a un gestor.

Las cajas de la sesión 6 vienen de grafo_banco.py. Aquí se añade una, aprobar:

  ... ► revisar ► ◇ ¿es un reclamo? ── no ──► como en la sesión 6
                  │ sí
                  ▼
               aprobar (se para) ── "si" ──► END
                  │ "no"
                  ▼
               escalar ──► END

Llama al modelo: necesita el .env de la sesión 4.
Ejecutar con:  python grafo_aprobacion.py
"""
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.graph import StateGraph, START, END
from langgraph.types import Command, interrupt

from grafo_banco import Estado, clasificar, consultar, escalar, redactar, revisar, tras_revisar


# ------------------------------------------------ 1. La caja que se para
def aprobar(estado: Estado) -> dict:
    """Enseña el borrador a una persona y espera su decisión."""
    decision = interrupt("¿Envío esto? " + estado["respuesta"])
    return {"aprobada": decision == "si"}


# ------------------------------------------------ 2. Los dos rombos
def ruta_reclamo(estado: Estado) -> str:
    """Un reclamo lo mira siempre una persona, salga como salga la respuesta."""
    if estado["clasificacion"].tipo == "reclamo":
        return "aprobar"
    return tras_revisar(estado)      # lo demás, como en la sesión 6


def ruta_gestor(estado: Estado) -> str:
    if estado["aprobada"]:
        return "fin"
    return "escalar"                 # un «no» nunca deja al cliente sin respuesta


# ------------------------------------------------ 3. Montar
g = StateGraph(Estado)
g.add_node("clasificar", clasificar)
g.add_node("consultar", consultar)
g.add_node("redactar", redactar)
g.add_node("revisar", revisar)
g.add_node("escalar", escalar)
g.add_node("aprobar", aprobar)       # la nueva

g.add_edge(START, "clasificar")
g.add_edge("clasificar", "consultar")
g.add_edge("consultar", "redactar")
g.add_edge("redactar", "revisar")
g.add_conditional_edges("revisar", ruta_reclamo,
                        {"aprobar": "aprobar", "fin": END, "reintentar": "redactar", "escalar": "escalar"})
g.add_conditional_edges("aprobar", ruta_gestor, {"fin": END, "escalar": "escalar"})
g.add_edge("escalar", END)
app = g.compile(checkpointer=InMemorySaver())


# ------------------------------------------------ 4. Una consulta y un reclamo
if __name__ == "__main__":
    mensajes = {"consulta-1": "¿Cuánto cuesta el duplicado de tarjeta?",
                "reclamo-107": "Me cobraron dos veces la cuota de mi crédito"}
    for codigo, mensaje in mensajes.items():
        cfg = {"configurable": {"thread_id": codigo}, "recursion_limit": 15}
        print("\nCLIENTE:", mensaje)
        r = app.invoke({"solicitud": mensaje, "intentos": 0}, cfg)
        if app.get_state(cfg).next == ("aprobar",):              # ¿está esperando a alguien?
            print("EL GRAFO SE PARA:", r["__interrupt__"][0].value)
            print("EL GESTOR DICE: no")
            r = app.invoke(Command(resume="no"), cfg)
        print("RESPUESTA:", r["respuesta"])
