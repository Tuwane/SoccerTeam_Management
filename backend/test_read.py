from database.connection import SessionLocal
from database.models import Player

db = SessionLocal()

try:
    players = db.query(Player).all()
    
    for player in players:
        print(
            player.id,
            player.first_name,
            player.last_name,
            player.jersey_number
        )
        
finally:
    db.close()