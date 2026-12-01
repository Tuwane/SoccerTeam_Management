from fastapi import APIRouter,HTTPException,status
from schemas.players import Player_Create, Player_Update
from services.player_service import (
    create_player,
    get_all_players,
    get_player_by_id,
    edit_player,
    delete_player,
    delete_all
) 
                                



router = APIRouter(
    prefix="/players",
    tags=["Players"]
)

@router.get("/")
async def read_all():
    try:
        return get_all_players()
    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error)
        )
                

@router.post("/")
def register_player(player_data:Player_Create):
    try:
        return create_player(player_data)
    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error)
        )
     
    
    except ValueError as error:
        raise HTTPException(
            status_code = status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )

@router.get("/{player_id}")
async def read_player(player_id:int):
    try:
        return get_player_by_id(player_id)
    except ValueError as error:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=str(error)
        )
    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error)
        )
        
@router.patch("/{player_id}")
def update_player(player_id:int, player_data:Player_Update):
    try:
        return edit_player(player_id , player_data)
    
    
    except ValueError as error:
            raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(error)
            )
    except RuntimeError as error:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=str(error)
        )
            
@router.delete("/{player_id}")
def delete_player_single(player_id:int):
    
    try:
        return delete_player(player_id)
    
    except ValueError as error:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=str(error)
        )
@router.delete("/")
def delete_all_players_route():
    try:
        return delete_all()
    
    except ValueError as error:
        raise HTTPException(
        status_code=status.HTTP_404_NOT_FOUND,
        detail=str(error)
        )