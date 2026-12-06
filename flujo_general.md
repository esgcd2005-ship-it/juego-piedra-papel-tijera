# Diagrama de flujo general

Pega este código en https://mermaid.live para visualizarlo y exportarlo como imagen.

```mermaid
flowchart TD
    A([Inicio]) --> B[Inicializar marcador en cero]
    B --> C[Mostrar menú]
    C --> D[Solicitar elección al jugador]
    D --> E{¿Eligió salir?}
    E -->|Sí| F[Mostrar marcador final]
    F --> G([Fin])
    E -->|No| H{¿La opción es válida?}
    H -->|No| I[Mostrar mensaje de error]
    I --> C
    H -->|Sí| J[Elegir opción aleatoria de la computadora]
    J --> K[Comparar las dos elecciones]
    K --> L[Determinar victoria, derrota o empate]
    L --> M[Actualizar marcador]
    M --> N[Mostrar resultado y marcador]
    N --> C
```
