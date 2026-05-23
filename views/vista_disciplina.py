import flet as ft

class VistaDisciplina:
    def __init__(self, controlador_disciplina):
        self.controlador = controlador_disciplina
        
        # Inputs más estilizados
        self.txt_nombre = ft.TextField(
            label="Nombre de la Disciplina", 
            prefix_icon=ft.Icons.SPORTS, 
            expand=True,
            border_radius=10
        )
        self.btn_guardar = ft.ElevatedButton(
            "Guardar Disciplina", 
            icon=ft.Icons.SAVE, 
            on_click=self.guardar_click,
            style=ft.ButtonStyle(
                color=ft.Colors.WHITE,
                bgcolor=ft.Colors.BLUE_700,
                padding=20,
                shape=ft.RoundedRectangleBorder(radius=10)
            )
        )
        
        self.lista_visual = ft.ListView(expand=True, spacing=10, padding=10)

        # Envolvemos el formulario en una tarjeta elegante
        formulario_card = ft.Card(
            elevation=4,
            content=ft.Container(
                padding=20,
                content=ft.Column([
                    ft.Row([
                        ft.Icon(ft.Icons.SPORTS_SOCCER, color=ft.Colors.BLUE_700, size=30),
                        ft.Text("Gestión de Disciplinas", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_900),
                    ]),
                    ft.Divider(height=20, color=ft.Colors.TRANSPARENT),
                    ft.Row([self.txt_nombre, self.btn_guardar], alignment=ft.MainAxisAlignment.SPACE_BETWEEN),
                ])
            )
        )

        self.vista = ft.Column(
            controls=[
                formulario_card,
                ft.Container(height=10),
                ft.Text("  Disciplinas Registradas:", size=18, weight=ft.FontWeight.BOLD, color=ft.Colors.GREY_700),
                self.lista_visual
            ],
            expand=True
        )
        self.actualizar_lista()

    def guardar_click(self, e):
        if self.txt_nombre.value:
            self.controlador.registrar_disciplina(self.txt_nombre.value)
            self.txt_nombre.value = ""
            self.actualizar_lista()
            self.vista.update()

    def actualizar_lista(self):
        self.lista_visual.controls.clear()
        for d in self.controlador.listar_disciplinas():
            # Cambiamos el texto simple por un ListTile bonito
            item = ft.Card(
                elevation=2,
                content=ft.ListTile(
                    leading=ft.Icon(ft.Icons.CHECK_CIRCLE, color=ft.Colors.GREEN_500),
                    title=ft.Text(d.nombre, weight=ft.FontWeight.BOLD),
                    subtitle=ft.Text(f"ID Interno: {d.idDisciplina}"),
                )
            )
            self.lista_visual.controls.append(item)