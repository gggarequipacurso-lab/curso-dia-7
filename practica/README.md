# `practica/` · Los programas completos

**Lo de clase, en archivos `.py` que se ejecutan en la terminal.** Sirve para ver cómo queda todo junto.

| | |
|---|---|
| **¿La necesito?** | No para seguir la clase. Es para ampliar |
| **¿Dónde se ejecuta?** | En la terminal, con el `.venv` activado |

## Archivos, en el orden en que conviene leerlos
| Orden | Archivo | Qué hace | ¿Llama al modelo? |
|---|---|---|---|
| 1 | `expediente.py` | Un expediente que recuerda, y otro que se para a preguntar | **No.** Funciona sin `.env` y sin internet |
| 2 | `preguntame.py` | El mismo expediente, pero **la respuesta la escribes tú** por teclado. Con `banco`, el reclamo del banco | **No.** Con `banco`, sí |
| 3 | `herramientas.py` | Tres herramientas pequeñas, probadas una a una | **No** |
| 4 | `grafo_aprobacion.py` | El grafo del banco: responde una consulta y se para en un reclamo | Sí |
| 5 | `agente_herramientas.py` | Un agente que elige y usa las herramientas | Sí |
| — | `grafo_banco.py`, `buscador.py` | El grafo de la sesión 6, que usa el programa 4 | Sí |
| — | `finanzas.py` | La función de la cuota, de la sesión 1 | No |

## Pasos
Desde la carpeta de este repositorio:
```
cd practica
python expediente.py
python preguntame.py
python herramientas.py
python grafo_aprobacion.py
python preguntame.py banco
python agente_herramientas.py
```

## Qué deberías ver
`expediente.py` y `herramientas.py` dan siempre lo mismo:
```
1 · El expediente recuerda
  Ana, llega el DNI:     total 1
  Ana, llega la boleta:  total 2
  Luis, llega el DNI:    total 1
```
| Programa | Señal de que ha ido bien |
|---|---|
| `preguntame.py` | Sale `EL GRAFO SE HA PARADO` y espera. Contesta `si` o `no` y pulsa Intro |
| `grafo_aprobacion.py` | La consulta se responde sola. En el reclamo sale `EL GRAFO SE PARA` y, después, la respuesta dice que pasa a un asesor |
| `agente_herramientas.py` | Antes de cada respuesta sale qué herramienta usó. En la última pregunta usa dos |

En el reclamo, el borrador suele decir «No lo sé». Es correcto: los documentos no hablan de cobros dobles, y por eso lo mira una persona.

## Prueba a cambiar algo
| En | Cambia | Qué pasa |
|---|---|---|
| `expediente.py` | El número de Luis por el de Ana | Se mezclan los dos expedientes: el total sube a 3 |
| `grafo_aprobacion.py` | `resume="no"` por `resume="si"` | El gestor aprueba, y el borrador se envía tal cual |
| `herramientas.py` | Añade una ciudad a `AGENCIAS` | El agente ya puede contestar sobre ella |

## Si algo falla
| Síntoma | Arreglo |
|---|---|
| `KeyError: 'LLM_MODEL'` o `'EMBEDDINGS_DEPLOYMENT'` | No encuentra tu `.env`, o le falta esa línea |
| `ModuleNotFoundError` | El `.venv` no está activado, o no estás dentro de `practica/` |
| Aviso «Deserializing unregistered type…» | Es informativo: el resultado es correcto |
| Error 429 | La cuota es compartida: espera un minuto y repite |
