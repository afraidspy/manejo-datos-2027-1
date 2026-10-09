"""
 En proyectos reales, Python ya
trae implementaciones listas y eficientes. Aquí están las principales.

Equivalencias con el TDA visto en clase:

    TDA de clase        collections.deque       queue.Queue
    ------------        -----------------       -----------
    agregar(x)          d.append(x)             q.put(x)
    eliminar()          d.popleft()             q.get()
    tomar()             d[0]                    (no existe)
    tamanio()           len(d)                  q.qsize()
    esta_vacia()        not d / len(d) == 0     q.empty()
    vaciar()            d.clear()               (no existe)
    iterador()          for x in d              (no existe)
    imprimir()          print(d)                (no existe)
"""

from collections import deque


cola = deque()

# agregar(): inserta al final -> O(1)
cola.append("Ana")
cola.append("Luis")
cola.append("Sofía")
print("Cola después de agregar:", cola)

# tomar(): consulta el primero SIN quitarlo -> O(1)
print("Primero en la cola (tomar):", cola[0])

# tamanio() -> O(1)
print("Tamaño:", len(cola))

# eliminar(): quita y regresa el primero -> O(1)
atendido = cola.popleft()
print("Se atendió a:", atendido)
print("Cola ahora:", cola)

# iterador(): recorrer sin modificar la cola
print("Recorriendo la cola:")
for persona in cola:
    print("  -", persona)

# esta_vacia()
print("¿Está vacía?", not cola)

# vaciar() -> elimina todos los elementos
cola.clear()
print("¿Está vacía después de clear()?", not cola)

# Cuidado: eliminar de una cola vacía causa un error
try:
    cola.popleft()
except IndexError as e:
    print("Error al eliminar de cola vacía:", e)

# Extra: crear una cola a partir de una lista
cola2 = deque([10, 20, 30])
cola2.append(40)
print("Cola creada desde lista:", cola2)

# Extra: cola con tamaño máximo (al llenarse, descarta los más viejos)
ultimos3 = deque(maxlen=3)
for n in range(1, 6):
    ultimos3.append(n)
print("Cola con maxlen=3 tras agregar 1..5:", ultimos3)
