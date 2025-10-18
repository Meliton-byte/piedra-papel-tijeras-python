nombre1 = input("¿Cómo se llamará el jugador1? ")
nombre2 = input("¿Cómo se llamará el jugador2? ")

puntos_j1 = 0
puntos_j2 = 0
turno_actual = 1
opciones_validas = ["piedra", "papel", "tijeras"]

print(f"¡A jugar {nombre1} vs {nombre2}!")

while turno_actual <= 5:
    print(f"\n--Ronda {turno_actual} de 5---")
    jugador1 = input(f"Hola {nombre1}!¿Qué eliges? ¡Piedra, papel o tijeras?: ").lower()
    jugador2 = input(f"Hola {nombre2}!¿Qué eliges? ¡Piedra, papel o tijeras?: ").lower()

    if jugador1 not in opciones_validas or jugador2 not in opciones_validas:
       print("¡Ups!Uno de los jugadores escribió una opción incorrecta. Está ronda no cuenta.")
       continue

    condicion1 = jugador1 == "piedra" and jugador2 == "tijeras"
    condicion2 = jugador1 == "papel" and jugador2 == "piedra"
    condicion3 = jugador1 == "tijeras" and jugador2 == "papel"
 
    if jugador1 == jugador2:
        print (f"¡Empate en esta ronda! Ambos eligieron {jugador1}.")

    elif condicion1 or condicion2 or condicion3:
        print(f'¡Ha ganado {nombre1} esta ronda!')
        puntos_j1 = puntos_j1 + 1

    else:
        print(f'¡Ha ganado {nombre2} esta ronda!')
        puntos_j2 = puntos_j2 + 1
        
    turno_actual += 1


print("\n\n============================")
print("¡JUEGO TERMINADO!")
print("============================")
print(f"Resultado final: {nombre1} ({puntos_j1}) vs {nombre2} ({puntos_j2})")

if puntos_j1 > puntos_j2:
    print(f"🏆 ¡El ganador es {nombre1}! 🏆")
elif puntos_j2 > puntos_j1:
    print(f"🏆 ¡El ganador es {nombre2}! 🏆")
else:
    print("¡Ha sido un empate general!")
  

