from model.alumno_dao import AlumnoDAO
from model.alumno import Alumno

class AlumnoController:
    def __init__(self):
        self.dao = AlumnoDAO()

    def registrar_alumno(self, nombre, matricula, nss, plantel, calificacion, disciplina):
        try:
            nuevo_alumno = Alumno(nombre, matricula, nss, plantel, calificacion, disciplina)
            self.dao.agregar(nuevo_alumno)
            return True, "Alumno registrado con éxito."
        except ValueError as e:
            return False, str(e)

    def listar_alumnos(self):
        return self.dao.obtener_todos()

    # --- NUEVOS MÉTODOS ---
    def eliminar_alumno(self, matricula):
        self.dao.eliminar(matricula)

    def editar_alumno(self, nombre, matricula, nss, plantel, calificacion, disciplina):
        try:
            # Reutilizamos la validación de la clase Alumno al instanciarlo
            alumno_editado = Alumno(nombre, matricula, nss, plantel, calificacion, disciplina)
            self.dao.actualizar(alumno_editado)
            return True, "Alumno actualizado con éxito."
        except ValueError as e:
            return False, str(e)