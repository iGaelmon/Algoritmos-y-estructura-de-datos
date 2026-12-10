#IMPLEMENTACIÓN DE TABLA HASH PARA BÚSQUEDA RÁPIDA DE PACIENTES POR DNI
#CADA BUCKET RESUELVE COLISIONES CON UNA LISTA DOBLEMENTE ENLAZADA
#CADA REGISTRO GUARDA ADEMÁS SU PROPIO HISTORIAL DE CONSULTAS (lista_dl.py)

from lista_dl import lista_historial

#NODO QUE REPRESENTA UN PACIENTE DENTRO DE UN BUCKET DE LA TABLA HASH
class nodo_bucket:
    def __init__(self, dni, nombre, edad):
        self.dni = dni
        self.nombre = nombre
        self.edad = edad
        #CADA PACIENTE TIENE SU PROPIO HISTORIAL DE CONSULTAS PASADAS
        self.historial = lista_historial()
        #PUNTEROS PARA RESOLVER COLISIONES DENTRO DEL MISMO BUCKET
        self.anterior = None
        self.siguiente = None


class tabla_hash:
    def __init__(self, tamano=50):
        #TAMAÑO FIJO DE LA TABLA (CANTIDAD DE BUCKETS)
        self.tamano = tamano
        #CADA POSICIÓN INICIA VACÍA (None), SE LLENARÁ CON NODOS ENLAZADOS SI HAY COLISIÓN
        self.tabla = [None] * self.tamano

    #FUNCIÓN HASH: CONVIERTE EL DNI EN UN ÍNDICE VÁLIDO DENTRO DE LA TABLA
    def funcion_hash(self, dni):
        #CONVERTIMOS A ENTERO POR SI EL DNI LLEGA COMO STRING
        return int(dni) % self.tamano

    #REGISTRAR UN NUEVO PACIENTE EN LA TABLA HASH
    def insertar(self, dni, nombre, edad):
        indice = self.funcion_hash(dni)
        nuevo = nodo_bucket(dni, nombre, edad)

        #SI EL BUCKET ESTÁ VACÍO, EL NUEVO NODO ES EL PRIMERO
        if self.tabla[indice] is None:
            self.tabla[indice] = nuevo
        else:
            #SI YA HAY UN PACIENTE (COLISIÓN), INSERTAMOS AL INICIO DE LA LISTA ENLAZADA
            nuevo.siguiente = self.tabla[indice]
            self.tabla[indice].anterior = nuevo
            self.tabla[indice] = nuevo

        return nuevo

    #BUSCAR UN PACIENTE POR SU DNI (RECORRE LA LISTA DEL BUCKET SI HAY COLISIONES)
    def buscar(self, dni):
        indice = self.funcion_hash(dni)
        actual = self.tabla[indice]

        while actual is not None:
            if actual.dni == dni:
                return actual
            actual = actual.siguiente

        #SI NO ENCUENTRA NADA, EL PACIENTE NO ESTÁ REGISTRADO
        return None

    #ELIMINAR UN PACIENTE DE LA TABLA (POR SI SE NECESITA DAR DE BAJA UN REGISTRO)
    def eliminar(self, dni):
        nodo = self.buscar(dni)
        if nodo is None:
            return False

        indice = self.funcion_hash(dni)

        #SI TIENE ANTERIOR, LO RECONECTAMOS CON EL SIGUIENTE
        if nodo.anterior is not None:
            nodo.anterior.siguiente = nodo.siguiente
        else:
            #SI NO TIENE ANTERIOR, ES LA CABEZA DEL BUCKET: ACTUALIZAMOS LA TABLA
            self.tabla[indice] = nodo.siguiente

        #SI TIENE SIGUIENTE, LO RECONECTAMOS CON EL ANTERIOR
        if nodo.siguiente is not None:
            nodo.siguiente.anterior = nodo.anterior

        return True

    #REGISTRAR UNA NUEVA ATENCIÓN EN EL HISTORIAL DE UN PACIENTE YA EXISTENTE
    def registrar_atencion(self, dni, prioridad, sintomas):
        nodo = self.buscar(dni)
        if nodo is None:
            print(f"-----------NO EXISTE PACIENTE CON DNI {dni}-----------")
            return False
        nodo.historial.agregar(prioridad, sintomas)
        return True

    #MOSTRAR EL ESTADO GENERAL DE LA TABLA (ÚTIL PARA DEPURAR COLISIONES)
    def mostrar_tabla(self):
        for i, bucket in enumerate(self.tabla):
            if bucket is not None:
                print(f"Índice {i}:")
                actual = bucket
                while actual is not None:
                    print(f"   DNI {actual.dni} - {actual.nombre}")
                    actual = actual.siguiente
