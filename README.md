# Chat Bidireccional Cliente-Servidor TCP en Python
Ejecutado con threading desde `main.py`

Este proyecto implementa un sistema de comunicación cliente-servidor usando sockets TCP en Python.
El archivo `main.py` inicia el servidor en un hilo separado y luego ejecuta el cliente en el hilo principal, permitiendo que ambos corran simultáneamente desde un solo comando.

## Características
- Comunicación cliente ↔ servidor mediante TCP.
- Ejecución simultánea de servidor y cliente usando threading.
- Flujo de mensajes ordenado:
  cliente envía → servidor responde → cliente muestra.
- Manejo de errores de conexión y cierre limpio.
- Arquitectura simple y modular: cada componente está en un archivo diferente.

---

## Estructura del Proyecto
```bash
├── main.py        # Ejecuta servidor (thread) y cliente
├── server.py      # Lógica del servidor TCP
├── client.py      # Lógica del cliente TCP
```

---

## Funcionalidad de Cada Archivo
🔹 `server.py`
- Crea un servidor TCP en localhost:12345.
- Espera una conexión.
- Recibe mensajes del cliente.
- Responde manualmente desde la terminal del servidor.
- Finaliza con "salir".

🔹 `client.py`
- Se conecta al servidor TCP.
- Envía mensajes ingresados por el usuario.
- Recibe respuesta del servidor y la muestra.
- Finaliza con salir.

🔹 `main.py`
- Inicia el servidor en un hilo separado para que no bloquee la ejecución.
- Luego ejecuta el cliente en el hilo principal.
- Permite usar ambos desde un solo comando.

---

## Cómo Ejecutar el Proyecto
Simplemente corre
```bash
python main.py
```
Esto hará que:
1. Inicie el servidor en segundo plano (thread).
2. Inicie el cliente en primer plano.
3. Comience la comunicación automáticamente.

No necesitas abrir dos terminales.
Eso es justamente lo que resuelve `main.py`.

---

## Ejemplo de Interacción
<img width="475" height="283" alt="image" src="https://github.com/user-attachments/assets/536d0295-4311-4fe3-9d37-c0d848091982" />

---

## Requisitos
- Python 3.8 o superior
- Módulos estándar (socket, threading)
  → No requiere instalaciones adicionales.

---

## Autor
Miguel Silva
