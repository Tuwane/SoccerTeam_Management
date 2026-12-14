from sqlalchemy import (
    Column,
    Integer,
    String,
    Boolean
)

from database.connection import Base


class Player(Base):
    __tablename__ = "players"

    id = Column(Integer, primary_key=True, index=True)

    first_name = Column(String(30), nullable=False)

    middle_name = Column(String(30), nullable=True)

    last_name = Column(String(30), nullable=False)

    nick_name = Column(String(30), nullable=True)

    age = Column(Integer, nullable=False)

    jersey_number = Column(Integer, unique=True, nullable=False)

    position = Column(String(20), nullable=False)

    player_role = Column(String(40), nullable=False)

    is_active = Column(
        Boolean, default=True,
        server_default="true",nullable=False)