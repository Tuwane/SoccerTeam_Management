import flet as ft

from components.player_search import player_search
from components.player_table import player_table
from services.player_api import (
    get_players,
    register_player,
    update_player,
    delete_player
    )
from components.player_forms import player_form

def players_page(page:ft.Page):
    
    players = get_players()
    #receive selected player 
    def delete_player_handler(player):
        result = delete_player(player["id"])
        if result:
            print("Player deleted successfully!")
            
            updated_players = get_players()
            
            table_container.content = player_table(
                updated_players,
                open_edit_form,
                confirm_delete
            )
            
            table_container.update()
            
            update_statistics(updated_players, refresh=True)
            
            page.pop_dialog()
        else:
            print("Player deletin failed!")
      
    def update_player_handler(player_id, player_data):
        result = update_player(player_id, player_data)
        
        if result:
            print("player updated succefully")
            
            updated_players = get_players()
            
            table_container.content = player_table(
                updated_players,
                open_edit_form,
                confirm_delete
            )
            table_container.update()
            
            update_statistics(updated_players, refresh=True)
            
            page.pop_dialog()
        else:
            print("Players update failed")
        
    
    def open_edit_form(player):
        dialog = ft.AlertDialog(
            modal=False,
            title=ft.Text(
                "Edit Player"
            ),
            content=player_form(
                on_register=update_player_handler,
                player=player
            )
        )
        page.show_dialog(dialog)
  
    def confirm_delete(player):
        dialog = ft.AlertDialog(
            modal = True,
            title= ft.Text(
                "Confirm Deletin"
            ),
            content=ft.Text(
                f"Are you sure you want to delete "
                f"{player['first_name']} {player['last_name']}?"
                
            ),
            actions=[
                ft.TextButton(
                    "Cancel",
                    on_click=lambda e: page.pop_dialog()
                ),
                ft.Button(
                    "Delete",
                    icon=ft.Icons.DELETE,
                    bgcolor=ft.Colors.RED_500,
                    color=ft.Colors.WHITE,
                    on_click=lambda e: delete_player_handler(player)
                )
            ]
        )
        
        page.show_dialog(dialog)
          
    #search the players
    def search_players(e):
        search_term = e.control.value.strip().lower()
        
        
        if not search_term:
            filtered_players = get_players()
        else:
            filtered_players = [
                player for player in players
                if search_term in player.get("first_name", "").lower()
                or search_term in player.get("last_name", "").lower()
                #fix nickname here to work
                or search_term in str(player.get("jersey_number", ""))
            ]
            #Update the table
             
        if filtered_players:
            table_container.content = player_table(
                filtered_players,
                open_edit_form,
                confirm_delete
                )
        else:
            table_container.content = ft.Container(
                content=ft.Text(
                    "No players found",
                    size=17,
                    color=ft.Colors.RED_400,
                    weight = ft.FontWeight.BOLD
                    ),
                padding=20,
                alignment= ft.Alignment.CENTER
            )
        table_container.update()
    #Container for table
    #thn call table on return
    #retrive all the players and dis
    table_container = ft.Container(
        content=player_table(players,
                             open_edit_form,
                             confirm_delete
                             )
    )
    
    statistics_container = ft.Container()
    
    #refresh here after registration part
    def update_statistics(players, refresh=False):
        total_players = len(players)
        
        active_players = sum(
            1 for player in players
            if player.get("is_active") is True
        )
        inactive_players = total_players - active_players
        
        statistics_container.content = ft.ResponsiveRow(
                controls=[
                    player_staticstics(
                        "Totla Players",
                        total_players, 
                        ft.Icons.GROUP,
                        ft.Colors.BLUE,
                        ft.Colors.BLUE_50
                    ),
                    player_staticstics(
                        "Active Players", 
                        active_players, 
                        ft.Icons.CHECK_CIRCLE,
                        ft.Colors.GREEN,
                        ft.Colors.GREEN_50
                         
                    ),
                    player_staticstics(
                        "Inactive Players", 
                        inactive_players, 
                        ft.Icons.PERSON_OFF,
                        ft.Colors.RED,
                        ft.Colors.RED_50
                    )
                ],
                spacing=15,
                run_spacing=15
            )
        if refresh:
            statistics_container.update()
                
            #updating here
                    
    
    #reg handler
    def register_player_hadler(player_data):
        result= register_player(player_data)
        
        if result:
            print("Player registered successfully!")
            print(result)
            
            updated_players = get_players()
            
            table_container.content = player_table(
                updated_players, 
                open_edit_form,
                confirm_delete
                )
            table_container.update()
            
            update_statistics(updated_players, refresh=True)
            page.pop_dialog()
        else:
            print("Player registration failed")
            
            
            #registration form open dialog
    def open_registration_form():
        dialog=ft.AlertDialog(
            modal=False,
            title=ft.Text("Register New Player"),
            content=player_form(
                on_register=register_player_hadler
            )
            
        )
        page.show_dialog(dialog)

  
    
        
    page_header=ft.ResponsiveRow(
        controls=[
            ft.Text(
                "Players Management",
                size=30,
                weight=ft.FontWeight.BOLD
            ),
            ft.Button(
                content="Register Player",
                icon = ft.Icons.PERSON_ADD,
                on_click=lambda ee:open_registration_form()
            )
            
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
    
    
    update_statistics(players)
                
    return ft.Container(
        
        expand=True,
        padding=20,
        content=ft.Column(
        controls=[
            page_header,
            statistics_container,
            player_search(on_search=search_players),
            table_container
        ],
        expand=True,
        scroll=ft.ScrollMode.AUTO 
        )
    )
    
    
    
def player_staticstics(title, count, icon,color, light_color):
    
    return ft.Container(
        #-----------Container for Players management here --
        border=ft.Border.all(1,ft.Colors.GREY_200),
        padding=15,
        height=115,
        border_radius = 15,
        bgcolor=ft.Colors.WHITE,
        shadow=ft.BoxShadow(
            blur_radius=8,
            color=ft.Colors.BLACK_12,
            offset=ft.Offset(0,3)
        ),
    content=ft.Row(
      controls=[
          ft.Container(
          padding=12,
          bgcolor=light_color,
          border_radius=12,
          content=ft.Icon(
              icon,
              size=30,
              color=color
              
      )
      ),
      ft.Column(
          controls=[
              ft.Text(
                  title,
                  size=13,
                  color=ft.Colors.GREY_600
              ),
              ft.Text(
                  str(count),
                  size=28,
                  weight=ft.FontWeight.BOLD,
                  color=ft.Colors.BLACK
              )
          ],
          spacing=5,
          alignment=ft.MainAxisAlignment.CENTER
      )
              
          ],  
          spacing=13
        )
        
        
    )
    