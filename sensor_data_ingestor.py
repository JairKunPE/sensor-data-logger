
try:
    import serial
except ImportError:
    print("Error: 'pyserial' module not found. Install it using: pip install pyserial")
    exit(1)

import sqlite3
import time
from datetime import datetime

# --- Configuración del puerto serial ---
SERIAL_PORT = '/dev/ttyUSB0'  # Reemplaza con tu puerto serial (ej. 'COM3' en Windows)
BAUD_RATE = 9600              # Asegúrate de que coincida con la configuración de tu sensor

# --- Configuración de la base de datos SQLite ---
DATABASE_NAME = 'sensor_data.db'

def create_connection(db_file):
    """Crea una conexión a la base de datos SQLite especificada por db_file."""
    conn = None
    try:
        conn = sqlite3.connect(db_file)
        return conn
    except sqlite3.Error as e:
        print(f"Error al conectar a la base de datos: {e}")
    return conn

def create_table(conn):
    """Crea la tabla 'readings' si no existe."""
    try:
        cursor = conn.cursor()
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS readings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                timestamp TEXT NOT NULL,
                sensor_value REAL NOT NULL
            )
        """)
        conn.commit()
    except sqlite3.Error as e:
        print(f"Error al crear la tabla: {e}")

def insert_data(conn, timestamp, sensor_value):
    """Inserta un nuevo registro de lectura del sensor en la tabla 'readings'."""
    try:
        cursor = conn.cursor()
        cursor.execute("INSERT INTO readings (timestamp, sensor_value) VALUES (?, ?)",
                       (timestamp, sensor_value))
        conn.commit()
        print(f"Datos guardados: {timestamp}, {sensor_value}")
    except sqlite3.Error as e:
        print(f"Error al insertar datos: {e}")

def main():
    # Conectar a la base de datos y crear la tabla
    conn = create_connection(DATABASE_NAME)
    if conn is not None:
        create_table(conn)
    else:
        print("No se pudo establecer conexión con la base de datos. Saliendo...")
        return

    # Configurar el puerto serial
    ser = None
    try:
        ser = serial.Serial(SERIAL_PORT, BAUD_RATE, timeout=1)
        print(f"Conectado al puerto serial {SERIAL_PORT} a {BAUD_RATE} bps")
        time.sleep(2)  # Dar tiempo al sensor para inicializarse

        while True:
            if ser.in_waiting > 0:
                line = ser.readline().decode('utf-8').strip()
                if line:
                    try:
                        # Asumiendo que el sensor envía un solo valor numérico por línea
                        sensor_value = float(line)
                        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        insert_data(conn, timestamp, sensor_value)
                    except ValueError:
                        print(f"Datos inválidos recibidos: {line}")
                    except Exception as e:
                        print(f"Error al procesar datos: {e}")
            time.sleep(0.1) # Pequeña pausa para no sobrecargar el CPU

    except serial.SerialException as e:
        print(f"Error de comunicación serial: {e}")
        print("Asegúrate de que el puerto serial sea correcto y no esté en uso.")
    except KeyboardInterrupt:
        print("Script detenido por el usuario.")
    finally:
        if ser and ser.is_open:
            ser.close()
            print("Puerto serial cerrado.")
        if conn:
            conn.close()
            print("Conexión a la base de datos cerrada.")

if __name__ == "__main__":
    main()
