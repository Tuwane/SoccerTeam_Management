import flet as ft 

def capitalize_first(e):
    if e.control.value:
        capitalized = e.control.value[:1].upper() + e.control.value[1:]
        
        if e.control.value != capitalized:
            e.control.value = capitalized
            e.control.update()

def player_form();
    first_name = ft.TextField(
        label="First Name here",
        hint_text="Enter First name please",
        on_change=capitalize_first,
        expand=True
    )

    middle_name = ft.TextField(
        label="Middle Name here ",
        hint_text="if not leave it",
        on_change=capitalize_first,
        expand=True
    )

    last_name = ft.TextField(
        label ="Last name here",
        hint_text="Surname",
        on_change=capitalize_first,
        expand=True
    )

    nick_name = ft.TextField(
        label="Nick name",
        hint_text="Nick name",
        on_change=capitalize_first,
        expand=True

    )

    age = ft.TextField(
        label="Age",
        keyboard_type=ft.KeyboardType.NUMBER,
        width=180
    )

    jersey_number= ft.TextField(
        label="Jersey Number",
        keyboard_type=ft.KeyboardType.NUMBER,
        expand=True
        
    )

    position=ft.Dropdown(
        label="Positin",
        expand=True,
        options=[
            ft.DropdownOption("GOALKEEPER"),
                ft.DropdownOption("DEFENDER"),
                ft.DropdownOption("MIDFIELDER"),
                ft.DropdownOption("FORWARD"),
        ]
    )

    player_role = ft.Dropdown(
        label="Playing Role",
        expand=True
        options=[
            ft.DropdownOption("GOALKEEPER"),
                ft.DropdownOption("CENTRE_BACK"),
                ft.DropdownOption("LEFT_BACK"),
                ft.DropdownOption("RIGHT_BACK"),
                ft.DropdownOption("DEFENSIVE_MIDFIELDER"),
                ft.DropdownOption("CENTRAL_MIDFIELDER"),
                ft.DropdownOption("ATTACKING_MIDFIELDER"),
                ft.DropdownOption("LEFT_WINGER"),
                ft.DropdownOption("RIGHT_WINGER"),
                ft.DropdownOption("STRIKER"),
        ]
    )

    return ft.Container(
        widht=650
        padding=20,
        bgcolor=ft.Colors.WHITE,
        border_radius=13
        content=ft.Column(
            controls=[
                ft.Text(
                    "personal Infomatin",
                    size=18,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Row([first_name, middle_name]),
                ft.Row([last_name,nick_name]),
                ft.Row([age]),
                
                
                ft.Divider(),
                
                ft.Text(
                    "Football Infomation",
                    size=19,
                    weight=ft.FontWeight.BOLD
                ),
                ft.Row([jersey_number, position]),
                player_role,
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=13
        )
    )