from sqlalchemy.orm import Session
from database.models import Player

from schemas.players import Player_Create,Player_Update
from exceptions.player_exception import DuplicateJerseyNumberError
 


                                                    


def get_all_players(db:Session):
    players = db.query(Player).all()
    
    return players




def get_player_by_id(db:Session, player_id:int):
    player = db.query(Player).filter(
        Player.id == player_id
    ).first()
    
    if player is None:
        raise ValueError("Player not found")
    
    return player
def create_player(db: Session, player_data:Player_Create):
    if is_jersey_number_taken(db,player_data.jersey_number):
        raise DuplicateJerseyNumberError(
            f"Jersey number{player_data.jersey_number} is already assigned."
        )
        
    new_player = Player(
        **player_data.model_dump(mode="json"),
        is_active=True
    )
    
    db.add(new_player)
    
    try:
        db.commit()
        db.refresh(new_player)
    except Exception:
        db.rollback()
        raise
    return  new_player


def edit_player(db:Session, player_id:int, player_data:Player_Update):
    player = get_player_by_id(db, player_id)
    
    update_data = player_data.model_dump(
        exclude_unset=True,
        mode="json"
        
    )
    #check jersey number not dublicate
    if is_jersey_number_taken(
        db,
        update_data["jersey_number"],
        exclude_player_id=player_id
    ):
        raise DuplicateJerseyNumberError(
            f"Jersey number update_data {['jersey_number']} is already assigned "
        )
        
    for field, value in update_data.items():
        setattr(player, field, value)
        
    try:
        db.commit()
        db.refresh(player)

    except Exception:
        db.rollback()
        raise
    return player

def delete_player(db: Session, player_id:int):
    player = get_player_by_id(db, player_id)
    
    db.delete(player)
    
    try:
        db.commit()
        
    except Exception:
        db.rollback()
        raise
    return {
        "message":"Player deleted succefully",
        "delete_player": player_id
    }
    
def is_jersey_number_taken(
    db:Session,
    jersey_number: int, 
    exclude_player_id: int | None = None
):
    query = db.query(Player).filter(
        Player.jersey_number == jersey_number
    )
    
    
    if exclude_player_id is not None:
        query = query.filter(Player.id != exclude_player_id)
        
        
    return query.first() is not None


def delete_all(db: Session):
    
    try:
        db.query(Player).delete()
        db.commit()
        
    except Exception:
        db.rollback()
        raise
    
    return {
        "Message":"All Players deleted succefuly"
    }