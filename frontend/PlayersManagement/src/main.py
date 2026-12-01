import sys
from pathlib import Path


import flet as ft
from pages.dashboard import dashboard_page

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

def main(page:ft.Page):
    
    page.title="Players Management"
    page.window.width = 700
    page.window.width = 500
    
    content_area = ft.Container(
        content=dashboard_page(),
        expand=True
    )
    
    def open_dashboard(e):
        content_area.content = dashboard_page()
        page.update
        
    def open_player(e):
        content_area.content = ft.Text(
            "Player page - Coming Soon ",
            size=25
        )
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
                    "Dashboard",
                    icon=ft.Icons.DASHBOARD,
                    on_click=open_dashboard
                )
            ],
            spacing=15
        )
    )
    
    page.add(
        ft.Row(
            controls=[
                sidebar,
                content_area
            ],
            expand=True,
            spacing=0
        )
    )
    
    
if __name__ == "__main__":
    ft.run(main)