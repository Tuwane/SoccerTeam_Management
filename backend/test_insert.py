from database.connection import SessionLocal
from database.models import Player
db = SessionLocal()

try:
    #Checikng jersey number 99 already exists
    existing_player = db.query(Player).filter(
        Player.jersey_number == 98
        
    ).first()
    
    if existing_player:
        print("Test Player already exist!!")
        
    else:
        #creating player
        player = Player(
         first_name = "hapi",
         middle_name = "wane",
         last_name = "Gomoza",
         nick_name = "Mtjememe",
         age = 42,
         jersey_number = 98,
         position = "FORWARD",
         player_role = "STRIKER",
         is_active = True   
        )
        
        #Add Player to the session
        db.add(player)
        
        #save P
        db.commit()
        
        #Retrive the getnerate
        db.refresh(player)
        
        print("Player cratesd succeffully!!")
        print("Player ID:", player.id)
        print("Player Name: ", player.first_name, player.last_name)
except Exception as error:
    db.rollback()
    print("Database error:",error)
    
finally:
    db.close()