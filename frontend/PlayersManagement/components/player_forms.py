import flet as ft


def capitalize_first(e):
    if e.control.value:
        capitalized = e.control.value[:1].upper() + e.control.value[1:]

        if e.control.value != capitalized:
            e.control.value = capitalized
            e.control.update()


def player_form(on_register, player=None):

    first_name = ft.TextField(
        label="First Name",
        hint_text="Enter first name please",
        value=player.get("first_name", "") if player else "",
        on_change=capitalize_first,
        expand=True
    )

    middle_name = ft.TextField(
        label="Middle Name",
        hint_text="Optional",
        value=player.get("middle_name", "") or "" if player else "",
        on_change=capitalize_first,
        expand=True
    )

    last_name = ft.TextField(
        label="Last Name",
        hint_text="Surname",
        value=player.get("last_name", "") if player else "",
        on_change=capitalize_first,
        expand=True
    )

    nick_name = ft.TextField(
        label="Nick Name",
        hint_text="Nickname",
        value=player.get("nick_name", "") if player else "",
        on_change=capitalize_first,
        expand=True
    )

    age = ft.TextField(
        label="Age",
        keyboard_type=ft.KeyboardType.NUMBER,
        value= str(player.get("age", "")) if player else "",
        width=180
    )

    jersey_number = ft.TextField(
        label="Jersey Number",
        keyboard_type=ft.KeyboardType.NUMBER,
         value= str(player.get("jersey_number", "")) if player else "",
        expand=True
    )

    position = ft.Dropdown(
        label="Position",
        value=player.get("position") if player else None,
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
        value=player.get("player_role") if player else None,
        expand=True,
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

    # Collect form information
    def submit_player(e):

        player_data = {
            "first_name": (first_name.value or "").strip(),
            "middle_name": (middle_name.value or "").strip() or None,
            "last_name": (last_name.value or "").strip(),
            "nick_name": (nick_name.value or "").strip() or None,
            "age": int(age.value),
            "jersey_number": int(jersey_number.value) if jersey_number.value else None,
            "position": position.value,
            "player_role": player_role.value
        }
        if player:
            on_register(player["id"],player_data)
        else:
            on_register(player_data)

    return ft.Container(
        width=650,
        padding=20,
        bgcolor=ft.Colors.WHITE,
        border_radius=13,
        content=ft.Column(
            controls=[
                ft.Text(
                    "Personal Information",
                    size=18,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Row([first_name, middle_name]),
                ft.Row([last_name, nick_name]),
                ft.Row([age]),

                ft.Divider(),

                ft.Text(
                    "Football Information",
                    size=19,
                    weight=ft.FontWeight.BOLD
                ),

                ft.Row([jersey_number, position]),
                player_role,



                ft.Button(
                    content="Update Player" if player else "Register Player",
                    icon=ft.Icons.EDIT if player else ft.Icons.PERSON_ADD,
                    on_click=submit_player
                )
            ],
            scroll=ft.ScrollMode.AUTO,
            spacing=13
        )
    )