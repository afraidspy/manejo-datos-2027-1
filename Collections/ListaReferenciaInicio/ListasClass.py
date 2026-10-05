# -*- coding: utf-8 -*-

"""
 Clase para implementar una lista simplemente ligada
 Objetivo: Analizar su implementación y complejidad.
 @author Jess
 @version 1.1
"""
from ListasLigadasAbstract import ListaLigadasAbstract
from Nodo import Nodo


class ListaClass(ListaLigadasAbstract):

    def __init__(self):
        self.inicio = None
        self.cuantos = 0

    # O(1)
    def esta_vacia(self):
        return self.cuantos == 0

    # O(1)
    def vaciar(self):
        self.inicio = None
        self.cuantos = 0

    # O(1): inserta al inicio
    def agregar(self, elemento):
        nuevo = Nodo(elemento, self.inicio)
        self.inicio = nuevo
        self.cuantos += 1

    # O(n)
    def contiene(self, elemento):
        nodo_buscador = self.inicio
        while nodo_buscador is not None:
            if nodo_buscador.elemento == elemento:
                return True
            nodo_buscador = nodo_buscador.siguiente
        return False

    # O(n)
    def repeticiones(self, elemento):
        contador = 0
        nodo_buscador = self.inicio
        while nodo_buscador is not None:
            if nodo_buscador.elemento == elemento:
                contador += 1
            nodo_buscador = nodo_buscador.siguiente
        return contador

    # O(1)
    def primer_elemento(self):
        if self.esta_vacia():
            return None
        return self.inicio.elemento

    # O(n): elimina la PRIMERA aparición del elemento.
    # Regresa True si lo eliminó, False si no lo encontró.
    def eliminar(self, elemento):
        anterior = None
        pos = self.inicio
        while pos is not None and pos.elemento != elemento:
            anterior = pos
            pos = pos.siguiente

        if pos is None:                 # no se encontró
            return False

        if anterior is None:            # el nodo a eliminar es el inicio
            self.inicio = pos.siguiente
        else:                           # está en medio o al final
            anterior.siguiente = pos.siguiente
        self.cuantos -= 1
        return True

    # O(n): sustituye TODAS las apariciones de 'actual' por 'nuevo'.
    # Regresa True si sustituyó al menos una.
    def sustituir(self, actual, nuevo):
        sustituyo = False
        nodo = self.inicio
        while nodo is not None:
            if nodo.elemento == actual:
                nodo.elemento = nuevo
                sustituyo = True
            nodo = nodo.siguiente
        return sustituyo

    # O(n)
    def imprimir(self):
        elementos = []
        nodo = self.inicio
        while nodo is not None:
            elementos.append(str(nodo.elemento))
            nodo = nodo.siguiente
        print("[" + " -> ".join(elementos) + "]")

    # O(1)
    def iterador(self):
        return _Iterador(self.inicio)

    # Permite usar la lista en un for:  for x in lista: ...
    def __iter__(self):
        return self.iterador()


class _Iterador:
    def __init__(self, inicio: Nodo):
        self.actual = inicio

    def has_next(self):
        return self.actual is not None

    def next(self):
        if not self.has_next():
            raise StopIteration
        elemento = self.actual.elemento
        self.actual = self.actual.siguiente
        return elemento

