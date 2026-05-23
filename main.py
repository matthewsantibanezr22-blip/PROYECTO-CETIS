import flet as ft
from model.database import Database
from controller.main_controller import MainController

def main(page: ft.Page):
    db = Database()
    db.crear_tablas()
    
    app = MainController(page)

if __name__ == "__main__":
    # Quitamos el "target=" para evitar el DeprecationWarning
    ft.app(main)