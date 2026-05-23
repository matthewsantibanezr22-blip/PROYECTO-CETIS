import sqlite3

class Database:
    def __init__(self, nombre_bd="escuela.db"):
        self.nombre_bd = nombre_bd

    def conectar(self):
        # check_same_thread=False nos ayudará más adelante cuando integremos la interfaz gráfica con Flet
        return sqlite3.connect(self.nombre_bd, check_same_thread=False)

    def crear_tablas(self):
        conexion = self.conectar()
        cursor = conexion.cursor()

        # 1. Creamos la tabla de disciplinas primero (porque alumnos depende de ella)
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS disciplinas (
                idDisciplina INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL
            )
        ''')

        # 2. Creamos la tabla de alumnos con su llave foránea
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS alumnos (
                matricula TEXT PRIMARY KEY,
                nombre TEXT NOT NULL,
                nss TEXT,
                plantel TEXT,
                calificacion REAL,
                idDisciplina INTEGER,
                FOREIGN KEY (idDisciplina) REFERENCES disciplinas (idDisciplina)
            )
        ''')

        # Guardamos los cambios y cerramos la conexión
        conexion.commit()
        conexion.close()
        print("Tablas verificadas/creadas con éxito en la base de datos.")

# Esto permite que si ejecutamos este archivo directamente, se creen las tablas para probar
if __name__ == "__main__":
    db = Database()
    db.crear_tablas()