from schemas.players import(
    Player_Create,
    Player_Update
    
)

from storage.player_storage import (
    load_players,
    save_players   
)
#------all player-
def get_all_players():
    players = load_players()
    return players

#------we generate new player id 
def generate_player_id(players:list[dict])->int:
    if not players:
        return 1
    return max(player["id"] for player in players ) + 1


#------generating jearsy number
def is_jersey_number_taken(
    jersey_number: int,
    exclude_player_id: int | None = None
):
    players = load_players()

    for ply in players:
        if (
            ply["jersey_number"] == jersey_number
            and ply["id"] != exclude_player_id
        ):
            return True

    return False
    
    
    """_summary_
    
    load_players()->loading players in file
    save_players()-> saving players in file
    generate_player_id() get new id
    is_jersey_number_taken() checking jersey number available
    """
    
    #creating the player 
def create_player(player_data:Player_Create):
    players = load_players()
    
    if is_jersey_number_taken(
        jersey_number=player_data.jersey_number,
        
    ):
        raise ValueError(
            f"Jersey Number{player_data.jersey_number} is assigned"
        )
        
        
    new_id = generate_player_id(players)
    
    new_player = player_data.model_dump(mode="json")
    
    new_player["id"] = new_id
    new_player["is_active"]=True
    
    players.append(new_player)
    
    save_players(players)
    
    return new_player

def get_all_players():
    players = load_players()
    
    return players

def get_player_by_id(player_id:int):
    
    players = load_players()
    
    for pla in players:
        if pla["id"] == player_id:
            
            return pla
    raise ValueError(
        "Player not found"
    )

def update_player(player_id:int, player_data:Player_Update):
    players = load_players()
    for ply in players:
        if ply["id"] == player_id:
            
            update_data = player_data.model_dump(
                exclude_unset=True
            )
            #change jersy number
           # jersey_number = player_data["jersey_number"]
            if "jersey_number" in update_data:
                if is_jersey_number_taken(
                    update_data["jersey_number"],
                    exclude_player_id=player_id
                ):
                    raise ValueError(
                        "jersey number already exists."
                    )
            ply.update(update_data)
            
            save_players(players)
            return ply
        
    raise ValueError(
        "Player not found"
    )
#--------Edit player
def edit_player(player_id:int, player_data:Player_Update):
    players = load_players()
    
    for ply in players:
        if ply["id"] == player_id:
            
            update_ply= player_data.model_dump(
                exclude_unset=True
            )
            
            
            if "jersey_number" in update_ply:
                
                if is_jersey_number_taken(
                    update_ply["jersey_number"],
                    exclude_player_id=player_id
                ):
                    raise ValueError(
                        "jersey number already exists."
                    )
            
            ply.update(update_ply)
            
            save_players(players)
            
            return ply
        raise ValueError(
            "Player not found"
        )
                
    #--------delete one 
def delete_player(player_id:int):
    players = load_players()
    
    for ply in players:
        if ply["id"]==players:
            players.remove(ply)
            
            save_players(players)
            
            return {
                "message":"Player was deleted",
                "deleted player":ply
            }
    raise ValueError("player not found")
#----------delete all
def delete_all():
    players = load_players()
    
    if not players:
        raise ValueError(
            "No players to be deleted"
        )
        
    deleted_count = len(players)
        
    save_players([])
    
    return {
        "message": "All players deleted ",
        "delete count":deleted_count
    }