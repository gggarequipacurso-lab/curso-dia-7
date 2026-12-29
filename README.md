# Día 7 · Persistencia, streaming y primeras herramientas

Programa **Desarrollo de Agentes de IA y Automatización Inteligente** · Caja Arequipa

Hoy el grafo aprende a recordar y a pararse para que decida una persona, y el modelo aprende a pedir funciones nuestras.

## ¿Qué parte uso?

| Si quieres… | Usa | ¿Hace falta? |
|---|---|---|
| **Seguir la clase y hacer los ejercicios** | [`cuaderno/`](cuaderno/) | **Sí, empieza aquí** |
| Ver los programas completos, en la terminal | [`practica/`](practica/) | No, es para ampliar |
| Saber qué documentos usa el grafo del banco | [`datos/`](datos/) | Ya está lista: no hay que tocarla |

Cada carpeta tiene su `README.md`: para qué sirve, los pasos, qué deberías ver y qué hacer si falla.

## Las palabras de hoy

| En clase decimos | Nombre técnico | Qué es |
|---|---|---|
| Una foto | Checkpoint | Cómo estaba la carpeta después de cada caja |
| El número de expediente | `thread_id` | Dice de qué caso es cada foto |
| La parada | `interrupt` | Una caja se detiene y pregunta a una persona |
| Responder | `Command(resume=…)` | La respuesta de esa persona, con el mismo número |
| Una herramienta | `@tool` | Una función que el modelo pide y tu programa ejecuta |

```text
 START ──► preparar ──► decidir ──► END
                         │   ▲
         «¿Lo apruebo?»  │   │  "si" o "no"
                         ▼   │
                      Una persona
```

## Qué hay en este repositorio

| Archivo | Qué es |
|---|---|
| `cuaderno/codigo_sesion07.ipynb` | El código de las diapositivas, listo para ejecutar, y los laboratorios con celdas para resolverlos |
| `cuaderno/soluciones_sesion07.ipynb` | El mismo cuaderno con los ejercicios resueltos. Míralo después de intentarlo |
| `practica/expediente.py` | Para ampliar: un expediente que recuerda y se para a preguntar, sin modelo. Funciona sin `.env` |
| `practica/preguntame.py` | Para probar la parada: el grafo te pregunta y respondes por teclado. Sin modelo; con `banco`, usa el del banco |
| `practica/herramientas.py` | Para ampliar: tres herramientas pequeñas, probadas una a una, sin modelo |
| `practica/grafo_aprobacion.py` | Para ampliar: el grafo del banco se para en los reclamos |
| `practica/agente_herramientas.py` | Para ampliar: un agente que elige y usa las herramientas |
| `practica/grafo_banco.py` | El grafo de la sesión 6, que usa `grafo_aprobacion.py` |
| `practica/buscador.py` | La búsqueda por significado de la sesión 6 |
| `practica/finanzas.py` | El módulo de la sesión 1 |
| `datos/corpus/` | Los cuatro documentos de la entidad |
| `.env.example` | Las variables que necesita tu `.env`, sin valores |
| `requirements_ejemplo.txt` | Todas las librerías usadas hasta hoy, con versiones fijadas |

> Este repositorio es de consulta. Tu trabajo lo haces en **tu propia carpeta**, la que creaste el día 1.

## Antes de empezar (Windows)

**1 · Descarga el material.** En esta página: **Code > Download ZIP**. Descomprímelo dentro de `C:\cursos\curso-agentes`.

**2 · Activa tu entorno**
```
cd C:\cursos\curso-agentes
code .
.venv\Scripts\Activate.ps1
```

**3 · Revisa tu `.env`.** Es el de la sesión 4. Compáralo con `.env.example` por si falta alguna variable. La primera celda del cuaderno debe decir `Entorno listo`.

### Errores típicos
| Síntoma | Arreglo |
|---|---|
| `KeyError: 'documento'` al responder | Has respondido en otro número de expediente: usa el mismo `thread_id` de la primera llamada |
| Sale `False` y habías dicho que sí | Se escribe `si`, en minúsculas y sin tilde |
| `Function must have a docstring` | Falta la descripción de la herramienta, entre comillas triples |
| Avisos largos: «Deserializing…» o «Pydantic serializer warnings» | Son informativos: el resultado es correcto |
| `ModuleNotFoundError` de una librería | Kernel equivocado (*Select Kernel* > **Curso agentes (.venv)**) o instalada sin el `.venv` activado |
| VS Code pide instalar `ipykernel` en «Python 3.1x» (*Running cells with … requires the ipykernel package*) | No instales nada: está usando otro Python. Pulsa el nombre del kernel (arriba a la derecha) > *Select Another Kernel* > *Jupyter Kernel* > **Curso agentes (.venv)** (o *Python Environments* > `.venv`) |

## Laboratorio 1 (20 min): el grafo se para y sigue
**Objetivo:** Ser la persona que decide: parar un expediente, responder que sí y responder que no

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Un expediente que se queda esperando (4 min)
2. **Cambia un valor:** Abre otro expediente (4 min)
3. **Completa los huecos:** Responde que sí (5 min)
4. **Completa los huecos:** Responde en el expediente correcto (5 min, para casa)
5. **Escríbelo tú:** Ahora responde que no (6 min)
6. **Reto opcional:** Recorre el álbum de fotos (6 min)

**Entrega:** Tu cuaderno con un expediente aprobado y otro rechazado, y commit local. Es el entregable del bloque 3.

## Laboratorio 2 (25 min): tus primeras herramientas
**Objetivo:** Probar una herramienta, completarla y escribir una línea de otra

Se hace en el cuaderno, con ejercicios cortos que van de menos a más. Cada uno tiene su comprobación: dice ✔ o te da una pista.

1. **Ejecuta y mira:** Una herramienta por fuera (4 min)
2. **Cambia un valor:** Pregunta por otra ciudad (3 min)
3. **Completa los huecos:** Escribe la descripción (4 min)
4. **Completa los huecos:** Comprueba el monto (5 min)
5. **Escríbelo tú:** Escribe tu primera herramienta (5 min)
6. **Escríbelo tú:** Que el modelo elija la herramienta (4 min)
7. **Reto opcional:** Haz tú lo que pide el modelo (6 min)

**Entrega:** Tu cuaderno con los seis ejercicios marcados con ✔ y commit local.

## Para ampliar: los programas completos
No hacen falta para seguir la sesión: son versiones más largas, para quien quiera ver cómo queda todo junto.
Con el `.venv` activado, desde la carpeta de este repositorio:
```
cd practica
python expediente.py
python preguntame.py
python herramientas.py
python grafo_aprobacion.py
python agente_herramientas.py
```

Todos los datos del curso son sintéticos.
