# PLAYERS MANAGEMENT SYSTEM
### Project Documentation

**Project:** Players Management System  
**Developer:** Mohapi Mofokeng  
**Project Code:** flet067  
**Status:** Backend CRUD Completed – Frontend Integration Next

---

## 1. Project Overview

Players Management System is a soccer team management application designed to help local football coaches register, organise and manage their players.

The system aims to simplify player administration by providing a central place to store and manage player information.

The long-term goal is to develop a practical application that local football coaches can use to manage their teams more efficiently.

## 2. Project Objectives

- Register new soccer players.
- Retrieve all registered players.
- Search for individual players using their IDs.
- Update existing player information.
- Delete individual players.
- Delete all registered players.
- Provide an easy-to-use graphical interface for coaches.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Flet 1.0.5 | Frontend development |
| FastAPI | Backend and REST API |
| Pydantic | Data validation and schemas |
| JSON | Temporary data storage |
| HTTP | Communication between frontend and backend |
| Swagger UI | API testing and documentation |

**Future technologies:**
- SQLite
- SQLAlchemy
- Database integration

## 4. System Architecture

The application follows a separated frontend and backend architecture.

### Frontend
Built with Flet.

Responsibilities:
- User interface.
- Player registration forms.
- Player information display.
- Editing player information.
- Deleting players.
- Dashboard and navigation.

### Backend
Built with FastAPI.

Responsibilities:
- Receive HTTP requests.
- Validate incoming information.
- Execute business logic.
- Manage player records.
- Return JSON responses.

### Storage
Currently uses JSON files.

The backend handles reading and writing player information.

The frontend does not access JSON files directly. All communication happens through the FastAPI API.

## 5. Backend Project Structure

The backend follows a modular architecture.

- `main.py` – Creates and configures the FastAPI application.
- `routers/` – Defines API endpoints.
- `schemas/` – Defines data validation models.
- `services/` – Contains business logic and CRUD operations.
- `storage/` – Handles JSON file operations.
- `data/` – Stores player information in JSON format.

## 6. Implemented CRUD Operations

All six API operations have been implemented and tested.

| Operation | HTTP Method | Function |
|---|---|---|
| Register player | POST | Create a new player |
| Retrieve all players | GET | Return all registered players |
| Retrieve player by ID | GET | Find a specific player |
| Update player | PATCH | Modify existing player information |
| Delete player by ID | DELETE | Remove a specific player |
| Delete all players | DELETE | Remove all registered players |

### API Testing

Swagger UI is used to test the backend endpoints.

All implemented CRUD operations have been successfully tested.

## 7. Data Management

Player information is currently stored in JSON files.

The backend uses dedicated storage functions to load and save player records.

Player IDs help identify individual records during retrieval, updating and deletion.

This approach allows development to continue before introducing a relational database.

## 8. Development Progress

### Completed
- Project architecture planning.
- Frontend and backend separation.
- Flet frontend environment setup.
- FastAPI backend setup.
- Player creation schemas.
- Player update schemas.
- JSON storage implementation.
- Player registration.
- Retrieve all players.
- Retrieve player by ID.
- Update player information.
- Delete player by ID.
- Delete all players.
- CRUD testing using Swagger UI.

### Next Development Phase: Frontend Integration

The next milestone is connecting Flet to FastAPI.

Planned tasks:

1. Establish communication between Flet and FastAPI.
2. Retrieve and display registered players.
3. Build the player registration interface.
4. Implement player editing.
5. Implement individual player deletion.
6. Implement delete-all confirmation.
7. Improve dashboard design and user experience.

## 9. Future Development

Once frontend and backend integration is complete, the project will progress towards:

- SQLite database integration.
- SQLAlchemy ORM.
- Improved error handling.
- Player search and filtering.
- Team management.
- Player statistics.
- Coach-friendly dashboard.
- Improved application security.

## 10. Project Vision

The Players Management System is intended to become a practical software solution for local football coaches.

The project also serves as a full-stack software engineering learning project, demonstrating frontend development, backend development, REST API architecture, data validation, CRUD operations and database integration.

**Developer:** Mohapi Mofokeng

**Project:** Players Management System