from model.database import Database
from model.alumno import Alumno
from model.disciplina import Disciplina

class AlumnoDAO:
    def __init__(self):
        self.db = Database()

    def agregar(self, alumno: Alumno):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        # Guardamos el id de la disciplina que trae adentro el objeto alumno
        cursor.execute('''
            INSERT INTO alumnos (matricula, nombre, nss, plantel, calificacion, idDisciplina)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (alumno.matricula, alumno.nombre, alumno.nss, alumno.plantel, alumno.calificacion, alumno.disciplina.idDisciplina))
        conexion.commit()
        conexion.close()

    def obtener_todos(self):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        # Hacemos un INNER JOIN para traernos los datos del alumno y el nombre de su disciplina de una sola vez
        cursor.execute('''
            SELECT a.matricula, a.nombre, a.nss, a.plantel, a.calificacion, d.idDisciplina, d.nombre
            FROM alumnos a
            INNER JOIN disciplinas d ON a.idDisciplina = d.idDisciplina
        ''')
        filas = cursor.fetchall()
        conexion.close()

        lista_alumnos = []
        for fila in filas:
            # Reconstruimos primero el objeto Disciplina
            obj_disciplina = Disciplina(idDisciplina=fila[5], nombre=fila[6])
            # Reconstruimos el objeto Alumno pasándole su disciplina armada
            alumno = Alumno(
                matricula=fila[0], 
                nombre=fila[1], 
                nss=fila[2], 
                plantel=fila[3], 
                calificacion=fila[4], 
                disciplina=obj_disciplina
            )
            lista_alumnos.append(alumno)
        return lista_alumnos

    def eliminar(self, matricula):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        cursor.execute("DELETE FROM alumnos WHERE matricula = ?", (matricula,))
        conexion.commit()
        conexion.close()

    def actualizar(self, alumno: Alumno):
        conexion = self.db.conectar()
        cursor = conexion.cursor()
        cursor.execute('''
            UPDATE alumnos 
            SET nombre = ?, nss = ?, plantel = ?, calificacion = ?, idDisciplina = ? 
            WHERE matricula = ?
        ''', (alumno.nombre, alumno.nss, alumno.plantel, alumno.calificacion, alumno.disciplina.idDisciplina, alumno.matricula))
        conexion.commit()
        conexion.close()