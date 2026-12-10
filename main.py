#PROGRAMA PRINCIPAL: INTEGRA EL MAX HEAP (PRIORIDAD), LA TABLA HASH (BÚSQUEDA POR DNI)
#Y EL HISTORIAL DE CONSULTAS (LISTA DOBLEMENTE ENLAZADA)
#SECUENCIA: REGISTRAR PACIENTE -> ATENDER AL DE MAYOR PRIORIDAD -> MOSTRAR SU HISTORIAL AL DOCTOR

from tabla_hash import tabla_hash

#IMPORTAMOS LA CLASE DEL ÁRBOL MAX HEAP DESDE SU ARCHIVO
#(RENOMBRA TU ARCHIVO A max_heap.py PARA QUE ESTE IMPORT FUNCIONE TAL CUAL)
from max_heap import arbol_mh


#CREAMOS LAS DOS ESTRUCTURAS PRINCIPALES DEL SISTEMA
cola_prioridad = arbol_mh()   # MAX HEAP: decide A QUIÉN atender primero
registro_pacientes = tabla_hash()  # TABLA HASH: guarda identidad + historial por DNI


#--------------------------------------------------------------
#FUNCIÓN PARA REGISTRAR UN PACIENTE NUEVO EN AMBAS ESTRUCTURAS
#--------------------------------------------------------------
def registrar_paciente(nombre, dni, edad, prioridad, sintomas):
    #1. SE INSERTA EN EL MAX HEAP (define el orden de atención por prioridad)
    cola_prioridad.registrar(nombre, dni, edad, prioridad, sintomas)

    #2. SI EL PACIENTE NO EXISTE EN LA TABLA HASH, SE CREA SU FICHA
    if registro_pacientes.buscar(dni) is None:
        registro_pacientes.insertar(dni, nombre, edad)

    #3. SE REGISTRA ESTA CONSULTA EN SU HISTORIAL (independiente del heap)
    registro_pacientes.registrar_atencion(dni, prioridad, sintomas)

    print(f"-----------PACIENTE {nombre} REGISTRADO (DNI {dni})-----------")


#--------------------------------------------------------------
#FUNCIÓN PARA ATENDER AL PACIENTE DE MAYOR PRIORIDAD Y MOSTRAR SU HISTORIAL
#--------------------------------------------------------------
def atender_siguiente():
    #1. SACAMOS AL PACIENTE DE MAYOR PRIORIDAD DEL MAX HEAP
    atendido = cola_prioridad.atender()

    if atendido is None:
        return  # YA SE IMPRIMIÓ EL MENSAJE DE "NO HAY PACIENTES" DENTRO DE atender()

    print(f"\n===========================================")
    print(f"PACIENTE ATENDIDO: {atendido.nombre} (DNI {atendido.dni})")
    print(f"Edad: {atendido.edad} | Prioridad: {atendido.prioridad}")
    print(f"Síntomas de esta consulta: {atendido.sintomas}")
    print(f"===========================================")

    #2. BUSCAMOS SU FICHA EN LA TABLA HASH PARA MOSTRAR SU HISTORIAL COMPLETO AL DOCTOR
    ficha = registro_pacientes.buscar(atendido.dni)

    if ficha is not None:
        print(f"\nHistorial de consultas de {ficha.nombre}:")
        ficha.historial.mostrar()
    else:
        print("\n(No se encontró historial para este paciente)")


#--------------------------------------------------------------
#MENÚ PRINCIPAL DE PRUEBA
#--------------------------------------------------------------
if __name__ == "__main__":
    rpta = "SI"
    while rpta.upper() == "SI":
        print("\n1. Registrar paciente")
        print("2. Atender siguiente paciente (mayor prioridad)")
        print("3. Salir")
        opcion = input("Elige una opción: ")

        if opcion == "1":
            nombre = input("Nombre del paciente: ")
            dni = int(input("DNI del paciente: "))
            edad = int(input("Edad del paciente: "))
            prioridad = int(input("Prioridad de atención (1-10): "))
            sintomas = input("Síntomas principales: ")
            registrar_paciente(nombre, dni, edad, prioridad, sintomas)

        elif opcion == "2":
            atender_siguiente()

        elif opcion == "3":
            rpta = "NO"
            print("Cerrando el sistema...")

        else:
            print("Opción no válida.")
