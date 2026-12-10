#IMPLEMENTAR MAX HEAP EN NODOS
#IMPORTAR EL COPY
import copy as cp
class paciente:
    def __init__(self,nombre,dni,edad,prioridad,sintomas):
        self.nombre=nombre
        self.dni=dni
        self.edad=edad
        self.prioridad=prioridad
        self.sintomas=sintomas
    #PUNTEROS DE CADA NODO DEL ÁRBOL
        #PUNTERO DE LA IZQUIERDA DEL PADRE (ÚTIL PARA BAJAR EL NODO)
        self.izquierda=None
        #PUNTERO DE LA DERECHA DEL PADRE (ÚTIL PARA BAJAR EL NODO)
        self.derecha=None
        #PADRE DEL NODO (ÚTIL PARA SUBIR EL NODO)
        self.padre=None
#CREAMOS EL ÁRBOL DE MAX HEAP
class arbol_mh:
    def __init__(self):
        self.raiz=None
    def registrar(self,nombre,dni,edad,prioridad,sintomas):
        p=paciente(nombre,dni,edad,prioridad,sintomas)
        #SI LA RAIZ ESTÁ VACÍA INGRESAMOS AL PRIMER VALOR 
        if self.raiz is None:
            self.raiz=p
        else:
            self.ramificar(self.raiz,p)
#VAMOS A INSERTAR EL NODO CON REFERENCIA A SU PADRE Y SU VALOR
#TRADUCIDO AL PROBLEMA, LA PRIORIDAD SE INSERTA COMPARADA A OTRAS PRIORIDADES        
    def ramificar(self,nodo,nuevo):
    #SI LA IZQUIERDA DEL NODO DE ARRIBA ESTÁ VACÍA INSERTAR
        if nodo.izquierda is None:
            #SE GUARDA EN LA IZQUIERDA DE LA CABEZA
            nodo.izquierda =nuevo
            #SE GUARDA LA CABEZA COMO SU PADRE (MOMENTÁNEAMENTE)
            nuevo.padre=nodo
            #SE VERIFICA CON SUBIR SI SE CUMPLE LA JERARQUÍA DE PRIORIDAD
            self.subir(nuevo)
    #SI LA DERECHA DEL NODO DE ARRIBA ESTÁ VACÍA INSERTAR
        elif nodo.derecha is None:
            #SE GUARDA EN LA DERECHA DE LA CABEZA
            nodo.derecha=nuevo
            #SE GUARDA LA CABEZA COMO SU PADRE(MOMENTÁNEAMENTE)
            nuevo.padre=nodo
            #SE VERIFICA CON SUBIR SI SE CUMPLE LA JERARQUÍA DE PRIORIDAD
            self.subir(nuevo)
        #EN CASO NO SE CUMPLA,SEGUIMOS BAJANDO POR EL LADO CON MENOR ALTURA
        else:
            #SI EL LADO IZQUIERDO DEL NODO TIENE MENOR O IGUAL ALTURA AL LADO DERECHO, BAJAMOS POR AHÍ
            if self.altura(nodo.izquierda)<=self.altura(nodo.derecha):
                self.ramificar(nodo.izquierda,nuevo)
            else:
            #SI NO BAJAMOS POR EL LADO DERECHO
                self.ramificar(nodo.derecha,nuevo)
                
#CREAMOS AHORA LA FUNCIÓN PARA SUBIR LOS NODOS EN BASE A LA JERARQUÍA DEL ÁRBOL, TAMBIÉN LLAMADA HEAPIFY
    def subir(self,nodo):
        #MIENTRAS QUE EL PADRE NO SEA NONE(CASO DE LA RAÍZ) Y LA PRIORIDAD DEL HIJO SEA MAYOR A LA DEL PADRE
        while nodo.padre is not None and nodo.prioridad>nodo.padre.prioridad:
            #CAMBIAR AL NODO HIJO POR EL PADRE
            self.intercambiar(nodo,nodo.padre)
            #DEFINIMOS AL NODO POR SU PADRE(CUANDO CAMBIA) PARA VER SI PUEDE SEGUIR SUBIENDO POR EL WHILE
            nodo=nodo.padre
#DEFINIMOS UNA FUNCIÓN QUE CAMBIE LOS VALORES DE LOS NODOS, NO LOS NODOS NI SUS ENLACES
    def intercambiar(self,a,b):
        #INTERCAMBIAMOS CADA PARÁMETRO DE LOS NODOS
        a.nombre, b.nombre = b.nombre, a.nombre
        a.dni, b.dni = b.dni, a.dni
        a.edad, b.edad = b.edad, a.edad
        a.prioridad, b.prioridad = b.prioridad, a.prioridad
        a.sintomas, b.sintomas = b.sintomas, a.sintomas
