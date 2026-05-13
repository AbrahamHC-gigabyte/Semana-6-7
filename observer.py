from abc import ABC, abstractmethod  # importa las herramientas para clases abstractas

# PATRÓN OBSERVER — Sistema de notificaciones para un chat

class Observador(ABC):                                    # clase base abstracta para todos los observadores
    @abstractmethod
    def actualizar(self, evento, mensaje):                # método obligatorio que cada observador debe implementar
        pass

class Usuario(Observador):                               # observador concreto: recibe las notificaciones
    def __init__(self, nombre):                          # constructor que inicializa el usuario
        self.nombre = nombre                             # nombre visible del usuario
        self.mensajes = []                               # historial de mensajes recibidos

    def actualizar(self, evento, mensaje):               # implementa el método abstracto
        self.mensajes.append(mensaje)                    # guarda el mensaje en su historial
        print(f"[{self.nombre}] Notificación ({evento}): {mensaje}")  # muestra la notificación en pantalla

class CanalChat:                                         # sujeto: administra suscriptores y lanza notificaciones
    def __init__(self, nombre):                          # constructor del canal
        self.nombre = nombre                             # nombre del canal (ej: "General")
        self._suscriptores = []                          # lista de usuarios suscritos al canal

    def suscribir(self, usuario: Usuario):               # agrega un usuario a la lista de suscriptores
        self._suscriptores.append(usuario)               # a partir de aquí recibirá todas las notificaciones

    def desuscribir(self, usuario: Usuario):             # elimina un usuario de la lista de suscriptores
        self._suscriptores.remove(usuario)               # a partir de aquí deja de recibir notificaciones

    def notificar(self, evento, mensaje):                # recorre todos los suscriptores y les envía la notificación
        for u in self._suscriptores:                     # itera sobre cada usuario suscrito
            u.actualizar(evento, mensaje)                # llama al método actualizar de cada uno

    def enviar_mensaje(self, remitente, texto):          # simula que un usuario envía un mensaje al canal
        print(f"\n💬 [{self.nombre}] {remitente}: {texto}")          # muestra el mensaje en el canal
        self.notificar("nuevo_mensaje", f"{remitente} dijo: '{texto}'")  # notifica a todos los suscriptores

    def anunciar_ingreso(self, usuario_nombre):          # notifica a todos que alguien nuevo se unió
        self.notificar("ingreso", f"{usuario_nombre} se unió al canal.")  # dispara evento de ingreso

# — Uso —
canal = CanalChat("General")                             # crea el canal llamado "General"
ana   = Usuario("Ana")                                   # crea usuario Ana
luis  = Usuario("Luis")                                  # crea usuario Luis
maria = Usuario("María")                                 # crea usuario María

canal.suscribir(ana)                                     # Ana empieza a recibir notificaciones
canal.suscribir(luis)                                    # Luis empieza a recibir notificaciones
canal.suscribir(maria)                                   # María empieza a recibir notificaciones

canal.anunciar_ingreso("Carlos")                         # notifica a Ana, Luis y María que Carlos ingresó
canal.enviar_mensaje("Ana", "Hola a todos!")             # Ana envía mensaje, Luis y María son notificados

canal.desuscribir(luis)                                  # Luis abandona el canal, ya no recibirá nada
canal.enviar_mensaje("María", "Luis ya no está aquí")    # solo Ana y María reciben esta notificación
