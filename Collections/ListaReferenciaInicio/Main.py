# -*- coding: utf-8 -*-
from ListasClass  import ListaClass
estudiantes = ListaClass()

#Diego <--- Inicio
estudiantes.agregar("Diego")
#Pedro, Diego,  --> Pedro ahora es la cabeza
estudiantes.agregar("Pedro")
#Mariana, Pedro, Diego
estudiantes.agregar("Mariana")
estudiantes.agregar("Saul")
#Saul, Mariana, Pedro, Diego

estudiantes.imprimir()
estudiantes.eliminar("Mariana")
estudiantes.imprimir()

estudiantes.eliminar("Saul")
estudiantes.imprimir()

estudiantes.sustituir("Diego","Lola")
estudiantes.imprimir()
estudiantes.vaciar()
estudiantes.imprimir()
try:
    print(estudiantes.primer_elemento())
except :
   pass
    