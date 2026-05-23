import flet as ft

class MenuView:
    def __init__(self, cambiar_pantalla):
        self.vista = ft.Column(
            controls=[
                ft.Icon(ft.Icons.MENU_BOOK, size=80, color=ft.Colors.ORANGE_500),
                ft.Text("Menú de Opciones", size=30, weight=ft.FontWeight.BOLD),
                ft.Divider(),
                ft.Container(height=20),
                ft.ElevatedButton("1. Gestión de Disciplinas", icon=ft.Icons.SPORTS_SOCCER, on_click=lambda e: cambiar_pantalla("disciplinas"), width=300),
                ft.ElevatedButton("2. Registro de Alumnos", icon=ft.Icons.PERSON_ADD, on_click=lambda e: cambiar_pantalla("alumnos"), width=300),
                ft.ElevatedButton("3. Ver Directorio (Tabla)", icon=ft.Icons.TABLE_VIEW, on_click=lambda e: cambiar_pantalla("tabla"), width=300),
                ft.Container(height=40),
                ft.OutlinedButton("Salir a Inicio", icon=ft.Icons.HOME, on_click=lambda e: cambiar_pantalla("welcome"), width=300)
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )