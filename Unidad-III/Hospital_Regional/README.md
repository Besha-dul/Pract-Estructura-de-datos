# Sistema de gestion - Hospital Regional

### Dulce Marbella Tolentino García 
### Jeovany Cantellano Vargas 

## 1. Descripcion del proyecto

Este proyecto es una aplicacion interactiva de consola hecha en Python que simula algunas actividades de un Hospital Regional. Permite registrar pacientes, atender la cola de urgencias, asignar camas, administrar pacientes internados, registrar altas, llevar un turno de medicos y controlar insumos.

El programa fue desarrollado con estructuras de datos construidas manualmente mediante nodos, de acuerdo con las restricciones de la evaluacion.

## 2. Requisitos

- Python 3 instalado.
- Un editor de codigo, por ejemplo Visual Studio Code.
- Los cinco archivos `.py` deben permanecer en la misma carpeta.

## 3. Como ejecutar el programa

1. Descarga y descomprime la carpeta `Hospital_Regional`.
2. Abre esa carpeta en Visual Studio Code.
3. Abre una terminal en la carpeta del proyecto.
4. Ejecuta:

```bash
python main.py
```

En algunos equipos puede ser necesario utilizar:

```bash
py main.py
```

Al iniciar, el programa carga automaticamente 10 pacientes de prueba, 3 medicos y 4 insumos. No es necesario capturarlos manualmente.

## 4. Archivos del proyecto

- **main.py:** contiene el menu, las opciones del sistema, la carga de datos y la conexion entre las estructuras.
- **modelos.py:** contiene las clases Paciente, Medico y Expediente.
- **nodos.py:** contiene NodoSimple y NodoDoble.
- **estructuras.py:** contiene la matriz de camas, lista simple, lista doble, lista circular, cola y pila.
- **ordenamiento.py:** contiene dos algoritmos de ordenamiento propios y una lista enlazada temporal para generar reportes.

## 5. Estructuras de datos utilizadas

| Estructura | Uso en el hospital |
|---|---|
| Matriz bidimensional | Representa 3 pisos con 4 espacios de cama por piso. |
| Lista simplemente enlazada | Guarda el historial de pacientes dados de alta. |
| Lista doblemente enlazada | Administra a los pacientes internados y permite recorrerlos en ambos sentidos. |
| Lista circular | Organiza la rotacion de los medicos. |
| Cola FIFO | Mantiene a los pacientes que esperan atencion. |
| Pila LIFO | Controla los insumos medicos; se utiliza primero el ultimo insumo agregado. |

## 6. Algoritmos de ordenamiento

Se programaron dos algoritmos sin utilizar `sort()` ni `sorted()`:

1. **Burbuja:** ordena a los pacientes internados por edad, de menor a mayor.
2. **Seleccion:** ordena a los pacientes internados por prioridad, comenzando por prioridad 1, que representa mayor urgencia.

Los reportes se realizan sobre una copia enlazada de los pacientes internados para no cambiar el orden de la lista principal.

## 7. Flujo de trabajo

1. Los pacientes se registran en la cola de urgencias.
2. Al atender al siguiente paciente, se revisa que haya una cama disponible.
3. Se asigna el siguiente medico de la lista circular.
4. El paciente ocupa una posicion de la matriz y se agrega a la lista doble de internados.
5. Cuando recibe el alta, se libera su cama, se elimina de la lista doble y se agrega a la lista simple de altas.
6. Los insumos se consultan y utilizan desde la pila.
7. Se pueden generar reportes ordenados por edad o prioridad.

## 8. Restricciones consideradas

- Las estructuras enlazadas se construyeron mediante referencias entre nodos.
- No se utilizaron `append()`, `pop()`, `sort()` ni `sorted()` para implementar las estructuras o los algoritmos.
- No se utilizaron `collections.deque` ni `queue.Queue`.
- La matriz bidimensional utiliza listas de Python, ya que la practica permite su uso para esta estructura.
- La cola utiliza `enqueue`, `dequeue`, `peek` e `is_empty`.
- La pila utiliza `push`, `pop`, `peek` e `is_empty`.
- Se incluyen validaciones para datos numericos, camas disponibles y estructuras vacias.
- El menu principal utiliza manejo de excepciones con `try/except`.

## 9. Uso de inteligencia artificial

Se utilizó inteligencia artificial como apoyo en algunas partes de mayor dificultad, principalmente para revisar la conexión entre las estructuras de datos, orientar la implementación de los algoritmos de ordenamiento y detectar posibles errores en el programa.

La mayor parte del trabajo fue revisada y adaptada por los integrantes del equipo. La IA se utilizó como herramienta de apoyo para comprender y mejorar el código, no como sustituto del aprendizaje. Los integrantes deben revisar y comprender el funcionamiento de cada parte antes de la presentación.

## 10. Consideraciones para la demostracion

Para mostrar el funcionamiento durante la revisión:

1. Ejecutar el programa y mostrar los 10 pacientes precargados.
2. Mostrar la cola de urgencias.
3. Atender varios pacientes y comprobar la asignación de camas y médicos.
4. Mostrar la matriz y la lista doble.
5. Dar de alta a un paciente y comprobar que la cama se libera y que aparece en el historial.
6. Mostrar la rotación de médicos y la pila de insumos.
7. Ejecutar los dos reportes de ordenamiento.
8. Mostrar el recorrido inverso de la lista doble.
