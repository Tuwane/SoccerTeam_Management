import flet as ft
from datetime import date


def dashboard_page():
    #heaing here
    header = ft.Column(
        controls=[
            ft.Text(
                "players Management",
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
    
#card func
    def summary_card(title,count,icon):
        return ft.Container(
            content=ft.Column(
                controls=[
                    ft.Icon(icon,size = 30),
                    ft.Text(title, size=14),
                    ft.Text(
                        str(count),
                        size=26,
                        weight=ft.FontWeight.BOLD
                    )
                ],
                spacing = 8
            ),
            padding = 20,
            border_radius= 12,
            bgcolor = ft.Colors.BLUE_GREY_50,   
            expand=True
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
    
    # Card Summary
    
    """cards = ft.Row(
    controls=[
        summary_card("Total Players", 85, ft.Icons.GROUP),
        summary_card("Active Players", 72, ft.Icons.PERSON),
        summary_card("Teams", 4 , ft.Icons.GROUP),
        summary_card("Pending Registrations", 13,
         ft.Icons.PENDING_ACTIONS)
    ],
    spacing = 15
    )"""
    
    cards = ft.ResponsiveRow(
    controls=[
        ft.Container(
            content=summary_card(
                "Total Players", 85, ft.Icons.GROUP
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        ft.Container(
            content=summary_card(
                "Active Players", 72, ft.Icons.PERSON
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        ft.Container(
            content=summary_card(
                "Teams", 4, ft.Icons.GROUPS
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        ),
        ft.Container(
            content=summary_card(
                "Pending Registrations", 13,
                ft.Icons.PENDING_ACTIONS
            ),
            col={"xs": 12, "sm": 6, "md": 3}
        )
    ],
    spacing=15,
    run_spacing=15
)
    
    return ft.Container(
        content=ft.Column(
        controls=[
               header,
                cards,
                welcome_section,
        ],
        ),
        padding=25,
        expand=True
        
    
)