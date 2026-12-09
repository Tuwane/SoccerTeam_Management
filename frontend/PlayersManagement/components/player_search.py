import flet as ft
#---we pass fun to onother fun"Callback"
def player_search(on_search):
    return ft.Container(
        padding=15,
        bgcolor=ft.Colors.WHITE,
        border_radius=13,
        border=ft.Border.all(1, ft.Colors.GREY_200),
        
content=ft.Column(
    controls=[
        ft.Text(
            "Find Player",
            size=18,
            weight=ft.FontWeight.BOLD
        ),
        ft.TextField(
            hint_text="Seach by player name or jersey number ..",
            prefix_icon = ft.Icons.SEARCH,
            bgcolor=ft.Colors.GREY_50,
            
            border=ft.OutlineInputBorder(
                border_radius=10,
                side=ft.BorderSide(
                color=ft.Colors.GREY_300
                )
            ),
                on_change = on_search
        )
    ],
            spacing = 12
        )
    )