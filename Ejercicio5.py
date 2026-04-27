def decimal(texto_romano, posicion):
    valores = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50, 
        'C': 100, 'D': 500, 'M': 1000
    }

    if posicion >= len(texto_romano):
        return 0

    if posicion == len(texto_romano) - 1:
        return valores[texto_romano[posicion]]


    actual = valores[texto_romano[posicion]]
    siguiente = valores[texto_romano[posicion + 1]]

    if actual < siguiente:
        return (siguiente - actual) + decimal(texto_romano, posicion + 2)
    
    else:
        return actual + decimal(texto_romano, posicion + 1)

romano_elegido = input('Escribe el numero romano (en mayusculas) que deseas pasar a decimal (ej: V): ')

rta = decimal(romano_elegido, 0)

print("El resultado es:", rta)