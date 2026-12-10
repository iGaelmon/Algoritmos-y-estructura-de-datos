#IMPLEMENTACIÓN DE LISTA DOBLEMENTE ENLAZADA
#SE USA PARA EL HISTORIAL DE ATENCIONES DE UN PACIENTE (POR DNI)
#PERMITE RECORRER LAS CONSULTAS HACIA ADELANTE (MÁS RECIENTE) Y HACIA ATRÁS (MÁS ANTIGUA)
"""
IMPORTAMOS EL DATETIME FROM DATETIMES, PORQUE QUEREMOS SABER LA FECHA, EN CASO NO RECIBIRLA MEDIANTE INPUT,
LA CONSEGUIREMOS A TRAVÉS DE UNA FUNCIÓN PROVENIENTE DE PYTHON LLAMADA DATETIME, ESTO ES POR PRACTICIDAD|
"""
from datetime import datetime

"""
LA CLASE DEL NODO QUE IRÁ EN EL HISTORIAL SOLO TOMARÁ LOS PARÁMETROS PRIORIDAD Y SÍNTOMAS DEL NODO(NO TOMA NI SU NOMBRE
NI SU DNI), ESTO PORQUE JUSTAMENTE SERÁ LA TABLA HASH LA QUE AVERIGUARÁ A QUIÉN LE PERTENECEN LOS DATOS BASADO EN SU DNI
QUE DARÁ SU NOMBRE
"""
class nodo_historial:
    def __init__(self, prioridad, sintomas, fecha=None):
        self.prioridad = prioridad
        self.sintomas = sintomas
        #SI NO SE PASA FECHA, SE TOMA LA FECHA Y HORA ACTUAL DE LA ATENCIÓN
        self.fecha = fecha if fecha is not None else datetime.now()
        #PUNTERO AL NODO ANTERIOR (CONSULTA MÁS ANTIGUA)
        #ESTE FUNCIONARÍA COMO UN SELF.FLECHA
        self.anterior = None
        #ES FUNCIONARÍA COMO UN SELF.FLECHA PERO INVERTIDO
        #PUNTERO AL NODO SIGUIENTE (CONSULTA MÁS RECIENTE)
        self.siguiente = None


