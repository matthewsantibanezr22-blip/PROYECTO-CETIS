import flet as ft

class WelcomeView:
    def __init__(self, ir_al_menu):
        self.vista = ft.Column(
            controls=[
                ft.Icon(ft.Icons.SCHOOL, size=120, color=ft.Colors.BLUE_700),
                ft.Text("Sistema Escolar", size=40, weight=ft.FontWeight.BOLD),
                ft.Text("¡Bienvenido al sistema!", size=20, color=ft.Colors.GREY_700),
                ft.Container(height=30), # Espacio en blanco
                ft.ElevatedButton(
                    "Entrar al Menú Principal", 
                    icon=ft.Icons.ARROW_FORWARD,
                    on_click=lambda e: ir_al_menu(),
                    scale=1.2
                )
            ],
            alignment=ft.MainAxisAlignment.CENTER,
            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True
        )