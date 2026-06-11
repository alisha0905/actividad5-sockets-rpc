"""
Actividad de Programacion #5 - Comunicacion Distribuida con Sockets y RPC
TI3711-02 Programacion Paralela y Distribuida
Aplicacion 1: Cliente de Sockets
"""

import socket

HOST = '127.0.0.1'
PORT = 65432

def iniciar_cliente():
    """Conecta al servidor de sockets, envia un mensaje y muestra la respuesta."""
    mensaje = input("[CLIENTE] Ingrese el mensaje a enviar al servidor: ").strip()

    if not mensaje:
        print("[CLIENTE] No se ingreso ningun mensaje. Saliendo.")
        return

    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as cliente:
            print(f"[CLIENTE] Conectando a {HOST}:{PORT}...")
            cliente.connect((HOST, PORT))
            print(f"[CLIENTE] Conexion exitosa.")

            cliente.sendall(mensaje.encode('utf-8'))
            print(f"[CLIENTE] Mensaje enviado: '{mensaje}'")

            respuesta = cliente.recv(1024)
            print(f"[CLIENTE] Respuesta del servidor: '{respuesta.decode('utf-8')}'")
    except ConnectionRefusedError:
        print(f"[CLIENTE] Error: No se pudo conectar al servidor en {HOST}:{PORT}.")
        print("[CLIENTE] Asegurese de que el servidor este en ejecucion.")
    except Exception as e:
        print(f"[CLIENTE] Error inesperado: {e}")

if __name__ == "__main__":
    iniciar_cliente()
