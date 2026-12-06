# Juego Piedra, Papel o Tijera

## Descripción
Programa de consola en Python en el que una persona juega Piedra, Papel o Tijera contra la computadora. La computadora elige al azar y el sistema determina el resultado de cada ronda.

## Objetivo general
Desarrollar un juego interactivo sencillo aplicando variables, condicionales, ciclos, funciones y selección aleatoria en Python.

## Herramientas
- Python 3
- Visual Studio Code (editor recomendado)
- Git y GitHub

## Cómo ejecutar
1. Instala Python 3.
2. Abre esta carpeta en Visual Studio Code.
3. Abre la terminal.
4. Ejecuta:

```bash
python main.py
```

En algunos equipos Windows puedes usar `py main.py`.

## Reglas
- Piedra gana a tijera.
- Tijera gana a papel.
- Papel gana a piedra.
- Si ambos eligen lo mismo, es empate.

## Funcionalidades
- Seleccionar piedra, papel o tijera.
- Generar la elección aleatoria de la computadora.
- Determinar victoria, derrota o empate.
- Contabilizar victorias, derrotas y empates.
- Repetir rondas hasta que el usuario seleccione salir.

## Estructura del proyecto
```text
juego_piedra_papel_tijera/
├── main.py
├── README.md
├── .gitignore
├── diagramas/
│   ├── flujo_general.md
│   └── flujo_resultado.md
└── documentacion/
    ├── informe_paso_1.md
    ├── guion_video.md
    └── github_pasos.md
```

## Pruebas sugeridas
- Probar las tres opciones del jugador.
- Comprobar un empate cuando ambos eligen lo mismo.
- Comprobar las tres combinaciones ganadoras.
- Ingresar una opción no válida.
- Jugar varias rondas y verificar el marcador.
- Salir y verificar el resumen final.

## Estado
Primera versión funcional de consola para el Paso 1.
