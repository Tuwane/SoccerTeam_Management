import flet as ft

from components.player_search import player_search
from components.player_table import player_table
from services.player_api import get_players

def players_page(page:ft.Page):
    
    players = get_players()
    
    #calculate the length here
    total_players = len(players)
    
    active_players = sum(
        1 for player in players
        if player.get("is_active") is True
        )
    
    
    inactive_players = total_players - active_players
    
    page_header=ft.Row(
        controls=[
            ft.Text(
                "Players Management",
                size=30,
                weight=ft.FontWeight.BOLD
            ),
            ft.Button(
                content="Register Player",
                icon = ft.Icons.PERSON_ADD,
                on_click=lambda ee:print("Register Player cliked")
            )
            
        ],
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
    )
    
    staticstics_row = ft.Row(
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
        spacing=15
    )
    
    return ft.Container(
        
        expand=True,
        padding=20,
        content=ft.Column(
        controls=[
            page_header,
            staticstics_row,
            player_search(),
            player_table(players)
        ] 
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
    