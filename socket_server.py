"""
Actividad de Programacion #5 - Comunicacion Distribuida con Sockets y RPC
TI3711-02 Programacion Paralela y Distribuida
Aplicacion 1: Servidor de Sockets
"""

import socket

HOST = '127.0.0.1'
PORT = 65432

def iniciar_servidor():
    """Inicia el servidor de sockets y espera conexiones entrantes."""
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as servidor:
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        servidor.bind((HOST, PORT))
        servidor.listen()
        print(f"[SERVIDOR] Escuchando en {HOST}:{PORT}...")

        while True:
            try:
                conn, addr = servidor.accept()
                with conn:
                    print(f"[SERVIDOR] Conexion establecida con {addr}")
                    datos = conn.recv(1024)
                    if not datos:
                        print("[SERVIDOR] El cliente no envio datos.")
                        continue

                    mensaje_recibido = datos.decode('utf-8')
                    print(f"[SERVIDOR] Mensaje recibido: '{mensaje_recibido}'")

                    respuesta = f"CONFIRMACION: Mensaje recibido correctamente - '{mensaje_recibido}'"
                    conn.sendall(respuesta.encode('utf-8'))
                    print(f"[SERVIDOR] Respuesta enviada al cliente.")
            except KeyboardInterrupt:
                print("\n[SERVIDOR] Servidor detenido por el usuario.")
                break
            except Exception as e:
                print(f"[SERVIDOR] Error al manejar conexion: {e}")

if __name__ == "__main__":
    iniciar_servidor()
