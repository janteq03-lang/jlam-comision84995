print("HOLA MUNDOO")

edad = 33
print (f"MI EDAD ES: {edad}")

"""En Tech Connect se va a realizar un torneo de fútbol interno de la compañía. Como
parte del equipo de desarrollo, te solicitan desarrollar un programa que permita calcular
el promedio final de los equipos de fútbol del torneo.
Para ello, debes considerar tres aspectos:
✓ Jugaron 20 partidos durante el torneo.
✓ Los partidos poseen diferente puntaje según el resultado:
○ Ganado: 3 puntos
○ Empatado: 1 punto
○ Perdido 0 puntos
✓ El promedio final resulta de la cantidad de puntos totales divididos la cantidad de
partidos.
Cada una de las cantidades de partidos ganados, empatados o perdidos debe
solicitarse al usuario utilizando la función input().
✓ partidos_ganados 8
✓ partido_empatados 7
✓ partido_perdidos 5
"""



promedio = 20

ganado = float (input ("partidos ganados:"))
empatado = float (input ("partidos empatados:"))
perdido = float (input ("partidos perdidos:"))

resultado = ((ganado * 3) + (empatado * 1) + (perdido * 0)) / promedio
print (f"PROMEDIO FINAL ES: {resultado}")
