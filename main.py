import random

OPCIONES = ["piedra", "papel", "tijera"]


def determinar_resultado(jugador, computadora):
    """Devuelve victoria, derrota o empate según las reglas del juego."""
    if jugador == computadora:
        return "empate"
    if (
        (jugador == "piedra" and computadora == "tijera")
        or (jugador == "papel" and computadora == "piedra")
        or (jugador == "tijera" and computadora == "papel")
    ):
        return "victoria"
    return "derrota"


def mostrar_menu():
    print("\n===== PIEDRA, PAPEL O TIJERA =====")
    print("1. Piedra")
    print("2. Papel")
    print("3. Tijera")
    print("0. Salir")


def jugar():
    victorias = 0
    derrotas = 0
    empates = 0

    print("¡Bienvenido al juego Piedra, Papel o Tijera!")

    while True:
        mostrar_menu()
        opcion = input("Elige una opción: ").strip()

        if opcion == "0":
            break

        if opcion not in ("1", "2", "3"):
            print("Opción no válida. Elige 1, 2, 3 o 0.")
            continue

        jugador = OPCIONES[int(opcion) - 1]
        computadora = random.choice(OPCIONES)

        print(f"\nTu elección: {jugador}")
        print(f"Elección de la computadora: {computadora}")

        resultado = determinar_resultado(jugador, computadora)

        if resultado == "victoria":
            victorias += 1
            print("¡Ganaste esta ronda!")
        elif resultado == "derrota":
            derrotas += 1
            print("La computadora ganó esta ronda.")
        else:
            empates += 1
            print("¡Es un empate!")

        print("\n----- MARCADOR -----")
        print(f"Victorias: {victorias}")
        print(f"Derrotas:  {derrotas}")
        print(f"Empates:   {empates}")

    print("\n===== RESULTADO FINAL =====")
    print(f"Victorias: {victorias}")
    print(f"Derrotas:  {derrotas}")
    print(f"Empates:   {empates}")
    print("¡Gracias por jugar!")


if __name__ == "__main__":
    jugar()
