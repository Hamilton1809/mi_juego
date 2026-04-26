print("🌲 Bienvenido a la aventura 🌲")

escena = "inicio"

while True:

    if escena == "inicio":
        print("\nEstás en la entrada del bosque.")
        opcion = input("A: Entrar al bosque | B: Rodearlo → ").upper()

        if opcion == "A":
            escena = "puente"
        elif opcion == "B":
            escena = "aldea"
        else:
            print("Opción inválida")

    elif escena == "puente":
        print("\nLlegas a un puente roto.")
        opcion = input("A: Cruzar igual | B: Buscar otro camino → ").upper()

        if opcion == "A":
            escena = "rio"
        elif opcion == "B":
            escena = "torre"
        else:
            print("Opción inválida")

    elif escena == "aldea":
        print("\nLlegas a una aldea.")
        opcion = input("A: Pedir ayuda | B: Robar comida → ").upper()

        if opcion == "A":
            escena = "torre"
        elif opcion == "B":
            escena = "derrota"
        else:
            print("Opción inválida")

    elif escena == "rio":
        print("\n💀 Caes al río. Fin del juego.")
        break

    elif escena == "derrota":
        print("\n💀 Te atrapan robando. Fin del juego.")
        break

    elif escena == "torre":
        print("\n🏆 Llegas a la torre del mago. ¡Ganaste!")
        break