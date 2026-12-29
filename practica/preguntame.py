"""Sesión 7 · El grafo se para y TÚ respondes por teclado.

Ejecutar con:  python preguntame.py          el expediente pequeño, sin modelo ni .env
               python preguntame.py banco    el grafo del banco, con el modelo

Usa los grafos de expediente.py y grafo_aprobacion.py, sin cambiarles nada.
"""
import sys

from langgraph.types import Command


def atender(grafo, entrada, codigo):
    """Empieza un caso y, si el grafo se para, te pregunta y sigue con tu respuesta."""
    cfg = {"configurable": {"thread_id": codigo}, "recursion_limit": 15}

    # 1. Primera llamada: empieza. Si llega a un interrupt, se para y nos devuelve la pregunta
    r = grafo.invoke(entrada, cfg)

    # 2. next dice en qué caja está esperando. Si está vacío, el caso ha terminado
    while grafo.get_state(cfg).next:
        print("\n  EL GRAFO SE HA PARADO en la caja:", grafo.get_state(cfg).next[0])
        print("  Expediente:", codigo)
        print("  PREGUNTA:", r["__interrupt__"][0].value)

        # Esto es Python normal: espera a que escribas. El grafo ya está parado y guardado
        respuesta = ""
        while respuesta not in ("si", "no"):
            respuesta = input("  Tu respuesta (si / no): ").strip().lower().replace("í", "i")

        # 3. Segunda llamada: el mismo número de expediente, con tu respuesta
        r = grafo.invoke(Command(resume=respuesta), cfg)
    return r


if __name__ == "__main__":
    if "banco" in sys.argv:
        from grafo_aprobacion import app
        cliente = input("Mensaje del cliente (Intro = me cobraron dos veces la cuota): ").strip()
        cliente = cliente or "Me cobraron dos veces la cuota de mi crédito"
        final = atender(app, {"solicitud": cliente, "intentos": 0}, "reclamo-1")
        print("\n  AL CLIENTE LE LLEGA:", final["respuesta"])
    else:
        from expediente import casos
        documento = input("¿Qué documento llega? (Intro = contrato): ").strip() or "contrato"
        final = atender(casos, {"documento": documento}, "exp-1")
        print("\n  CARPETA FINAL:", final)
