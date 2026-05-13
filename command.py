from abc import ABC, abstractmethod      # importa herramientas para clases abstractas
from copy import deepcopy                # importa deepcopy para copias independientes de objetos

# PATRÓN COMMAND — Editor de texto con historial de acciones y deshacer

class Comando(ABC):                      # clase base abstracta para todos los comandos
    @abstractmethod
    def ejecutar(self):                  # método obligatorio: define qué hace el comando
        pass
    @abstractmethod
    def deshacer(self):                  # método obligatorio: define cómo revertir el comando
        pass

class EditorTexto:                       # receptor: el objeto que los comandos modifican
    def __init__(self):                  # constructor del editor
        self.contenido = ""              # el texto empieza vacío

    def escribir(self, texto):           # añade texto al contenido actual
        self.contenido += texto          # concatena el nuevo texto al existente

    def mostrar(self):                   # muestra el estado actual del editor
        print(f'📝 Contenido actual: "{self.contenido}"')  # imprime el contenido entre comillas

class EscribirComando(Comando):          # comando concreto: encapsula la acción de escribir
    def __init__(self, editor: EditorTexto, texto: str):  # recibe el editor y el texto a escribir
        self.editor = editor             # referencia al editor que será modificado
        self.texto = texto               # texto que este comando escribirá
        self._backup = ""                # guardará el estado anterior para poder deshacer

    def ejecutar(self):                  # implementa la acción de escribir
        self._backup = self.editor.contenido      # guarda el contenido actual antes de modificarlo
        self.editor.escribir(self.texto)          # escribe el nuevo texto en el editor
        print(f'✅ Escrito: "{self.texto}"')      # confirma que se escribió

    def deshacer(self):                  # implementa la reversión de la escritura
        self.editor.contenido = self._backup      # restaura el contenido al estado anterior
        print(f'↩️  Deshecho: "{self.texto}"')    # confirma que se deshizo

class GuardarComando(Comando):           # comando concreto: encapsula la acción de guardar
    def __init__(self, editor: EditorTexto, nombre_archivo="documento.txt"):  # recibe editor y nombre de archivo
        self.editor = editor             # referencia al editor cuyo contenido se guardará
        self.nombre_archivo = nombre_archivo  # nombre del archivo destino

    def ejecutar(self):                  # implementa la acción de guardar
        print(f'💾 Guardado en "{self.nombre_archivo}": "{self.editor.contenido}"')  # simula guardar en disco

    def deshacer(self):                  # el guardado no se puede revertir
        print(f'↩️  No se puede deshacer el guardado de "{self.nombre_archivo}".')   # informa que es irreversible

class GestorComandos:                    # invocador: ejecuta comandos y administra el historial
    def __init__(self):                  # constructor del gestor
        self.historial: list[Comando] = []  # lista que almacena todos los comandos ejecutados

    def ejecutar(self, comando: Comando):   # ejecuta un comando y lo guarda en el historial
        comando.ejecutar()               # delega la ejecución al comando correspondiente
        self.historial.append(comando)   # agrega el comando al historial para poder deshacerlo después

    def deshacer(self):                  # deshace el último comando ejecutado
        if not self.historial:           # verifica si hay comandos en el historial
            print("⚠️  No hay acciones para deshacer.")  # avisa si no hay nada que deshacer
            return                       # sale del método sin hacer nada
        comando = self.historial.pop()   # extrae el último comando del historial
        comando.deshacer()               # llama al método deshacer de ese comando

# — Uso —
editor = EditorTexto()                   # crea el editor de texto vacío
gestor = GestorComandos()                # crea el gestor que manejará el historial

gestor.ejecutar(EscribirComando(editor, "Hola, "))   # escribe "Hola, " y lo guarda en historial
gestor.ejecutar(EscribirComando(editor, "mundo!"))   # escribe "mundo!" y lo guarda en historial
editor.mostrar()                         # muestra: "Hola, mundo!"

gestor.ejecutar(GuardarComando(editor))  # simula guardar el archivo y lo añade al historial

gestor.deshacer()                        # deshace el guardado (irreversible, solo avisa)
gestor.deshacer()                        # deshace "mundo!" → contenido vuelve a "Hola, "
editor.mostrar()                         # muestra: "Hola, "

gestor.deshacer()                        # deshace "Hola, " → contenido vuelve a ""
editor.mostrar()                         # muestra: ""

