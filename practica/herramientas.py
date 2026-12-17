"""Sesión 7 · Tres herramientas pequeñas, con datos inventados.

No llama a ninguna API. Ejecutar con:  python herramientas.py
Cada herramienta tiene tres partes: la etiqueta @tool, la descripción (lo único que
lee el modelo) y lo que hace por dentro (el modelo no lo ve).
"""
from langchain_core.tools import tool

from finanzas import calcular_cuota      # la función de la sesión 1

# Datos inventados
AGENCIAS = {"arequipa": "Cercado, Cayma y Yanahuara", "cusco": "El Sol", "tacna": "Centro"}
CUENTAS = {"AH-1001": 2450.30, "AH-1002": 180.00}


@tool
def buscar_agencia(ciudad: str) -> str:
    """Agencias de la Caja en una ciudad."""
    clave = ciudad.lower()
    if clave not in AGENCIAS:
        return "ERROR: no hay agencias en " + ciudad
    return AGENCIAS[clave]


@tool
def consultar_saldo(cuenta: str) -> str:
    """Saldo en soles de una cuenta de ahorro. El número tiene la forma AH-1001."""
    if cuenta not in CUENTAS:
        return "ERROR: no existe la cuenta " + cuenta
    return f"Saldo: S/ {CUENTAS[cuenta]:,.2f}"


@tool
def simular_cuota(monto: float, tea: float, plazo: int) -> str:
    """Cuota mensual de un crédito, en soles.
    monto en soles, de 500 a 50000.
    tea en tanto por uno: 28 % es 0.28.
    plazo en meses, de 6 a 48."""
    # Los datos los escribe el modelo: se comprueban antes de calcular
    if monto < 500 or monto > 50000:
        return "ERROR: el monto va de S/ 500 a S/ 50,000."
    if tea <= 0 or tea >= 5:
        return "ERROR: la tea va en tanto por uno: 28 % es 0.28."
    if plazo < 6 or plazo > 48:
        return "ERROR: el plazo va de 6 a 48 meses."
    cuota = calcular_cuota(monto, tea, plazo)
    return f"Cuota: S/ {cuota:,.2f}"


herramientas = [buscar_agencia, consultar_saldo, simular_cuota]

if __name__ == "__main__":
    print("Agencias en Cusco: ", buscar_agencia.invoke({"ciudad": "Cusco"}))
    print("Agencias en Lima:  ", buscar_agencia.invoke({"ciudad": "Lima"}))
    print("Saldo de AH-1001:  ", consultar_saldo.invoke({"cuenta": "AH-1001"}))
    print("8000, 28 %, 12 m:  ", simular_cuota.invoke({"monto": 8000, "tea": 0.28, "plazo": 12}))
    print("Con la tea en 28:  ", simular_cuota.invoke({"monto": 8000, "tea": 28, "plazo": 12}))
    print("Con 90 meses:      ", simular_cuota.invoke({"monto": 8000, "tea": 0.28, "plazo": 90}))
