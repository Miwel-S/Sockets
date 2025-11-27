from client import start_client
from server import start_server
import threading

if __name__ == "__main__":
    # Iniciar el servidor en un hilo separado
    server_thread = threading.Thread(target=start_server)
    server_thread.start()

    # Iniciar el cliente en el hilo principal
    start_client()