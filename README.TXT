# Port Scanner + Banner Grabber

## Descripción

Este proyecto implementa una herramienta básica de reconocimiento en redes que combina:

- **Port Scanner**: Escaneo de puertos TCP en un rango definido.
- **Banner Grabber**: Captura de información del servicio que corre en cada puerto abierto.

El objetivo es identificar servicios activos y versiones de software en un entorno controlado.

---

## Objetivo Académico

Desarrollar una herramienta en Python que:

- Escanee puertos del 1 al 200 en una IP objetivo.
- Detecte cuáles están abiertos.
- Capture el banner del servicio activo.
- Muestre los resultados en consola.

---

## Requisitos

- Python 3.x
- Sistema operativo Windows, Linux o macOS
- No requiere librerías externas (usa `socket` estándar)

Verifica tu versión de Python con:

```bash
python --version
