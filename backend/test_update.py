from database.connection import SessionLocal
from database.models import Player

db = SessionLocal()

try:
    player = db.query(Player).filter(
        Player.jersey_number == 99
    ).first()
    
    if player:
        print("Before",player.jersey_number)
        
        player.jersey_number = 10
        
        db.commit()
        
        db.refresh(player)
        
        print("After:", player.jersey_number)
        print("Player updated succefully!!")
        
    else:
        print("Player not update")
              
except Exception as error:
    db.rollback()
    print("Databse error:", error)
    
finally:
    db.close()