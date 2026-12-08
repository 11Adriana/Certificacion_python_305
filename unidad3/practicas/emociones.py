import random

emociones = [
    "Enojo", "Alegría", "Tristeza", "Miedo", "Sorpresa",
    "Vergüenza", "Asco", "Orgullo", "Frustración", "Alivio"
]

numeros = list(range(1, 20))
random.shuffle(emociones)

# Elegimos un alumno distinto para hacer mímica en cada ronda.
actores = random.sample(numeros, len(emociones))
adivinadores_usados = set()

for ronda, (actor, emocion) in enumerate(zip(actores, emociones), start=1):
    candidatos = [
        numero for numero in numeros
        if numero != actor and numero not in adivinadores_usados
    ]

    adivinador = random.choice(candidatos)
    adivinadores_usados.add(adivinador)

    print(f"\nRonda {ronda}")
    print(f"Hace mímica el número {actor}")
    print(f"Adivina el número {adivinador}")

    input("Cuando solo el docente o el actor pueda ver la pantalla, pulsa Enter.")
    print(f"Emoción para representar: {emocion}")

    input("Cuando termine la ronda, pulsa Enter para continuar.")

print("\n¡Terminaron las 10 rondas!")