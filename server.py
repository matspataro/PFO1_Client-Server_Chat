import socket
import sqlite3
import threading
from datetime import datetime

# Configuración global 
HOST = "localhost"
PORT = 5000
DB_NAME = "mensajes_chat.db"

# Función para inicializar la base de datos SQLite y crear la tabla si no existe
def inicializar_db():
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        # Definición de la tabla según la consigna
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        ''')
        conn.commit()
        conn.close()
        print("Base de datos inicializada correctamente.")
    except sqlite3.Error as e:
        print(f"Error crítico: No se pudo acceder a la DB. {e}")
        exit(1)

# Función para guardar un mensaje en la base de datos
def guardar_mensaje(contenido, ip_cliente):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    try:
        conn = sqlite3.connect(DB_NAME)
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO mensajes (contenido, fecha_envio, ip_cliente) VALUES (?, ?, ?)",
            (contenido, timestamp, ip_cliente)
        )
        conn.commit()
        conn.close()
        return timestamp
    except sqlite3.Error as e:
        print(f"Error al guardar en DB: {e}")
        return None

# Función para manejar la comunicación con cada cliente
def manejar_cliente(conn, addr):
    ip_cliente = addr[0]
    print(f"Nueva Conexión - Cliente conectado desde {ip_cliente}")

    try:
        with conn:
            while True:
                data = conn.recv(1024).decode("utf-8")
                
                if not data:
                    break
                
                print(f"Mensaje - {ip_cliente} dice: {data}")

                ts = guardar_mensaje(data, ip_cliente)

                # Respuesta obligatoria según consigna
                respuesta = f"Mensaje recibido: {ts}"
                conn.sendall(respuesta.encode("utf-8"))

    except Exception as e:
        print(f"Error de comunicación con {ip_cliente}: {e}")
    finally:
        print(f"Conexión cerrada con {ip_cliente}")

# Función principal para iniciar el servidor
def iniciar_servidor():
    inicializar_db()

    try:
        # Crea el socket
        server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Configuración para reutilizar el puerto inmediatamente tras cerrar
        server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        
        # Vincula socket al host y puerto
        server_socket.bind((HOST, PORT))
        
        # Escucha conexiones
        server_socket.listen(5)
        print(f"Escuchando en {HOST}:{PORT}...")

        while True:
            # Acepta nueva conexión
            conn, addr = server_socket.accept()
            
            # Crea un hilo nuevo para que el servidor no se bloquee
            hilo = threading.Thread(target=manejar_cliente, args=(conn, addr))
            hilo.start()
            
            # Muestra cantidad de clientes atendidos
            print(f"Clientes activos: {threading.active_count() - 1}")

    except OSError as e:
        print(f"No se pudo iniciar el socket (puerto ocupado): {e}")
    except KeyboardInterrupt:
        print("\nApagando servidor...")
    finally:
        server_socket.close()

if __name__ == "__main__":
    iniciar_servidor()