#PARA SABER LA ALTURA DEL NODO TENEMOS QUE HALLAR EL MÁXIMO VALOR DE SU ALTURA + 1, ESTE 1 SIGNIFICA EL NIVEL    
    def altura(self,nodo):
        #SI LOS NODOS ASIGNADOS NO EXISTEN, SIGNIFICA QUE HAY 0 NIVELES
        if nodo is None:
            return 0
        else:
            #SI NO, SE HALLA EL MÁXIMO COMPARANDO LA DERECHA E IZQUIERDA Y LUEGO SE LE SUMA 1, QUE SIGNIFICA EL NIVEL QUE SE HA BAJADO
            return 1+ max(self.altura(nodo.izquierda),self.altura(nodo.derecha))
#CREAMOS LA FUNCIÓN PARA EXTRAR LA RAÍZ O MEJOR DICHO AL PACIENTE CON MAYOR PRIORIDAD
    def atender(self):
        if self.raiz is None:
            print("-----------NO HAY PACIENTES PARA ATENDER-----------")
            return None
        #GUARDAMOS AL PACIENTE ATENDIDO
        atendido=cp.copy(self.raiz)
        #CASO EN EL QUE SOLO HAYA UN PACIENTE (O SEA QUE AL ATENDERLO EL ÁRBOL SE VUELVE VACÍO)
        if self.raiz.derecha is None and self.raiz.izquierda is None:
            print("-----------ÚLTIMO PACIENTE ATENDIDO--------------")
            #SE LIMPIA LA RAMA PARA LOS NUEVOS PACIENTES
            self.raiz = None
            return atendido
        else:
            #YA INTERCAMBIARMOS AL ÚLTIMO CON LA RAÍZ EN CUANTO A DATOS
            ultimo=self.ultimo()
            self.intercambiar(self.raiz,ultimo)
        #A CONTINUACIÓN, TOCA ELIMINAR EL ÚLTIMO NODO
        if ultimo.padre.derecha is None:
            ultimo.padre.izquierda=None
        else:
            ultimo.padre.derecha =None
        #EN REALIDAD NO ES NECESARIO PORQUE YA SE DESCONECTÓ AL PADRE DEL HIJO PERO LA MEMORIA DE PYTHON NO LIBERA LA MEMORIA AL VER UNA REFERENCIA ACTIVA
        ultimo.padre=None
        
        #AHORA CORRESPONDE BAJAR AL ÚLTIMO HACIA SU VERDADERA POSICIÓN
        #COMO EL ULTIMO AHORA ES EL PRIMERO TOCA USAR LA SELF.RAIZ
        self.bajar(self.raiz)
        
        return atendido
        
#CÓDIGO PARA ENCONTRAR EL ÚLTIMO NODO
    def ultimo(self):
        nodo=self.raiz
        #ESTE INICIA LA ITERACIÓN PARA QUE VAYAN BAJANDO
        while True:
            #SI NO TIENE HIJOS ESTE ES EL ÚLTIMO NODO
            if nodo.izquierda is None:
                return nodo
            #SI EL NODO DE LA DERECHA ESTÁ VACÍO, DEVUELVE EL DE LA IZQUIERDA, QUE POR CONDICIÓN ANTERIOR NO PUEDE ESTAR VACÍO
            if nodo.derecha is None:
                return nodo.izquierda
            #SI NINGUNO DE LOS DOS ESTÁ VACÍO, SE COMPARAN LAS ALTURAS
            alt_izq=self.altura(nodo.izquierda)
            alt_der=self.altura(nodo.derecha)
            #SI LA ALTURA DE LA RAMA IZQUIERDA ES MAS GRANDE (ARBOL DESBALANCEADO) EL NODO SE VA PARA LA IZQUIERDA
            if alt_izq>alt_der:
                nodo=nodo.izquierda
                #SI LA ALTURA DE LA RAMA DERECHA ESTÁ IGUAL SE VA POR LA DERECHA
            else:
                nodo=nodo.derecha
#CÓDIGO PARA BAJAR EL NODO, TAMBIÉN CONOCIDO COMO HEAPIFY DOWN
    def bajar(self,nodo):
        while True:
            #SE ASUME QUE EL MAYOR ES EL NODO
            mayor=nodo
            #AHORA COMPARAMOS A LA RAÍZ CON SUS LADOS: IZQUIERDA Y DERECHA
            #SI EXISTE LA IZQUIERDA Y ES MAYOR SU PRIORIDAD LO LLAMAMOS EL MAYOR
            if nodo.izquierda is not None and nodo.izquierda.prioridad> mayor.prioridad:
                mayor=nodo.izquierda
            #SI EXISTE LA DERECHA Y ES MAYOR A SU PRIORIDAD LO LLAMAMOS EL MAYOR
            if nodo.derecha is not None and nodo.derecha.prioridad>mayor.prioridad:
                mayor=nodo.derecha
            #SI EL NODO MAYOR ES EL MISMO NO HACEMOS NADA
            if mayor ==nodo:
                break
            #INTERCAMBIAMOS AHORA SÍ
            self.intercambiar(nodo,mayor)
            nodo=mayor


        
        
        
        
        
        
        
        
        
        
        