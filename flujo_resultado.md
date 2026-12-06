# Diagrama de flujo: determinar el resultado

Pega este código en https://mermaid.live para visualizarlo y exportarlo como imagen.

```mermaid
flowchart TD
    A([Inicio]) --> B[Recibir elección del jugador y computadora]
    B --> C{¿Las elecciones son iguales?}
    C -->|Sí| D[Resultado: empate]
    C -->|No| E{¿Jugador eligió piedra y computadora tijera?}
    E -->|Sí| H[Resultado: victoria]
    E -->|No| F{¿Jugador eligió papel y computadora piedra?}
    F -->|Sí| H
    F -->|No| G{¿Jugador eligió tijera y computadora papel?}
    G -->|Sí| H
    G -->|No| I[Resultado: derrota]
    D --> J[Actualizar marcador]
    H --> J
    I --> J
    J --> K([Fin])
```
