
# 
# PROBLEMA 4 - VIDEOTECA MUSICAL
# Fundamentos de Programación - Fase 5

# Crear matriz con información de 7 canciones
# Datos: Título, Año, Calificación y Género

canciones = [
    ["Luna", 2023, 9, "Pop"],
    ["La Bachata", 2022, 10, "Bachata"],
    ["Vivir Mi Vida", 2013, 8, "Salsa"],
    ["Provenza", 2022, 9, "Urbano"],
    ["Flowers", 2023, 10, "Pop"],
    ["Despacito", 2017, 7, "Urbano"],
    ["TQG", 2023, 9, "Reguetón"],
    ["fantasias",  2019, 7, "Urbano"],
    ["breathe", 2020, 10, "Urbano"],


]


# Funcion para contar canciones populares y actuales
def contar_canciones(matriz):

    contador = 0

    for cancion in matriz:

        titulo = cancion[0]
        anio = cancion[1]
        calificacion = cancion[2]
        genero = cancion[3]

        if calificacion >= 8 and anio >= 2020:
            contador = contador + 1

            print("Cancion:", titulo)
            print("Año:", anio)
            print("Calificacion:", calificacion)
            print("Genero:", genero)
            print("------------------------")

    return contador


# Programa principal
print("================================")
print("       VIDEOTECA MUSICAL")
print("================================")

print("\nCATALOGO DE CANCIONES:\n")

for cancion in canciones:
    print(cancion)

print("\nCANCIONES QUE CUMPLEN LOS CRITERIOS:")
print("--------------------------------")

total = contar_canciones(canciones)

print("Total de canciones encontradas:", total)
print("================================")







