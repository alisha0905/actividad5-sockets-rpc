"""
Actividad de Programacion #5 - Comunicacion Distribuida con Sockets y RPC
TI3711-02 Programacion Paralela y Distribuida
Aplicacion 2: Cliente RPC (XML-RPC)
"""

import xmlrpc.client

URL_SERVIDOR = 'http://127.0.0.1:8000/RPC2'

def iniciar_cliente_rpc():
    """Conecta al servidor RPC, solicita un numero y muestra el cuadrado."""
    print("[CLIENTE RPC] Conectando al servidor XML-RPC...")

    try:
        proxy = xmlrpc.client.ServerProxy(URL_SERVIDOR)

        entrada = input("[CLIENTE RPC] Ingrese un numero entero: ").strip()

        if not entrada:
            print("[CLIENTE RPC] No se ingreso ningun numero. Saliendo.")
            return

        numero = int(entrada)

        print(f"[CLIENTE RPC] Llamando funcion remota: calcular_cuadrado({numero})...")
        resultado = proxy.calcular_cuadrado(numero)

        print(f"[CLIENTE RPC] Resultado: {numero}^2 = {resultado}")

    except ValueError:
        print("[CLIENTE RPC] Error: Debe ingresar un numero entero valido.")
    except ConnectionRefusedError:
        print(f"[CLIENTE RPC] Error: No se pudo conectar al servidor en {URL_SERVIDOR}.")
        print("[CLIENTE RPC] Asegurese de que el servidor RPC este en ejecucion.")
    except xmlrpc.client.Fault as e:
        print(f"[CLIENTE RPC] Error del servidor RPC: {e.faultString}")
    except Exception as e:
        print(f"[CLIENTE RPC] Error inesperado: {e}")

if __name__ == "__main__":
    iniciar_cliente_rpc()
