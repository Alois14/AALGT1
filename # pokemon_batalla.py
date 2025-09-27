# pokemon_batalla.py
import random

# --- Clases ---
class Entrenador:
    def __init__(self, nombre: str):
        self.nombre = nombre

class Pokemon:
    def __init__(self, nombre: str):
        self.nombre = nombre
        # estadísticas automáticas
        self.max_ataque = random.randint(20, 100)
        self.vida_maxima = random.randint(150, 400)
        self.vida_actual = self.vida_maxima

    def recuperar(self):
        """Llena la vida actual hasta la vida máxima."""
        self.vida_actual = self.vida_maxima

    def mostrar_estadisticas(self):
        return (f"Pokemon: {self.nombre} | Ataque máx: {self.max_ataque} | "
                f"Vida: {self.vida_actual}/{self.vida_maxima}")


# --- Variables globales que usarán las funciones requeridas ---
entrenador1 = None
pokemon1 = None
entrenador2 = None
pokemon2 = None

# --- Funciones requeridas ---
def crearEntrenadorPokemon(nro: int):
    """
    Crea un entrenador y su pokemon.
    nro: 1 para el jugador, 2 para el rival.
    Pide por teclado nombre del entrenador y nombre del pokemon.
    Guarda en las variables globales correspondientes.
    """
    global entrenador1, pokemon1, entrenador2, pokemon2

    if nro not in (1, 2):
        print("crearEntrenadorPokemon: parámetro inválido (usar 1 o 2).")
        return

    nombre_ent = input(f"Ingrese el nombre del entrenador (#{nro}): ").strip()
    nombre_pok = input(f"Ingrese el nombre del pokemon (#{nro}): ").strip()

    ent = Entrenador(nombre_ent)
    pok = Pokemon(nombre_pok)

    if nro == 1:
        entrenador1 = ent
        pokemon1 = pok
    else:
        entrenador2 = ent
        pokemon2 = pok

    print("\n--- Estadísticas creadas ---")
    print(f"Entrenador: {ent.nombre}")
    print(pok.mostrar_estadisticas())
    print("---------------------------\n")

def valorDeAtaque(nro_atacante: int) -> int:
    """
    Calcula el valor de ataque (aleatorio entre 0 y ataque del pokemon atacante).
    nro_atacante: 1 si ataca pokemon1, 2 si ataca pokemon2.
    Retorna un entero.
    """
    if nro_atacante == 1:
        atacante = pokemon1
    else:
        atacante = pokemon2

    if atacante is None:
        return 0

    ataque = random.randint(0, atacante.max_ataque)
    return ataque

def defender(nro_defensor: int, valor_ataque: int) -> int:
    """
    Calcula y actualiza la vida del pokemon que recibe el ataque.
    - Genera un aleatorio entre 1 y 6; si sale 6, el ataque se reduce a 0.
    - Resta el daño a la vida actual del pokemon defensor.
    - Retorna la nueva vida actual del defensor.
    """
    global pokemon1, pokemon2

    # Chequeo básico
    if nro_defensor == 1:
        defensor = pokemon1
    else:
        defensor = pokemon2

    if defensor is None:
        return 0

    dado = random.randint(1, 6)
    if dado == 6:
        # defensa perfecta: ataque a cero
        danio = 0
        efecto = "¡Defensa crítica! El daño se anuló (salió 6 en dado)."
    else:
        danio = valor_ataque
        efecto = f"Dado: {dado} -> daño aplicado: {danio}"

    defensor.vida_actual -= danio
    # No permitir vida por debajo de un número extremadamente negativo para mostrar
    # pero el chequeo de pérdida será <= 0.
    return defensor.vida_actual, efecto

def recuperar():
    """Recupera la vida actual del pokemon del jugador (pokemon1) hasta su máximo."""
    if pokemon1 is not None:
        pokemon1.recuperar()


# --- Programa principal ---
def main():
    global entrenador1, pokemon1, entrenador2, pokemon2

    print("=== PELEA POKEMON - Examen T1 ===")
    # crear primer entrenador/pokemon (usted)
    print("Cree su entrenador y su pokemon (Jugador 1):")
    crearEntrenadorPokemon(1)

    # Contadores de encuentros
    encuentros_ganados = 0
    encuentros_perdidos = 0

    while True:
        print("\nMenu: Pelear (P)  |  Finalizar (F)")
        opcion = input("Elija opción (P/F): ").strip().upper()
        if opcion == 'F':
            # Mostrar resumen final y salir
            print("\n--- Finalizando juego ---")
            print("Sus datos:")
            print(f"Entrenador: {entrenador1.nombre}")
            print(pokemon1.mostrar_estadisticas())
            print(f"Encuentros ganados: {encuentros_ganados}")
            print(f"Encuentros perdidos: {encuentros_perdidos}")
            print("Gracias por jugar. ¡Adiós!")
            break

        elif opcion == 'P':
            # Antes de comenzar una nueva pelea, recuperar vida del pokemon del jugador
            recuperar()
            print(f"\nSe ha recuperado la vida de {pokemon1.nombre} a {pokemon1.vida_actual}.")

            # Crear rival en este momento
            print("\n--- Creando entrenador y pokemon rival ---")
            crearEntrenadorPokemon(2)

            # Mostrar datos del pokemon rival ya hecho por la función crearEntrenadorPokemon
            print("¡Comienza la pelea! Usted ataca primero.\n")

            # Bucle de pelea por turnos, jugador (1) comienza
            turno = 1  # 1 => pokemon1 ataca; 2 => pokemon2 ataca
            ganador = None

            while True:
                if turno == 1:
                    ataque = valorDeAtaque(1)
                    vida_restante, efecto = defender(2, ataque)
                    print(f"{entrenador1.nombre} ({pokemon1.nombre}) ataca con valor {ataque}. {efecto}")
                    print(f"-> Estado del defensor {entrenador2.nombre} ({pokemon2.nombre}): {max(0, pokemon2.vida_actual)}/{pokemon2.vida_maxima}")
                    if pokemon2.vida_actual <= 0:
                        ganador = (entrenador1, pokemon1)
                        print(f"\n¡DERROTA! {entrenador2.nombre} ({pokemon2.nombre}) ha quedado con {pokemon2.vida_actual} HP.")
                        print(f"Ganador: {ganador[0].nombre} con {ganador[1].nombre}")
                        encuentros_ganados += 1
                        break
                    turno = 2

                else:  # turno == 2
                    ataque = valorDeAtaque(2)
                    vida_restante, efecto = defender(1, ataque)
                    print(f"{entrenador2.nombre} ({pokemon2.nombre}) ataca con valor {ataque}. {efecto}")
                    print(f"-> Estado del defensor {entrenador1.nombre} ({pokemon1.nombre}): {max(0, pokemon1.vida_actual)}/{pokemon1.vida_maxima}")
                    if pokemon1.vida_actual <= 0:
                        ganador = (entrenador2, pokemon2)
                        print(f"\n¡DERROTA! {entrenador1.nombre} ({pokemon1.nombre}) ha quedado con {pokemon1.vida_actual} HP.")
                        print(f"Ganador: {ganador[0].nombre} con {ganador[1].nombre}")
                        encuentros_perdidos += 1
                        break
                    turno = 1

            # Al terminar, se puede seguir jugando; si inicia nueva pelea, recuperar() resetea la vida de pokemon1.

        else:
            print("Opción inválida. Ingrese P para pelear o F para finalizar.")

if __name__ == "__main__":
    main()
    
