# -*- coding: utf-8 -*-
"""
Created on Mon Oct 23 07:32:06 2023

@author: guest
"""

from Encolable import EncolableAbstract
from Nodo import Nodo

        
class ColaClass(EncolableAbstract):
    
    def __init__(self):
        self.inicio =  None
        self.fin = None
        self.cuantos = 0
    
    def esta_vacia(self):
        return self.cuantos == 0
    # return self.inicio == None and self.fin ==
    
    def vaciar(self):
        self.cuantos = 0
        self.inicio = None
        self.fin = None
    
    def contiene(self,elemento):
        if self.esta_vacia():
            return False
        else:
            posicion =  self.inicio 
            while posicion!=None: 
                if posicion.elemento == elemento:
                    return True
                posicion =  posicion.siguiente
            
            return False
    
    def agregar(self,elemento):
        
        if self.esta_vacia():
            nuevo = Nodo(elemento, None)
            self.inicio = nuevo
            self.fin = nuevo
        
        else:
            nuevo = Nodo(elemento,None)
            self.fin.siguiente = nuevo
            self.fin = nuevo
            
        self.cuantos += 1
    
    def tomar(self):
        if self.esta_vacia():
            return "Sin elementos"
        
        return self.inicio.elemento
    
    def eliminar(self):
        if not self.esta_vacia():
            self.inicio = self.inicio.siguiente
            self.cuantos -=1
    #(2. Implementar el método iterador: Crear un objeto de la clase privada)        
    def iterador(self):
        #return _Iterador(self.inicio)
        miIterador = _Iterador(self.inicio)
        return miIterador

    #(3. Recorrer la cola haciendo uso de los métodos de la clase _Iterador)
    def imprimir(self):
        ## 1 Crear un objeto de la clase privada , haciendo uso del método iterador
        it = self.iterador()
        while(it.has_next()):
            print(it.next())
        
            
#(1. Crear la clase interna _Iterador (clase privada))
class _Iterador():
    
    def __init__(self, inicio):
        self.posicion =  inicio
        
    def has_next(self):
        #if self.posicion != None:
        #    return True
        #else:
        #    return False
        return (self.posicion != None)
    
    def next(self):
        if self.posicion == None:
           raise NameError("Se llegó al final de la lista")
           
        elemento =  self.posicion.elemento
        self.posicion = self.posicion.siguiente
        
        return elemento
        
        
        
    
    
        
        
            
            
            
                    
    
    