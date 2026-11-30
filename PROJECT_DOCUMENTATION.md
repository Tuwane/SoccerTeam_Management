Players Management System

Development Progress Report

Project: Players Management System
Frontend: Python Flet
Backend: Python FastAPI
Data Storage: JSON
Status: Backend service development – CRUD implementation

1. Project Overview

The Players Management System is designed to help local football coaches manage their teams more efficiently. The application aims to simplify player registration, record management, and team administration.

The project is being developed using a separate frontend and backend architecture, allowing the user interface and application logic to operate independently.

2. Project Architecture

The project is divided into two main components:

Frontend (Flet): Responsible for the application's user interface and user interaction.

Backend (FastAPI): Responsible for processing requests, validating information, managing player records, and handling application logic.

For the initial development phase, JSON files are being used for data storage. SQLite and SQLAlchemy are planned for a future database integration phase.

3. Backend Development Completed So Far

The backend has been organised into separate modules:

Schemas: Created Pydantic models for player registration and updates using Player_Create and Player_Update.

Services: Implemented player management functions.

Storage: Created functions to load and save player records in JSON.

Data Management: Established automatic player ID generation and jersey number uniqueness checks.

4. Player Management Operations (CRUD)

The following operations have been implemented in the service layer:

Operation

Function

Purpose

Create

create_player()

Register a new player.

Read

get_all_players()

Retrieve all registered players.

Read

get_player_by_id()

Retrieve a specific player.

Update

edit_player()

Edit existing player information.

Delete

delete_player()

Delete an individual player.

Delete

delete_all_players()

Delete all registered players.

5. Validation and Data Integrity

Pydantic is used to validate player information, including names, age, jersey numbers, positions, and player roles.

Additional business rules include:

Automatic generation of unique player IDs.

Prevention of duplicate jersey numbers.

Partial player updates using model_dump(exclude_unset=True).

JSON storage error handling.

6. Next Development Phase

The next phase will focus on:

Connecting the service functions to FastAPI endpoints through the players router.

Implementing HTTP error handling using HTTPException.

Testing the API using Swagger UI (/docs).

Connecting the Flet frontend to the FastAPI backend.

Testing the complete application.

Introducing SQLite and SQLAlchemy for database management.

Project Vision

The long-term goal is to develop a practical player management solution that local football coaches can use to register, organise, and manage their teams.

Developer: Mohapi Mofokeng
Project: Players Management System