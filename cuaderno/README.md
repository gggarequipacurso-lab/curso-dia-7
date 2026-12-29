# `cuaderno/` · La clase

**Es la parte principal del día.** Aquí sigues la explicación y haces los ejercicios.

| | |
|---|---|
| **¿La necesito?** | Sí, todos |
| **¿Dónde se ejecuta?** | En VS Code, con el kernel **Curso agentes (.venv)** |
| **¿Llama al modelo?** | El grafo del banco y los ejercicios 6 y 7 de herramientas, sí. Lo demás, no |

## Archivos
| Archivo | Para qué |
|---|---|
| `codigo_sesion07.ipynb` | **Abre este.** El código de clase, los dibujos de cada grafo, qué hace cada línea y los ejercicios |
| `soluciones_sesion07.ipynb` | Los ejercicios resueltos. Míralo solo después de intentarlo |

## Pasos
1. Abre `codigo_sesion07.ipynb`.
2. Arriba a la derecha elige el kernel **Curso agentes (.venv)**.
3. Ejecuta las celdas **en orden**, de arriba abajo, con Mayús+Intro.

Al principio tienes el **recordatorio de la sesión 6**: sus ejercicios ya resueltos y explicados. Ahí no hay que completar nada, solo ejecutar y leer.

## Cómo hacer un ejercicio
1. Lee el enunciado y mira el **dibujo**, si lo hay.
2. Sigue el **paso a paso**: dice exactamente qué tocar.
3. Cambia solo eso. Casi siempre son los tres puntos `...`, y nunca hay que escribir más de una línea.
4. Ejecuta la celda y, después, la de **comprobación** que tiene debajo.

| Sale | Significa |
|---|---|
| `✔ … correcto` | Hecho. Pasa al siguiente |
| `✘ … todavía no. Pista: …` | Sigue la pista. Mientras no lo resuelvas, es normal verlo |
| Un error largo en rojo | Suele ser que quedan los `...` sin cambiar. Lee la última línea |

Los que dicen **«para casa»** no se hacen en clase: son para practicar después.

¿Se te resiste uno? Pasa al siguiente: solo dependen de las celdas de clase.

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| `NameError: name '…' is not defined` | Falta ejecutar una celda anterior. Reinicia el kernel y ejecuta desde el principio |
| `Faltan en el .env: […]` | Añade esas variables a tu `.env` y vuelve a ejecutar la celda de preparación |
| `KeyError: 'documento'` al responder | Has respondido en otro número de expediente: usa el mismo de la primera llamada |
| Sale `False` y habías dicho que sí | Se escribe `si`, en minúsculas y sin tilde |
| `Function must have a docstring` | Falta la descripción entre comillas triples |
| Avisos largos: «Deserializing…» o «Pydantic serializer warnings» | Son informativos: el resultado es correcto |
| Error 429 | La cuota es compartida: espera un minuto y repite la celda |
