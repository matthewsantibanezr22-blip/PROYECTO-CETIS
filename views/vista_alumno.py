import flet as ft

class VistaAlumno:
    def __init__(self, controlador_alumno, controlador_disciplina):
        self.ctrl_alumno = controlador_alumno
        self.ctrl_disciplina = controlador_disciplina
        
        # Inputs con íconos para guiar al usuario
        self.txt_matricula = ft.TextField(label="Matrícula", prefix_icon=ft.Icons.BADGE, expand=1)
        self.txt_nombre = ft.TextField(label="Nombre Completo", prefix_icon=ft.Icons.PERSON, expand=2)
        self.txt_nss = ft.TextField(label="NSS", prefix_icon=ft.Icons.HEALTH_AND_SAFETY, expand=1)
        self.txt_plantel = ft.TextField(label="Plantel", prefix_icon=ft.Icons.BUSINESS, expand=1)
        self.txt_calificacion = ft.TextField(label="Calificación", prefix_icon=ft.Icons.SCORE, expand=1)
        self.dropdown_disciplina = ft.Dropdown(label="Disciplina", expand=2)
        
        self.btn_guardar = ft.ElevatedButton(
            "Registrar Alumno", 
            icon=ft.Icons.PERSON_ADD, 
            on_click=self.guardar_click,
            style=ft.ButtonStyle(color=ft.Colors.WHITE, bgcolor=ft.Colors.GREEN_600, padding=15)
        )
        
        self.lista_visual = ft.ListView(expand=True, spacing=5, padding=10)

        # Formulario encapsulado en una tarjeta
        formulario_card = ft.Card(
            elevation=4,
            content=ft.Container(
                padding=20,
                content=ft.Column([
                    ft.Row([
                        ft.Icon(ft.Icons.GROUP_ADD, color=ft.Colors.GREEN_700, size=30),
                        ft.Text("Registro de Alumnos", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_900),
                    ]),
                    ft.Divider(height=15, color=ft.Colors.TRANSPARENT),
                    ft.Row([self.txt_matricula, self.txt_nombre, self.txt_nss]),
                    ft.Row([self.txt_plantel, self.txt_calificacion, self.dropdown_disciplina]),
                    ft.Row([self.btn_guardar], alignment=ft.MainAxisAlignment.END)
                ])
            )
        )

        self.vista = ft.Column(
            controls=[
                formulario_card,
                ft.Container(height=10),
                ft.Text("  Últimos Registros:", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_700),
                self.lista_visual
            ],
            expand=True
        )
        self.actualizar_dropdown()
        self.actualizar_lista()

    def guardar_click(self, e):
        if not self.dropdown_disciplina.value:
            return

        id_disc = int(self.dropdown_disciplina.value)
        disciplinas = self.ctrl_disciplina.listar_disciplinas()
        disciplina_seleccionada = next((d for d in disciplinas if d.idDisciplina == id_disc), None)

        if disciplina_seleccionada:
            calif = float(self.txt_calificacion.value) if self.txt_calificacion.value else 0
            exito, mensaje = self.ctrl_alumno.registrar_alumno(
                self.txt_nombre.value, self.txt_matricula.value, 
                self.txt_nss.value, self.txt_plantel.value, 
                calif, disciplina_seleccionada
            )
            if exito:
                self.limpiar_campos()
                self.actualizar_lista()
            else:
                print(f"Error: {mensaje}") 
            self.vista.update()

    def actualizar_dropdown(self):
        self.dropdown_disciplina.options.clear()
        for d in self.ctrl_disciplina.listar_disciplinas():
            self.dropdown_disciplina.options.append(ft.dropdown.Option(key=str(d.idDisciplina), text=d.nombre))

    def actualizar_lista(self):
        self.lista_visual.controls.clear()
        for a in self.ctrl_alumno.listar_alumnos():
            # Lista visual como tarjetas con avatar
            item = ft.Card(
                elevation=1,
                content=ft.ListTile(
                    leading=ft.CircleAvatar(content=ft.Icon(ft.Icons.PERSON), bgcolor=ft.Colors.GREY_200),
                    title=ft.Text(f"{a.nombre} ({a.matricula})", weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(f"Disciplina: {a.disciplina.nombre} | Plantel: {a.plantel} | Calif: {a.calificacion}"),
                    trailing=ft.Icon(ft.Icons.STAR, color=ft.Colors.AMBER_400) if a.calificacion >= 9 else None
                )
            )
            self.lista_visual.controls.append(item)

    def limpiar_campos(self):
        self.txt_matricula.value = ""
        self.txt_nombre.value = ""
        self.txt_nss.value = ""
        self.txt_plantel.value = ""
        self.txt_calificacion.value = ""