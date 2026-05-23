import flet as ft

class VistaTabla:
    def __init__(self, controlador_alumno):
        self.ctrl_alumno = controlador_alumno
        
        # Tabla limpia y 100% a prueba de versiones
        self.tabla = ft.DataTable(
            heading_row_height=50,
            heading_text_style=ft.TextStyle(weight=ft.FontWeight.BOLD),
            columns=[
                ft.DataColumn(ft.Text("Matrícula")),
                ft.DataColumn(ft.Text("Nombre")),
                ft.DataColumn(ft.Text("NSS")),
                ft.DataColumn(ft.Text("Plantel")),
                ft.DataColumn(ft.Text("Calif."), numeric=True),
                ft.DataColumn(ft.Text("Disciplina")),
            ],
            rows=[]
        )

        # Envolvemos la tabla en un ListView para que tenga scroll si hay muchos datos
        contenedor_tabla = ft.ListView(
            controls=[self.tabla], 
            expand=True,
            padding=10
        )

        self.vista = ft.Column(
            controls=[
                ft.Row([
                    ft.Icon(ft.Icons.TABLE_VIEW, color=ft.Colors.PURPLE_600, size=30),
                    ft.Text("Directorio General de Alumnos", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.PURPLE_900),
                ]),
                ft.Divider(),
                contenedor_tabla
            ],
            expand=True
        )

    def actualizar_tabla(self):
        self.tabla.rows.clear()
        for a in self.ctrl_alumno.listar_alumnos():
            # Si la calificación es baja, la ponemos en rojo; si es buena, en negro
            color_calif = ft.Colors.RED_700 if a.calificacion < 6 else ft.Colors.BLACK
            
            fila = ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(a.matricula)),
                    ft.DataCell(ft.Text(a.nombre, weight=ft.FontWeight.W_500)),
                    ft.DataCell(ft.Text(a.nss)),
                    ft.DataCell(ft.Text(a.plantel)),
                    ft.DataCell(ft.Text(str(a.calificacion), color=color_calif, weight=ft.FontWeight.BOLD)),
                    ft.DataCell(ft.Text(a.disciplina.nombre)),
                ]
            )
            self.tabla.rows.append(fila)