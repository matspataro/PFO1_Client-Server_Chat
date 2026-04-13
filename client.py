import socket

# Configuración 
HOST = "localhost"
PORT = 5000

# Función para iniciar el cliente y manejar la comunicación con el servidor
def iniciar_cliente():
    # Crea el socket TCP/IP
    # Usa el bloque with para asegurar que el socket se cierre solo al terminar
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            # Conecta al servidor
            print(f"Conectando a {HOST}:{PORT}...")
            s.connect((HOST, PORT))
            print("Conexión exitosa")
            print("Escribí tus mensajes (escribí 'éxito' para salir):")

            # Bucle de comunicación
            while True:
                mensaje = input("> ")

                # Verifica la condición de salida
                if mensaje.lower() == "éxito":
                    print("Cerrando conexión")
                    break

                # Valida que el mensaje no esté vacío
                if not mensaje.strip():
                    continue

                # 4. Envia mensaje al servidor
                s.sendall(mensaje.encode("utf-8"))

                # 5. Recibir y mostrar la respuesta del servidor
                respuesta = s.recv(1024).decode("utf-8")
                print(f"Servidor dice: {respuesta}")

    except ConnectionRefusedError:
        print("Error: No se pudo conectar.")
    except Exception as e:
        print(f"Ocurrió un error inesperado: {e}")

if __name__ == "__main__":
    iniciar_cliente()