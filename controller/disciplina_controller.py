from model.disciplina_dao import DisciplinaDAO
from model.disciplina import Disciplina

class DisciplinaController:
    def __init__(self):
        self.dao = DisciplinaDAO()

    def registrar_disciplina(self, nombre):
        nueva_disciplina = Disciplina(nombre=nombre)
        return self.dao.agregar(nueva_disciplina)

    def listar_disciplinas(self):
        return self.dao.obtener_todas()

    # --- NUEVOS MÉTODOS ---
    def eliminar_disciplina(self, idDisciplina):
        # El controlador le pasa la orden al DAO
        self.dao.eliminar(idDisciplina)

    def editar_disciplina(self, idDisciplina, nuevo_nombre):
        # Empaquetamos los datos en un objeto Disciplina y lo mandamos a actualizar
        disciplina_editada = Disciplina(nombre=nuevo_nombre, idDisciplina=idDisciplina)
        self.dao.actualizar(disciplina_editada)