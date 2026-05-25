import socket
import sqlite3
from datetime import datetime

# --- CONFIGURACIONES GLOBALES --------
HOST = '127.0.0.1' 
PORT = 5000
DB_PATH = 'chat.db'

def inicializar_bd():
    """Crea la tabla en SQLite si no existe, manejando errores de conexión."""
    try:
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS mensajes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                contenido TEXT NOT NULL,
                fecha_envio TEXT NOT NULL,
                ip_cliente TEXT NOT NULL
            )
        ''')
        conexion.commit()
        conexion.close()
        print("Base de datos lista.")
    except sqlite3.Error as e:
        print(f"Error crítico DB: {e}")

def inicializar_socket():
    """Configura el socket TCP/IP."""
    try:
        servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        servidor.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1) 
        servidor.bind((HOST, PORT))
        servidor.listen(5)
        print(f"Servidor escuchando en {HOST}:{PORT}...")
        return servidor
    except OSError as e:
        print(f"Error de puerto: {e}")
        return None

def guardar_mensaje(contenido, ip_cliente):
    """Guarda el mensaje recibido en la base de datos."""
    try:
        conexion = sqlite3.connect(DB_PATH)
        cursor = conexion.cursor()
        fecha_actual = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        cursor.execute('''
            INSERT INTO mensajes (contenido, fecha_envio, ip_cliente)
            VALUES (?, ?, ?)
        ''', (contenido, fecha_actual, ip_cliente))
        conexion.commit()
        conexion.close()
    except sqlite3.Error as e:
        print(f"Error al guardar: {e}")

def aceptar_conexiones(servidor):
    """Bucle principal para recibir mensajes."""
    while True:
        try:
            cliente_socket, direccion = servidor.accept()
            ip_cliente = direccion[0]
            print(f"\n[+] Conectado: {ip_cliente}")
            
            while True:
                datos = cliente_socket.recv(1024)
                if not datos:
                    break 
                
                mensaje = datos.decode('utf-8')
                print(f"[{ip_cliente}]: {mensaje}")
                
                guardar_mensaje(mensaje, ip_cliente)
                
                respuesta = f"Mensaje recibido: {mensaje}"
                cliente_socket.send(respuesta.encode('utf-8'))
                
        except Exception as e:
            print(f"Error de conexión: {e}")
        finally:
            cliente_socket.close()
            print(f"[-] Desconectado: {ip_cliente}")

if __name__ == "__main__":
    inicializar_bd()
    servidor_socket = inicializar_socket()
    if servidor_socket:
        aceptar_conexiones(servidor_socket)