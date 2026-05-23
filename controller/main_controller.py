import flet as ft
from controller.disciplina_controller import DisciplinaController
from controller.alumno_controller import AlumnoController

from views.welcome_view import WelcomeView
from views.menu_view import MenuView
from views.vista_disciplina import VistaDisciplina
from views.vista_alumno import VistaAlumno
from views.vista_tabla import VistaTabla

class MainController:
    def __init__(self, page: ft.Page):
        self.page = page
        self.page.title = "Sistema Escolar - MVC"
        self.page.theme_mode = ft.ThemeMode.LIGHT
        self.page.padding = 30
        
        # Controladores
        self.disciplina_ctrl = DisciplinaController()
        self.alumno_ctrl = AlumnoController()

        # Vistas (les pasamos las funciones de navegación)
        self.vista_welcome = WelcomeView(self.ir_al_menu)
        self.vista_menu = MenuView(self.cambiar_pantalla)
        self.vista_disc = VistaDisciplina(self.disciplina_ctrl)
        self.vista_alum = VistaAlumno(self.alumno_ctrl, self.disciplina_ctrl)
        self.vista_tabla = VistaTabla(self.alumno_ctrl)

        # Creamos un botón global para regresar al menú
        self.btn_volver = ft.ElevatedButton(
            "⬅️ Volver al Menú", 
            on_click=lambda e: self.ir_al_menu(),
            bgcolor=ft.Colors.RED_400,
            color=ft.Colors.WHITE
        )

        # Arrancamos mostrando la bienvenida
        self.cambiar_pantalla("welcome")

    def ir_al_menu(self):
        self.cambiar_pantalla("menu")

    def cambiar_pantalla(self, pantalla):
        # 1. Borramos absolutamente todo de la ventana
        self.page.controls.clear()
        
        # 2. Agregamos la pantalla que corresponde
        if pantalla == "welcome":
            self.page.add(self.vista_welcome.vista)
        
        elif pantalla == "menu":
            self.page.add(self.vista_menu.vista)
        
        elif pantalla == "disciplinas":
            self.vista_disc.actualizar_lista()
            self.page.add(self.btn_volver, self.vista_disc.vista) # Agregamos el botón de volver arriba
        
        elif pantalla == "alumnos":
            self.vista_alum.actualizar_dropdown()
            self.vista_alum.actualizar_lista()
            self.page.add(self.btn_volver, self.vista_alum.vista)
            
        elif pantalla == "tabla":
            self.vista_tabla.actualizar_tabla()
            self.page.add(self.btn_volver, self.vista_tabla.vista)
            
        # 3. Le decimos a Flet que repinte la ventana
        self.page.update()