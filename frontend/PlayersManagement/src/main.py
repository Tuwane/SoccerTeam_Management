import sys
from pathlib import Path


import flet as ft


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(PROJECT_ROOT))

from pages.dashboard import dashboard_page
from pages.players_data import players_page



def main(page:ft.Page):
    
    page.title="Players Management by Tuwane"
    page.padding=0
    page.theme = ft.Theme(
        color_scheme = ft.ColorScheme(
            on_surface=ft.Colors.BLACK
        )

    )
    def on_resize(e):
        if page.width < 768:
            sidebar.visible = False
            mobile_nav.visible =True
        else:
            sidebar.visible = True
            mobile_nav.visible = False
            
        print("SCREEN WIDTH:", page.width)    
            
        page.update()
        
    page.on_resize = on_resize
    
    
    content_area = ft.Container(
        content=dashboard_page(page),
        expand=True
    )
    
    
    
    
    def open_dashboard(e):
        content_area.content = dashboard_page(page)
        page.update()
        
    def open_player(e):
        content_area.content = players_page(page)
        
        
        page.update()
        
    sidebar= ft.Container(
        width=229,
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding = 20,
        content=ft.Column(
            controls=[
                ft.Text(
                    "PLAYERS",
                    size=22,
                    weight=ft.FontWeight.BOLD,
                    color=ft.Colors.WHITE
                ),
                ft.Text(
                    "MANAGEMENT",
                    size=14,
                    color=ft.Colors.BLUE_GREY_200,
                    
                ),
                ft.Divider(color=ft.Colors.WHITE_24),
                
                ft.Button(
                    "Dashboard",
                    icon=ft.Icons.DASHBOARD,
                    on_click=open_dashboard
                ),
                ft.Button(
                    "Players Management",
                    icon=ft.Icons.GROUP,
                    on_click=open_player
                )
            ],
            spacing=15
        )
    )
    
    mobile_nav = ft.Container(
        visible=False,
        bgcolor=ft.Colors.BLUE_GREY_900,
        padding=10,
        content=ft.Row(
            controls=[
                ft.Button(
                    "Dashboard",
                    icon=ft.Icons.DASHBOARD,
                    on_click=open_dashboard,
                    expand=True
                ),
                ft.Button(
                    "Players",
                    icon=ft.Icons.GROUP,
                    on_click=open_player,
                    expand=True
                )
            ],
            alignment = ft.MainAxisAlignment.SPACE_EVENLY
        )
    )
    
    """page.add(
        ft.Row(
            controls=[
                sidebar,
                content_area
            ],
            expand=True,
            spacing=0
        )
    )"""
    page.add(
        ft.Column(
            controls=[
                ft.Row(
                    controls=[
                        sidebar,
                        content_area
                    ],
                    expand=True,
                    spacing= 0
                ),
                mobile_nav
            ],
            expand=True,
            spacing=0
        )
    )
    on_resize(None)
    
ft.run(main)