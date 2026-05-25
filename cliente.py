import socket

# Arrancamos con la conexion al servidor
HOST = '127.0.0.1'
PORT = 5000

def iniciar_cliente():
    try:
        # Vamos a iniciar el socket
        cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        cliente.connect((HOST, PORT))
        print("--- Conectado al chat ---")
        print("Escribí tus mensajes. Escribí 'éxito' para salir.\n")
        
        while True:
            # Aqui vamos a pedirle el input al usuario
            mensaje = input("Tu mensaje: ")
            
            
            if mensaje.strip().lower() == 'éxito':
                print("Cerrando la conexión...")
                break
            
            
            cliente.send(mensaje.encode('utf-8'))
            
           
            respuesta = cliente.recv(1024).decode('utf-8')
            print(f"-> {respuesta}")
            
        cliente.close()
    except ConnectionRefusedError:
        print("Error: El servidor no está activo. Asegurate de ejecutar servidor.py primero.")

if __name__ == "__main__":
    iniciar_cliente()