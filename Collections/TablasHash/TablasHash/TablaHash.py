from TablaHashAbstract import TablaHashAbstracta

"""
Se implementa la clase TablaHash con ENCADENAMIENTO.

Idea principal:
    - Tenemos un arreglo de "casillas" (cubetas).
    - Una función hash convierte cada CLAVE en un número de casilla.
    - Así, para buscar una clave no recorremos todo: vamos directo
      a su casilla. En promedio, buscar, agregar y eliminar son O(1).

¿Y si dos claves caen en la misma casilla? Eso es una COLISIÓN.
    Con encadenamiento, cada casilla es una LISTA de pares [clave, valor],
    así que en una misma casilla pueden vivir varias claves.

Ejemplo con 8 casillas (resultado real de PruebaTablaHash.py):
    casilla 2: []
    casilla 3: [["Luis", 8], ["Paola", 7]]   <- colisión
    casilla 4: [["Ana", 9]]
    ...
"""
class TablaHash(TablaHashAbstracta):

    def __init__(self, capacidad=8):
        self.casillas = [[] for _ in range(capacidad)]
        self.cuantos = 0

    def esta_vacio(self):
        return self.cuantos == 0

    def vaciar(self):
        self.casillas = [[] for _ in range(len(self.casillas))]
        self.cuantos = 0

    def tamanio(self):
        return self.cuantos

    # ------------------------------------------------------------------
    # FUNCIÓN HASH
    # ------------------------------------------------------------------
    def funcion_hash(self, clave):
        # Convierte la clave en un número entero.
        # Usamos una función propia para cadenas porque el hash() de
        # Python cambia en cada ejecución para los str, y en clase
        # queremos que los resultados siempre sean los mismos.
        if isinstance(clave, int):
            return clave
        if isinstance(clave, str):
            # Cada letra aporta su código (ord) multiplicado por una
            # potencia de 31. Así "amor" y "roma" dan números distintos,
            # aunque tengan las mismas letras.
            numero = 0
            for letra in clave:
                numero = numero * 31 + ord(letra)
            return numero
        return hash(clave)

    def indice(self, clave):
        # El operador % (módulo) asegura que el número quede
        # entre 0 y (número de casillas - 1).
        return self.funcion_hash(clave) % len(self.casillas)

    def factor_carga(self):
        # Qué tan llena está la tabla: elementos / casillas.
        # Si crece mucho, las listas se alargan y buscar deja de ser O(1).
        return self.cuantos / len(self.casillas)

    # ------------------------------------------------------------------
    # AGREGAR
    # ------------------------------------------------------------------
    ##agregar("Ana",9)
    ##agregar("Ana",10)
    def agregar(self, clave, valor):
        # 1. Calculamos a qué casilla va la clave.
        casilla = self.casillas[self.indice(clave)]
        # 2. Si la clave ya existe, solo actualizamos su valor
        #    (igual que hace un dict de Python).
        for par in casilla:
            if par[0] == clave:
                par[1] = valor
                return

        # 3. Si no existe, la agregamos al final de la lista de esa casilla.
        casilla.append([clave, valor])
        self.cuantos += 1

        print("Factor de carga: ", self.factor_carga())
        # 4. Si la tabla ya está muy llena, la hacemos crecer.
        if self.factor_carga() > 0.75:
            print("Aplicando rehash-...")
            self.rehash()

    def rehash(self):
        # Duplicamos el número de casillas y REACOMODAMOS todo.
        # No basta con copiar las listas: al cambiar el número de casillas
        # cambia el resultado de clave % casillas, así que cada clave
        # puede caer en una casilla diferente.
        viejas = self.casillas
        self.casillas = [[] for _ in range(2 * len(viejas))]
        for casilla in viejas:
            for clave, valor in casilla:
                self.casillas[self.indice(clave)].append([clave, valor])
        # cuantos no cambia: son los mismos elementos, solo reacomodados.
        # El rehash cuesta O(n), pero ocurre muy pocas veces; en promedio
        # agregar sigue siendo O(1) (costo amortizado).

    # ------------------------------------------------------------------
    # OBTENER Y CONTIENE (búsqueda)
    # ------------------------------------------------------------------
    def obtener(self, clave):
        # Solo revisamos UNA casilla, no toda la tabla.
        casilla = self.casillas[self.indice(clave)]
        for par in casilla:
            if par[0] == clave:
                return par[1]
        return None

    def contiene(self, clave):
        casilla = self.casillas[self.indice(clave)]
        for par in casilla:
            if par[0] == clave:
                return True
        return False

    # ------------------------------------------------------------------
    # ELIMINAR
    # ------------------------------------------------------------------
    def eliminar(self, clave):
        # Mucho más sencillo que en el ABB: no hay que reacomodar nada,
        # solo quitar el par de la lista de su casilla.
        casilla = self.casillas[self.indice(clave)]
        for i in range(len(casilla)):
            if casilla[i][0] == clave:
                casilla.pop(i)
                self.cuantos -= 1
                return

    # ------------------------------------------------------------------
    # MOSTRAR
    # ------------------------------------------------------------------
    def mostrar(self):
        # Imprime cada casilla para ver dónde cayó cada clave
        # y cuáles colisionaron.
        print("Tabla con", len(self.casillas), "casillas,",
              self.cuantos, "elementos, factor de carga",
              round(self.factor_carga(), 2))
        for i in range(len(self.casillas)):
            print("  casilla", i, ":", self.casillas[i])
