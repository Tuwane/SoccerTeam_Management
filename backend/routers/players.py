from fastapi import (
    APIRouter,
    HTTPException,
    status,
    Depends
)
from schemas.players import Player_Create, Player_Update

from services.player_db_service import(
    create_player,
    get_all_players,
    get_player_by_id,
    edit_player,
    delete_player,
    delete_all
    
)
from sqlalchemy.orm import Session
from database.connection import get_db
from exceptions.player_exception import DuplicateJerseyNumberError



import os
ENABLE_DELETE_ALL = os.getenv(
    "ENABLE_DELETE_ALL",
    "true"
).lower() == "true"

router = APIRouter(
    prefix="/players",
    tags=["Players"]
)


@router.get("/")
def read_all(db: Session = Depends(get_db)):
    
    return get_all_players(db)

@router.get("/{player_id}")
def read_player(
    player_id:int, 
    db:Session = Depends(get_db)
):
    try:
        return get_player_by_id(db, player_id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )

@router.post("/")
def register_player(
    player_data: Player_Create,
    db:Session = Depends(get_db)
):
    try:
        return create_player(db, player_data)
    except DuplicateJerseyNumberError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )

@router.patch("/{player_id}")
def update(player_id:int,
           player_data:Player_Update,
           db:Session = Depends(get_db)
           ):
    try:
        return edit_player(db, player_id,player_data)
    
    except DuplicateJerseyNumberError as error:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=str(error)
        )
@router.delete("/{player_id}")
def delete_player_single(
    player_id:int,
    db:Session = Depends(get_db)
):
    try:
        return delete_player(db,player_id)
    
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
        )



if ENABLE_DELETE_ALL:
    
    @router.delete("/")
    def delete_all_players_route(
        db: Session = Depends(get_db)
    ):
        try:
            return delete_all(db)
        
        except Exception:
            raise HTTPException(
                status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                detail="Unable to delete all players"
            )

