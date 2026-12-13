import json
import os
from pathlib import Path



BASE_DIR = Path(__file__).resolve().parent.parent

STORAGE_DIR = Path(
    os.getenv(
        "PLAYERS_STORAGE_DIR",
        str(BASE_DIR / "storage_team")
    )
)

PLAYER_FILE = BASE_DIR / "storage_team"/"players.json"

#-------we load file here
def load_players() -> list[dict]:
    
    try:
        if not PLAYER_FILE.exists():
            #if no file create
            PLAYER_FILE.parent.mkdir(parents=True,exist_ok=True)
            return []
            
        with open(PLAYER_FILE,"r" ,encoding="utf-8") as play:
            players = json.load(play)
            
        
        if not isinstance(players, list):
            raise ValueError(
                "player storage must contain json list not dict"
            ) 
        return players
    
    except json.JSONDecodeError as error:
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
        PLAYER_FILE.parent.mkdir(
            parents=True,
            exist_ok=True
        )
        
        with open(PLAYER_FILE, "w", encoding="utf-8") as play:
            json.dump(players,play, indent=4)
            
    except OSError as error:
        raise RuntimeError(
            "Unable to save player records"
        )    from error
