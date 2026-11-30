from TablaHash import TablaHash


def checkMagazine(magazine, note):
    conteo = TablaHash()

    # 1. Contar las palabras de la revista
    for palabra in magazine:
        if conteo.contiene(palabra):
            conteo.agregar(palabra, conteo.obtener(palabra) + 1)
        else:
            conteo.agregar(palabra, 1)

    # 2. Ir gastando las palabras de la nota
    for palabra in note:
        if not conteo.contiene(palabra) or conteo.obtener(palabra) == 0:
            print("No")
            return
        conteo.agregar(palabra, conteo.obtener(palabra) - 1)

    # 3. Alcanzó para toda la nota
    print("Yes")

#6 4
#give me one grand today night- --> lista de palabras de la revista
#give one grand today ---> nota

if __name__ == '__main__':
    first_multiple_input = input().rstrip().split()
    m = int(first_multiple_input[0])
    n = int(first_multiple_input[1])
    magazine = input().rstrip().split()
    note = input().rstrip().split()
    checkMagazine(magazine, note)
