from database.connection import SessionLocal
from database.models import Player

db = SessionLocal()

try:
    player = db.query(Player).filter(
        Player.jersey_number == 10
    ).first()
    
    if player:
        print("Player found:", player.first_name, player.last_name)
        
        db.delete(player)
        
        db.commit()
        
        print("Player deleted successfully!!")
        
    else:
        print("player not found!!")
        
except Exception as error:
    db.rollback()
    print("Database error:", error)
    
finally:
    db.close()