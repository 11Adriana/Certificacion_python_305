import random

# Lista de elementos de F1 (equivalente a las 10 emociones)
pilotos = [
    "Max Verstappen",
    "Lewis Hamilton",
    "Charles Leclerc",
    "Lando Norris",
    "Fernando Alonso",
    "Carlos Sainz",
    "Sergio Pérez",
    "Oscar Piastri",
    "George Russell",
    "Kimi Antonelli"
]

# Números de lista faltantes (del 11 al 20 para completar los 20 alumnos)
numeros = list(range(11, 21))

random.shuffle(pilotos)

# Elegimos un alumno distinto para hacer mímica en cada ronda.
actores = random.sample(numeros, len(pilotos))
adivinadores_usados = set()

for ronda, (actor, pilotos) in enumerate(zip(actores, pilotos), start=1):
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
    print(f"Elemento de F1 para representar: {elemento}")
    
    input("Cuando termine la ronda, pulsa Enter para continuar.")

print("\n¡Terminaron las 10 rondas!")