from enum import Enum
from pydantic import BaseModel,Field

#----players Position-----composite here
class Position(str, Enum):
    GOALKEEPER = "GOALKEEPER"
    DEFENDER = "DEFENDER"
    MIDFIELDER = "MIDFIELDER"
    FORWARD = "FORWARD"
    
    
#-------Players Roles-------composite here
class Player_Role(str, Enum):
    GOALKEEPER = "GOALKEEPER"
    CENTRE_BACK = "CENTRE_BACK"
    LEFT_BACK = "LEFT_BACK"
    RIGHT_BACK = "RIGHT_BACK"
    DEFENSIVE_MIDFIELDER = "DEFENSIVE_MIDFIELDER"
    CENTRAL_MIDFIELDER = "CENTRAL_MIDFIELDER"
    ATTACKING_MIDFIELDER = "ATTACKING_MIDFIELDER"
    LEFT_WINGER = "LEFT_WINGER"
    RIGHT_WINGER = "RIGHT_WINGER"
    STRIKER = "STRIKER"
    
    
#---------BaseModel for player Reg-
class Player_Create(BaseModel):
    first_name : str = Field(min_length=8,max_length=30)
    middle_name : str  | None = None
    last_name : str = Field(min_length=8,max_length=30)
    nick_name : str  | None = None
    age:int = Field(ge = 8, le=50)
    jersey_number : int= Field(ge = 1 , le=99)
    position : Position
    player_role : Player_Role

#---------BaseModel for updating players---------

class Player_Update(BaseModel):

    first_name: str | None = Field(default=None, min_length=8, max_length=30)

    middle_name: str | None = None

    last_name: str | None = Field(default=None, min_length=8, max_length=30)

    nick_name: str | None = None

    age: int | None = Field(default=None, ge=8, le=50)

    jersey_number: int | None = Field(default=None, ge=1, le=99)

    position: Position | None = None

    player_role: Player_Role | None = None
    
class PlayersRespo(Player_Create):
    id:int
    is_active:bool