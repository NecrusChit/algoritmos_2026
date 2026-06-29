from super_heroes_data import superheroes

def listar_superheroes(lista, i=0):
    if i >= len(lista):
        return
    print(lista[i]["name"])
    listar_superheroes(lista, i + 1)



listar_superheroes(superheroes) 

def buscar_capitan(lista, i=0):
    if i >= len(lista):
        return False
    if lista[i]["name"] == "Captain America":
        return "El Capi esta en la lista"
    return buscar_capitan(lista, i + 1)

print(buscar_capitan(superheroes))

