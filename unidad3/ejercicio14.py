import random
tiradas = [random.randint(1,6) for _ in range(5)]
assert len (tiradas) == 5
assert all(1 <= valor <= 6 for valor in tiradas)
print(len(tiradas), "Tiradas validas")
