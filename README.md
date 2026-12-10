# Sistema de triaje hospitalario y registro de clientes

Proyecto desarrollado en **Python** para el curso **Algoritmos y Estructuras de Datos** de la Universidad del Pacífico.

## Descripción

El proyecto tiene dos partes:

1. **Triaje hospitalario:** un sistema que atiende a los pacientes según su nivel de riesgo, de modo que el paciente más grave se atiende primero.
2. **Registro de clientes:** un sistema para guardar clientes con su historial y consultarlos de forma rápida.

## Estructuras de datos utilizadas

| Estructura | Dónde se usa | Para qué sirve |
|---|---|---|
| **Cola de prioridad (max heap)** | Triaje | Atender siempre primero al paciente de mayor riesgo |
| **Tabla hash (clave: DNI)** | Registro de clientes | Buscar un cliente de forma eficiente por su DNI |
| **Lista doblemente enlazada** | Historial de clientes | Navegar el historial hacia adelante y hacia atrás |

## Funcionalidades

- Registrar pacientes con su nivel de prioridad y atenderlos en orden de riesgo.
- Registrar clientes y buscarlos por DNI.
- Recorrer el historial de un cliente en ambas direcciones.
- [Agrega aquí otras funciones que hayas implementado]

## Cómo ejecutarlo

1. Instala Python o usar un IDE que tenga a python.
2. Descarga o clona este repositorio.
3. Ejecuta el archivo principal:

```bash
python [nombre_del_archivo].py
```

## Qué aprendí

- Implementar un max heap y usarlo como cola de prioridad en un caso real.
- Elegir la estructura de datos adecuada según el problema (búsqueda rápida vs. navegación).
- Organizar el código en módulos claros y fáciles de mantener.

## Autor

**Gabriel Castillo**, estudiante de Ingeniería de la Información, Universidad del Pacífico.
Contacto: gcastillom1805@gmail.com
