"""
Actividad de Programacion #5 - Comunicacion Distribuida con Sockets y RPC
TI3711-02 Programacion Paralela y Distribuida
Aplicacion 2: Servidor RPC (XML-RPC)
"""

from xmlrpc.server import SimpleXMLRPCServer
from xmlrpc.server import SimpleXMLRPCRequestHandler

HOST = '127.0.0.1'
PORT = 8000

class ManejadorSolicitudes(SimpleXMLRPCRequestHandler):
    """Restringe la ruta de solicitudes al endpoint RPC estandar."""
    rpc_paths = ('/RPC2',)

def calcular_cuadrado(numero):
    """
    Funcion remota que recibe un entero y devuelve su cuadrado.

    Args:
        numero (int): El numero entero a elevar al cuadrado.

    Returns:
        int: El cuadrado del numero.
    """
    try:
        resultado = int(numero) ** 2
        print(f"[SERVIDOR RPC] Solicitud recibida: cuadrado({numero}) = {resultado}")
        return resultado
    except (ValueError, TypeError) as e:
        print(f"[SERVIDOR RPC] Error al procesar el numero: {e}")
        raise ValueError(f"El argumento debe ser un numero entero valido. Recibido: {numero}")

def iniciar_servidor_rpc():
    """Inicia el servidor XML-RPC y registra la funcion remota."""
    with SimpleXMLRPCServer(
        (HOST, PORT),
        requestHandler=ManejadorSolicitudes,
        logRequests=False
    ) as servidor:
        servidor.register_introspection_functions()
        servidor.register_function(calcular_cuadrado, 'calcular_cuadrado')

        print(f"[SERVIDOR RPC] Servidor XML-RPC iniciado en http://{HOST}:{PORT}")
        print("[SERVIDOR RPC] Funcion registrada: calcular_cuadrado(numero) -> numero^2")
        print("[SERVIDOR RPC] Esperando llamadas remotas... (Ctrl+C para detener)\n")

        try:
            servidor.serve_forever()
        except KeyboardInterrupt:
            print("\n[SERVIDOR RPC] Servidor detenido por el usuario.")

if __name__ == "__main__":
    iniciar_servidor_rpc()
