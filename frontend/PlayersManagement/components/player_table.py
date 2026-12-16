import flet as ft

def player_table(players, on_edit, on_delete):
    
    #--------backend communicate with fronend here--
    rows=[]
    for player in players:
        
        full_name = " ". join(
            name for name in [
                player.get("first_name", ""),
                player.get("middle_name", ""),
                player.get("last_name", "")
            ] if name
        )
        
        status = player.get("is_active",False)
        
        rows.append(
            ft.DataRow(
                cells=[
                    ft.DataCell(ft.Text(str(player.get("id", "")))),
                    ft.DataCell(ft.Text(str(full_name))),
                    ft.DataCell(ft.Text(player.get("position", ""))),
ft.DataCell(ft.Text(str(player.get("jersey_number", "")))),

ft.DataCell(ft.Text("Active" if status else "Inactive",
                    color=ft.Colors.GREEN if status else
                    ft.Colors.RED
                    )),
ft.DataCell(
    ft.Row(
        controls=[
            #Edit button
            ft.IconButton(
                icon=ft.Icons.EDIT,
                tooltip="Edit",
                on_click = lambda e,p=player :on_edit(p)
            ),
            ft.IconButton(
                icon=ft.Icons.DELETE,
                tooltip="DELETE",
                on_click=lambda e, p=player: on_delete(p),
                bgcolor = ft.Colors.RED_500
            )
        ],
        spacing = 5
    )
)
                ]
            )
        )
    #--------frontend get connection to backend---
    #players Table
    return ft.Container(
       
        expand=True,
        content=ft.Column(
            scroll = ft.ScrollMode.AUTO,
            controls=[
               ft.Row( 
                      scroll = ft.ScrollMode.AUTO,
                    controls=[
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
                    rows=rows
                )
                
            ]
        )   
            ],
         
        )
    )