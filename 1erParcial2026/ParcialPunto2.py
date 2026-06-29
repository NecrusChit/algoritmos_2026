
from collections import deque
from super_heroes_data import superheroes

# 1.

ordered_by_name = sorted(superheroes, key=lambda x: x["name"])
print("1. Listado por nombre:")
for p in ordered_by_name:
    print(f" - {p['name']}")
print("-" * 50)


# 2.

pos_thing = None
pos_rocket = None

for index, p in enumerate(superheroes):
    if p["name"] == "The Thing":
        pos_thing = index 
    if p["name"] == "Rocket Raccoon":
        pos_rocket = index

print(f"2. Posiciones en la lista (índice base 0):")
print(f" - The Thing esta en la posicion: {pos_thing}")
print(f" - Rocket esta en la posicion: {pos_rocket}")
print("-" * 50)


# 3.
villains = [p["name"] for p in superheroes if p["is_villain"]]
print(f"3. Villanos de la lista ({len(villains)} en total):")
print(", ".join(villains))
print("-" * 50)


# 4.
villains_queue = deque([p for p in superheroes if p["is_villain"]])
old_villains = []

 
while villains_queue:
    current_villain = villains_queue.popleft()
    if current_villain["first_appearance"] < 1980:
        old_villains.append(
            f"{current_villain['name']} ({current_villain['first_appearance']})"
        )

print("4. Villanos que aparecieron antes de 1980 (procesados desde la cola):")
for v in old_villains:
    print(f" - {v}")
print("-" * 50)



# 5.
prefixes = ("Bl", "G", "My", "W")
filtered_heroes = [
    p["name"]
    for p in superheroes
    if not p["is_villain"] and p["name"].startswith(prefixes)
]
print(f"5. Superhéroes que empiezan con Bl, G, My o W:")
print(", ".join(filtered_heroes))
print("-" * 50)


# 6.
ordered_by_real_name = sorted(superheroes, key=lambda x: str(x["real_name"]))
print("6. Listado ordenado por nombre real:")
for p in ordered_by_real_name:
    print(f" - {p['real_name']} ({p['name']})")
print("-" * 50)


# 7.
ordered_by_appearance = sorted(superheroes, key=lambda x: x["first_appearance"])
print("7. Personajes ordenados por fecha de aparición:")
for p in ordered_by_appearance:
    print(f" - {p['first_appearance']}: {p['name']}")
print("-" * 50)


# 8.

for p in superheroes:
    if p["name"] == "Ant Man":
        p["real_name"] = "Scott Lang"
        print(
            f"8. Modificación exitosa: {p['name']} ahora tiene el nombre real: {p['real_name']}"
        )
        break
print("-" * 50)


#9.

print("Personajes con 'time-traveling' o 'suit' en su biografía:")
for p in superheroes:
    bio = p["short_bio"].lower()
    if "time-traveling" in bio or "suit" in bio:
        print(f" - {p['name']}: {p['short_bio']}")
print("-" * 50)


#10.

targets_to_remove = ["Electro", "Baron Zemo"]
print("10. Eliminando personajes:")


for name in targets_to_remove:
    found = False
    for p in superheroes:
        if p["name"] == name:
            print(f" -> Encontrado y eliminado: {p['name']} | Datos: {p}")
            superheroes.remove(p)
            found = True
            break
    if not found:
        print(f" -> {name} no se encontraba en la lista.")

