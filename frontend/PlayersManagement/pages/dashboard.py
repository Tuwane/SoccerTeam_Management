import flet as ft
from datetime import date
from services.player_api import get_players
from pages.weather import weather_card 

def dashboard_page(page:ft.Page):
    players = get_players()
    
    total_players = len(players)
    
    active_players = sum(
        1 for player in players
        if player.get("is_active") is True
    )
    #heaing here
    header = ft.Column(
        controls=[
            ft.Text(
                "Players Management",
                size = 28,
                weight= ft.FontWeight.BOLD
            ),
            ft.Text(
                "Manage your soccer team and players",
                size = 14,
                color=ft.Colors.GREY_600,
                weight=ft.FontWeight.BOLD
            )
        ],
        spacing = 5
    )
    
    welcome_section = ft.Container(
        content=ft.Row(
            controls=[
                ft.Column(
                    controls=[
                        ft.Text(
                            "Wellcome back Coach!",
                            size=27,
                            weight=ft.FontWeight.BOLD
                        ),
                        ft.Text(
                            "Manage your team and keep track of your players",
                            size=15,
                            color=ft.Colors.GREY_600
                        )
                    ],
                    spacing=5,
                    expand=True
                ),
                ft.Container(
                    content=ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.CALENDAR_MONTH),
                            ft.Text(date.today().strftime("%d %B %Y"))
                        ],
                        spacing=8
                    ),
                    padding=12,
                    border_radius=10,
                    bgcolor=ft.Colors.BLUE_GREY_50
                    
                )
            ],
            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
            vertical_alignment = ft.CrossAxisAlignment.CENTER 
        ),
        padding=20,
        border_radius=12,
        bgcolor=ft.Colors.BLUE_50
    )
    def summary_card(title, count, icon, color,light_color):

        return ft.Container(
        content=ft.Row(
            controls=[
                ft.Container(
                    content=ft.Icon(
                        icon,
                        size=30,
                        color=color
                    ),
                    padding=15,
                    bgcolor=light_color,
                    border_radius=13
                ),

                ft.Column(
                    controls=[
                        ft.Text(
                            title,
                            size=14,
                            color=ft.Colors.GREY_600
                        ),

                        ft.Text(
                            str(count),
                            size=28,
                            weight=ft.FontWeight.BOLD
                        )
                    ],
                    spacing=5,
                    expand=True
                )
            ],
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            spacing=15
        ),

        padding=20,
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(
            1,
            ft.Colors.GREY_200
        ),
        border_radius=15,
        height=115,
        shadow=ft.BoxShadow(
            blur_radius=5,
            color=ft.Colors.BLACK_12,
            offset=ft.Offset(0, 2)
        )
    )
    
    # Card Summary
    
    cards = ft.ResponsiveRow(
    controls=[
        ft.Container(
            content=summary_card(
                "Total Players",
                total_players, 
                ft.Icons.GROUP,
                ft.Colors.BLUE,
                ft.Colors.BLUE_50
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        ft.Container(
            content=summary_card(
                "Active Players", 
                active_players, 
                ft.Icons.PERSON,
                ft.Colors.GREEN,
                ft.Colors.GREEN_50
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        
        ft.Container(
            content=summary_card(
                "Teams", 
                1, 
                ft.Icons.GROUPS,
                ft.Colors.ORANGE,
                ft.Colors.ORANGE_50
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        ft.Container(
            content=summary_card(
                "Pending Registrations", 13,
                ft.Icons.PENDING_ACTIONS,
                ft.Colors.RED,
                ft.Colors.RED_50
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        )
    ],
    spacing=15,
    run_spacing=15
)
    
    middle_row= ft.ResponsiveRow(
        controls=[
        ft.Container(
            content=weather_card(page),
            col={"xs":12,"md":7},
            #height=200
        ),
        ft.Container(
            content=welcome_section,
            col={"xs":12,"md":5}
        )
        ],
        spacing=15,
        run_spacing=15
    )
    #connections here
    return ft.Container(
        content=ft.Column(
        controls=[
               header,
                cards,
                middle_row
        ],
        spacing =20,
        scroll=ft.ScrollMode.AUTO,
        expand=True
        ),
        padding=25,
        expand=True
        
    
)