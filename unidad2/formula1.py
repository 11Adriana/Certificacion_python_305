import random

acciones = [
    "Celebrar una victoria", "Cambiar neumáticos", "Conducir un monoplaza",
    "Subir al podio", "Agitar la bandera a cuadros",
    "Ser un piloto en la salida", "Festejar un campeonato",
    "Esquivar a otro piloto", "Entrar a pits", "Levantar un trofeo"
]

numeros = list(range(20, 30))
random.shuffle(acciones)

# Elegimos un alumno distinto para representar en cada ronda.
actores = random.sample(numeros, len(acciones))
adivinadores_usados = set()

for ronda, (actor, accion) in enumerate(zip(actores, acciones), start=1):
    candidatos = [
        numero for numero in numeros
        if numero != actor and numero not in adivinadores_usados
    ]

    adivinador = random.choice(candidatos)
    adivinadores_usados.add(adivinador)

    print(f"\nRonda {ronda}")
    print(f"Representa el número {actor}")
    print(f"Adivina el número {adivinador}")

    input("Cuando solo el docente o el actor pueda ver la pantalla, pulsa Enter.")
    print(f"Acción de F1 para representar: {accion}")

    input("Cuando termine la ronda, pulsa Enter para continuar.")

print("\n¡Terminaron las 10 rondas!")