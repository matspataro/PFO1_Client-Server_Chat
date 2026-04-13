# Chat Cliente-Servidor Multihilo con SQLite

Este proyecto consiste en la implementación de un sistema de chat básico utilizando el modelo cliente-servidor. La comunicación se realiza mediante Sockets TCP/IP en Python, con soporte para múltiples clientes simultáneos y persistencia de datos en una base de datos SQLite.

## Caracteristicas
* Servidor Multihilo: Capacidad de atender a varios clientes en paralelo sin bloquear la ejecución del hilo principal.
* Persistencia: Todos los mensajes recibidos se almacenan en una base de datos local denominada mensajes_chat.db.
* Modularizacion: Código organizado en funciones específicas para facilitar el mantenimiento y la legibilidad.
* Manejo de Errores: Control de excepciones para puertos ocupados, desconexiones abruptas y errores de acceso a la base de datos.
* Protocolo de Salida: El cliente termina la sesión de forma limpia al enviar la palabra clave "éxito".

## Requisitos
* Python 3.x instalado.
* El proyecto utiliza únicamente la librería estándar de Python (socket, sqlite3, threading, datetime).

## Estructura del Proyecto
* server.py: Lógica del servidor, gestión de hilos, configuración de sockets y persistencia en DB.
* client.py: Interfaz de usuario para la conexión y envío de mensajes.
* .gitignore: Archivo para excluir la base de datos local y archivos temporales de Python del repositorio.
* README.md: Documentación técnica del proyecto.

## Instrucciones de Uso

Para probar el sistema, se deben abrir dos o más terminales independientes:

### 1. Iniciar el Servidor
En la primera terminal, ejecute el servidor para que empiece a escuchar conexiones en el puerto 5000:
bash
python server.py

### 2. Iniciar el Cliente
En terminales adicionales, ejecute el script del cliente para iniciar la comunicación:
bash
python client.py

### 3. Finalizacion
* Para desconectar un cliente de forma segura, escriba "exito" en su respectiva terminal.
* Para apagar el servidor, utilice la combinación de teclas Ctrl + C en la terminal donde se está ejecutando.