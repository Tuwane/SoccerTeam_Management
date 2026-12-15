import sys
from pathlib import Path
import os

import flet as ft


PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0,str(PROJECT_ROOT))

from pages.dashboard import dashboard_page
from pages.players_data import players_page


def main(page:ft.Page):
    
    page.title="Players Management"
    page.window.width = 700
    page.window.height = 500
    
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
    
    os.environ["FLET_FORCE_WEBSERVER"] = "true"
    os.environ["FLET_SERVICE_PORT"] = os.environ.get("PORT","8000")
    
    ft.run(main)