import flet as ft

def player_table():
    
    return ft.Container(
        padding=15,
        bgcolor=ft.Colors.WHITE,
        border_radius=12,
        border=ft.Border.all(1, ft.Colors.GREY_200),
        shadow=ft.BoxShadow(
            blur_radius=8,
            color=ft.Colors.BLACK_12,
            offset=ft.Offset(0, 2)
        ),
        content=ft.Column(
            controls=[
                ft.Text(
                    "Players List",
                    size=20,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.BLUE_GREY_900
                ),
                ft.Divider(
                    color=ft.Colors.GREY_200
                ),
                
                ft.DataTable(
                    column_spacing=25,
                    heading_row_height=55,
                    data_row_min_height=60,
                    heading_row_color=ft.Colors.BLUE_GREY_50,
                    border=ft.Border.all(
                        1, ft.Colors.GREY_200
                    ),
                    border_radius=10,
                
                
                    columns=[
                        ft.DataColumn(ft.Text("ID")),
                        ft.DataColumn(ft.Text("Players Name")),
                        ft.DataColumn(ft.Text("Position")),
                        ft.DataColumn(ft.Text("Jersey No")),
                        ft.DataColumn(ft.Text("Status")),
                        ft.DataColumn(ft.Text("Actions")),
                        
                    ],
                    rows=[]
                )
            ],
            spacing=15
        )
    )