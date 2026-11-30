import json
from pathlib import Path
from schemas.players import Player_Create


BASE_DIR = Path(__file__).resolve().parent.parent

PLAYER_FILE = BASE_DIR / "storage_team"/"players.json"

#-------we load file here
def load_players() -> list[dict]:
    
    try:
        if not PLAYER_FILE.exists():
            #if no file create
            PLAYER_FILE.parent.mkdir(parents=True,exist_ok=True)
            
            with open(PLAYER_FILE,"r" ,encoding="utf-8") as play:
                players = json.load(play)
        
        if not isinstance(players, list):
            raise ValueError(
                "player storage must contain json list not dict"
            ) 
        return players
    
    except json.JSONDecodeError:
        raise RuntimeError(
            "Player Json file contain invalid data"
        ) from error
        
    except OSError as error:
        raise RuntimeError(
            "Unable to read file "
        ) from error
#---We save file here

def save_players(players: list[dict])->None:
    
    try:
        with open(PLAYER_FILE, "w", encoding="utf-8") as play:
            json.dump(players,play, indent=4)
            
    except OSError as error:
        raise RuntimeError(
            "Unable to save player records"
        )    from error
#------we generate new id 
def generate_player_id(players:list[dict])->int:
    if not players:
        return 1
    return max(player["id"] for player in players ) + 1

def is_jersey_number_taken(
    jersey_number:int,
    players: list[dict],
    exclude_player_id:int | None = None
) -> bool:
    
    return any(
        player["jersey_number"] == jersey_number
        and player["id"] != exclude_player_id
        for player in players
    )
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
        players=players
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