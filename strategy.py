from abc import ABC, abstractmethod      # importa herramientas para clases abstractas
import time                              # importa módulo para medir tiempos de ejecución

# PATRÓN STRATEGY — Algoritmos de ordenamiento intercambiables

class EstrategiaOrdenamiento(ABC):       # clase base abstracta para todas las estrategias
    @abstractmethod
    def ordenar(self, lista: list) -> list:  # método obligatorio que cada estrategia debe implementar
        pass

class BurbujaSort(EstrategiaOrdenamiento):   # estrategia concreta: algoritmo burbuja
    def ordenar(self, lista: list) -> list:  # implementa el método abstracto
        arr = lista.copy()                   # copia la lista para no modificar la original
        n = len(arr)                         # guarda el tamaño de la lista
        for i in range(n):                   # recorre la lista n veces
            for j in range(0, n - i - 1):   # en cada pasada, el mayor elemento "sube" al final
                if arr[j] > arr[j + 1]:     # si el elemento actual es mayor que el siguiente
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]  # los intercambia
        return arr                           # devuelve la lista ordenada

class QuickSort(EstrategiaOrdenamiento):     # estrategia concreta: algoritmo quicksort
    def ordenar(self, lista: list) -> list:  # implementa el método abstracto
        arr = lista.copy()                   # copia la lista para no modificar la original
        self._quicksort(arr, 0, len(arr) - 1)  # llama al método recursivo con índices inicial y final
        return arr                           # devuelve la lista ordenada

    def _quicksort(self, arr, low, high):    # método recursivo que ordena por secciones
        if low < high:                       # condición base: si la sección tiene más de un elemento
            pi = self._partition(arr, low, high)   # obtiene el índice del pivote ya ubicado
            self._quicksort(arr, low, pi - 1)      # ordena recursivamente la mitad izquierda
            self._quicksort(arr, pi + 1, high)     # ordena recursivamente la mitad derecha

    def _partition(self, arr, low, high):    # divide la sección usando el último elemento como pivote
        pivot = arr[high]                    # el pivote es el último elemento de la sección
        i = low - 1                          # índice del elemento más pequeño encontrado
        for j in range(low, high):           # recorre la sección sin incluir el pivote
            if arr[j] <= pivot:              # si el elemento actual es menor o igual al pivote
                i += 1                       # avanza el índice de menores
                arr[i], arr[j] = arr[j], arr[i]   # coloca el elemento en la zona de menores
        arr[i + 1], arr[high] = arr[high], arr[i + 1]  # coloca el pivote en su posición final
        return i + 1                         # devuelve el índice donde quedó el pivote

class PythonSort(EstrategiaOrdenamiento):    # estrategia concreta: usa el Timsort nativo de Python
    def ordenar(self, lista: list) -> list:  # implementa el método abstracto
        return sorted(lista)                 # usa la función built-in de Python, la más eficiente

class Ordenador:                             # contexto: usa una estrategia sin saber cómo funciona internamente
    def __init__(self, estrategia: EstrategiaOrdenamiento):  # recibe la estrategia inicial
        self._estrategia = estrategia        # guarda la estrategia activa

    def set_estrategia(self, estrategia: EstrategiaOrdenamiento):  # permite cambiar la estrategia en tiempo de ejecución
        self._estrategia = estrategia        # reemplaza la estrategia actual por la nueva

    def ordenar(self, datos):                # ejecuta el ordenamiento con la estrategia activa
        inicio = time.perf_counter()         # marca el tiempo de inicio
        resultado = self._estrategia.ordenar(datos)   # delega el ordenamiento a la estrategia activa
        fin = time.perf_counter()            # marca el tiempo de fin
        nombre = self._estrategia.__class__.__name__  # obtiene el nombre de la estrategia usada
        print(f"[{nombre}] Resultado: {resultado[:5]}... | Tiempo: {(fin-inicio)*1000:.3f}ms")  # muestra resultado y tiempo
        return resultado                     # devuelve la lista ordenada

# — Uso —
import random                               # importa módulo para generar números aleatorios
datos = random.sample(range(1, 50), 10)     # genera 10 números únicos aleatorios entre 1 y 49
print(f"Original: {datos}\n")               # muestra la lista desordenada

ordenador = Ordenador(BurbujaSort())        # crea el ordenador con estrategia burbuja
ordenador.ordenar(datos)                    # ordena con burbuja y muestra tiempo

ordenador.set_estrategia(QuickSort())       # cambia la estrategia a quicksort sin tocar nada más
ordenador.ordenar(datos)                    # ordena con quicksort y muestra tiempo

ordenador.set_estrategia(PythonSort())      # cambia la estrategia a Timsort nativo
ordenador.ordenar(datos)                    # ordena con Timsort y muestra tiempo

