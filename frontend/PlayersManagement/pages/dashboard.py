import flet as ft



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
                ft.Divider(),
                cards
        ],
        spacing = 20
    ),
    padding = 25,
    expand=True
)