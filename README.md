# 🚀 Mi Proyecto Libre

Herramienta Open Source publicada con GitGraper.

PyReverse Pro LITE - Versión Python Pura (Sin compiladores externos)
Versión: 1.2.0 - CORREGIDO
Requisitos: Solo PyQt5 + xdis (ya instalado)

━━━━━━━━━━━━
🔬 PyReverse Pro LITE
━━━━━━━━━━━━

Desarrollado por: 👉 Cristian M. Veliz Cano
Versión: V-1.2.0
Lenguaje: Python 3.8+
Interfaz: PyQt5
Motor: xdis / Decompyle3 / Uncompyle6
Licencia: MIT

━━━━━━━━━━━━
🔎 INGENIERÍA INVERSA
━━━━━━━━━━━━

PyReverse Pro LITE permite analizar y
recuperar código Python desde determinados
ejecutables y archivos de bytecode.

Flujo principal:

    EXE → PYC → PY

✅ Extracción desde ejecutables Python
✅ Detección de archivos PYC
✅ Reparación de cabeceras PYC
✅ Recuperación de bytecode
✅ Decompilación a código Python legible
✅ Registro detallado del proceso

━━━━━━━━━━━━
🛡️ PROTECCIÓN DE CÓDIGO
━━━━━━━━━━━━

El proyecto también incorpora herramientas
para proteger código Python mediante
ofuscación.

Métodos disponibles:

✅ PyArmor 9.x, si está instalado
✅ Ofuscación interna de PyReverse Pro
✅ Compresión y transformación del código
✅ Ejecución mediante cargador protegido

Flujo:

    PY → OFUSCACIÓN → PY PROTEGIDO

PyArmor es una dependencia externa opcional.
Su uso está sujeto a su propia licencia.

━━━━━━━━━━━━
⚙️ FUNCIONAMIENTO
━━━━━━━━━━━━

El programa intenta utilizar el método más
adecuado disponible en el sistema.

Para la decompilación:

    1. Decompyle3
    2. Uncompyle6
    3. Xdis
    4. Desensamblado de respaldo

Para la protección:

    1. PyArmor 9.x
    2. Motor interno de PyReverse Pro

Si una herramienta externa no está disponible
o no puede procesar el archivo, PyReverse Pro
puede recurrir a sus mecanismos internos.

━━━━━━━━━━━━
📂 ARCHIVOS
━━━━━━━━━━━━

Entrada:

    • EXE
    • PYC
    • PY

Salida:

    • PY recuperado
    • PY protegido
    • Archivos de soporte / Runtime

━━━━━━━━━━━━
⚠️ IMPORTANTE
━━━━━━━━━━━━

Esta herramienta tiene fines educativos,
de análisis, investigación y protección
de software.

Utilícela únicamente sobre software que
tenga autorización para analizar, modificar
o proteger.

La decompilación no garantiza recuperar
exactamente el código fuente original.

Los comentarios, nombres, formato y ciertos
elementos del programa pueden no recuperarse.

La ofuscación dificulta el análisis, pero no
constituye una protección criptográfica
absoluta.

━━━━━━━━━━━━
🎯 OBJETIVO
━━━━━━━━━━━━

PyReverse Pro LITE nace como un laboratorio
práctico para comprender dos lados del
software:

        🔎 ANALIZAR
             ↕
        🛡️ PROTEGER

Una herramienta para aprender cómo se puede
examinar software y, al mismo tiempo,
cómo se puede dificultar su análisis.

━━━━━━━━━━━━
⌨️ CONTROLES
━━━━━━━━━━━━

⌨️ F1  = Información
⌨️ Ctrl+K = Atajos
⌨️ ESC = Cerrar

## Uso

```
python main.py
```

## Licencia

MIT