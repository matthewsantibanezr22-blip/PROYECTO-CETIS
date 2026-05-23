from model.database import Database
from model.disciplina import Disciplina

class DisciplinaDAO:
    def __init__(self):
        self.db = Database()

    def agregar(self, disciplina: Disciplina):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        # No pasamos idDisciplina porque es AUTOINCREMENT
        cursor.execute("INSERT INTO disciplinas (nombre) VALUES (?)", (disciplina.nombre,))
        conexion.commit()
        # Le asignamos al objeto el ID que le acaba de dar SQLite por si lo necesitamos
        disciplina.idDisciplina = cursor.lastrowid
        conexion.close()
        return disciplina

    def obtener_todas(self):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        cursor.execute("SELECT idDisciplina, nombre FROM disciplinas")
        filas = cursor.fetchall()
        conexion.close()
        
        # Convertimos los registros de la BD de vuelta a objetos Disciplina (Mapeo)
        lista_disciplinas = []
        for fila in filas:
            disciplina = Disciplina(nombre=fila[1], idDisciplina=fila[0])
            lista_disciplinas.append(disciplina)
        return lista_disciplinas

    def eliminar(self, idDisciplina):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM disciplinas WHERE idDisciplina = ?", (idDisciplina,))
        conexion.commit()
        conexion.close()

    def actualizar(self, disciplina: Disciplina):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        cursor.execute('''
            UPDATE disciplinas 
            SET nombre = ? 
            WHERE idDisciplina = ?
        ''', (disciplina.nombre, disciplina.idDisciplina))
        conexion.commit()
        conexion.close()