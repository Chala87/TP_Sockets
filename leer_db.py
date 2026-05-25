import sqlite3

def ver_historial():
    try:
        conexion = sqlite3.connect('chat.db')
        cursor = conexion.cursor()
        
        
        cursor.execute("SELECT * FROM mensajes")
        registros = cursor.fetchall()
        
        print("--- HISTORIAL DE LA BASE DE DATOS ---")
        if not registros:
            print("La base de datos está vacía.")
        else:
            for fila in registros:
                
                print(f"ID: {fila[0]} | IP: {fila[3]} | Fecha: {fila[2]} | Mensaje: '{fila[1]}'")
                
        conexion.close()
    except sqlite3.Error as e:
        print(f"Error al leer la base de datos: {e}")

if __name__ == "__main__":
    ver_historial()