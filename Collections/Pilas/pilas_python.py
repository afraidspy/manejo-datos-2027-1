def es_pareja(apertura, cierre):
    if apertura == '(' and cierre == ')':
        return True
    elif apertura == '[' and cierre == ']':
        return True
    elif apertura == '{' and cierre == '}':
        return True
    else:
        return False


def balanceado(texto):
    pila = []
    aperturas = "([{"
    cierres = ")]}"

    for caracter in texto:
        if caracter in aperturas:
            pila.append(caracter)
            print(f"'{caracter}' apertura → push    pila: {pila}")

        elif caracter in cierres:
            if len(pila) == 0:
                print(f"'{caracter}' cierre sin apertura")
                return False
            tope = pila.pop()
            if not es_pareja(tope, caracter):
                print(f"'{caracter}' no corresponde con '{tope}'")
                return False
            print(f"'{caracter}' cierra '{tope}' → pop  pila: {pila}")

        # cualquier otro carácter (letras, números, operadores) se ignora

    if len(pila) != 0:
        print(f"Quedaron sin cerrar: {pila}")
        return False
    return True


print(balanceado("{[a + (b * c)] - d}"))
print()
print(balanceado("([)]"))