class lista_historial:
    def __init__(self):
        """
        LA LISTA DE HISTORIAL ES UNA LISTA DOBLEMENTE ENLAZADA, PARA QUE ESTE DOBLEMENTE ENLAZADA, ESTA VA A TENER
        UN "SELF.LISTA" POR AMBOS LADOS, EN ESTE CASO SE REPRESENTAN COMO CABEZA Y COLA, EN OTRAS PALABRAS, LA LISTA
        SE RECORRE POR AMBOS LADOS CON CADA UNO SU SELF.LISTA, ASI SE LOGRA QUE LOS NODOS APUNTEN ATRAS Y ADELANTE 
        """
        #CABEZA: APUNTA A LA CONSULTA MÁS ANTIGUA (ES COMO EL SELF.LISTA AL PRINCIPIO)
        self.cabeza = None
        #COLA: APUNTA A LA CONSULTA MÁS RECIENTE (ÚTIL PARA INSERTAR RÁPIDO AL FINAL) (SELF.LISTA EN CUALQUIER LISTA ENLAZADA)
        self.cola = None
        #CONTADOR DE CONSULTAS REGISTRADAS
        self.total = 0

    #AGREGAMOS UNA NUEVA CONSULTA AL FINAL DE LA LISTA (LA MÁS RECIENTE)
    def agregar(self, prioridad, sintomas, fecha=None):
        nuevo = nodo_historial(prioridad, sintomas, fecha)

        #SI LA LISTA ESTÁ VACÍA, EL NUEVO NODO ES CABEZA Y COLA A LA VEZ
        #BASTA QUE UNA DE LAS DOS (COLA O CABEZA) ESTE VACÍA PARA SABER QUE ESTÁ VACÍA
        if self.cola is None:
            #IGUALAMOS AMBOS AL NUEVO NODO QUE ESTÁ SIENDO COLOCADO
            self.cabeza = nuevo
            self.cola = nuevo
        #SI LA LISTA DOBLE-ENLAZADA ESTA LLENA
        else:
            #ENLAZAMOS EL NUEVO NODO DESPUÉS DE LA COLA ACTUAL
            #ENLAZAMOS EL NUEVO CON ACTUAL RECIENTE POR LA DERECHA
            nuevo.anterior = self.cola
            #ENLAZAMOS AL ACTUAL RECIENTE CON EL NUEVO POR SU LADO IZQUIERDO
            self.cola.siguiente = nuevo
            #LA NUEVA COLA PASA A SER EL NODO RECIÉN INSERTADO
            self.cola = nuevo
        #LLEVAMOS LA CUENTA DE LAS TOTAL DE CONSULTAS DE ESE PACIENTE(CADA VEZ QUE SE INVOCA A LA FUNCION AGREGAR)
        self.total += 1
        #POR SI INMEDIATAMENTE DESPUES DE AGREGARLO SE QUISIERA SABER SABER ALGÚN DATO DEL NUEVO, LO PODEMOS RETORNAR
        return nuevo

    #RECORRER DE MÁS ANTIGUA A MÁS RECIENTE
    """
    COMENZAMOS CON EL SELF.CABEZA, QUE REPRESENTA AL MÁS ANTIGUO DE LA LISTA DOBLEMENTE ENLAZADA, DESPUÉS VAMOS 
    RECORRIENDO CON LA FLECHA DEL NODO SIGUIENTE, QUE APUNTA AL NODO QUE ESTÁ DESPUÉS EN TIEMPO
    """
    def listar_ascendente(self):
        resultado = []
        actual = self.cabeza
        while actual is not None:
            resultado.append(actual)
            actual = actual.siguiente
        return resultado

    #RECORRER DE MÁS RECIENTE A MÁS ANTIGUA
    """
    COMENZAMOS CON EL SELF.COLA,QUE REPRESENTA AL MÁS RECIENTE DE LA LISTA DOBLEMENTE ENLAZADA, DESPUÉS VAMOS
    RECORRIENDO CON LA FLECHA DEL NODO ANTERIOR, QUE APUNTA AL NODO QUE ESTA ANTES DE TIEMPO
    """
    def listar_descendente(self):   
        resultado = []
        actual = self.cola
        while actual is not None:
            resultado.append(actual)
            actual = actual.anterior
        return resultado
    """
    ESTA FUNCIÓN PERMITE MOSTRAR EL HISTORIAL DEL PACIENTE PARA EL DOCTOR, EN ESTE CASO, PARTE DESDE
    LA ÚLTIMA CONSULTA Y RECORRE LA LISTA HASTA LLEGAR A LA CONSULTA MÁS ANTIGUA
    LO QUE ES EL CASO MÁS COMÚN DENTRO DE LAS CONSULTAS PARA PACIENTES
    """
    #MOSTRAR EL HISTORIAL DE FORMA LEGIBLE (DE MÁS RECIENTE A MÁS ANTIGUA)
    def mostrar(self):
        #SI EL SELF.CABEZA ES NONE SIGNIFICA QUE ESTÁ VACÍO: ES UN PACIENTE NUEVO
        if self.cabeza is None:
            print("HISTORIAL DE CONSULTAS VACÍO")
            return
        #FOR CADA REGISTRO QUE ESTÉ EN LA LISTA EN ORDEN DESCENDENTE
        for registro in self.listar_descendente():
            #VAMOS A CONVERTIR LA FECHA DEL NODO DENTRO DE LA LISTA A UN TEXTO PARA QUE SE VEA MEJOR
            #DEFINIMOS UN PATRÓN DE DÍA/MES/AÑO/ HORA:MINUTOS
            fecha_str = registro.fecha.strftime("%d/%m/%Y %H:%M")
            print("Fecha de atención: ",fecha_str,
                  "Prioridad: ",registro.prioridad, "Síntomas registrados: ",registro.sintomas)
