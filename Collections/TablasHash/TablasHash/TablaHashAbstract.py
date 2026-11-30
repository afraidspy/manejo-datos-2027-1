"""
 Clase abstracta para implementar una Tabla Hash
 Objetivo: Analizar su implementación y complejidad.
 @author Jess
 @version 1.0
"""

from abc import ABC, abstractmethod

class TablaHashAbstracta(ABC):
    @abstractmethod
    def esta_vacio(self):
        pass
    @abstractmethod
    def vaciar(self):
        pass
    @abstractmethod
    def tamanio(self):
        pass
    @abstractmethod
    def agregar(self, clave, valor):
        pass
    @abstractmethod
    def obtener(self, clave):
        pass
    @abstractmethod
    def eliminar(self, clave):
        pass
    @abstractmethod
    def contiene(self, clave):
        pass
    @abstractmethod
    def mostrar(self):
        pass
