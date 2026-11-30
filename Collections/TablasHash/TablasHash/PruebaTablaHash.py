# -*- coding: utf-8 -*-
from TablaHash import TablaHash

calificaciones = TablaHash()

calificaciones.agregar("Ana", 9)
calificaciones.agregar("Luis", 7)
calificaciones.agregar("Sofía", 10)
calificaciones.agregar("Diego", 8)
calificaciones.agregar("Elena", 6)

calificaciones.mostrar()

print("Calificación de Luis:", calificaciones.obtener("Luis"))
print("Contiene a Pedro:", calificaciones.contiene("Pedro"))

calificaciones.agregar("Luis", 8)
print("Luis después de actualizar:", calificaciones.obtener("Luis"))

calificaciones.agregar("Marco", 9)
calificaciones.agregar("Paola", 7)
calificaciones.mostrar()

calificaciones.eliminar("Ana")
calificaciones.mostrar()
