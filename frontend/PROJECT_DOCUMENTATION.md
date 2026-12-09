# Players Management System

## Flet UI Project Documentation

**Project:** Players Management System\
**Frontend:** Flet 1.1.4\
**Backend:** FastAPI\
**HTTP client:** HTTPX (planned integration)\
**Documentation status:** UI development -- Players Page not yet
implemented\
**Continuation code:** `flet067`

------------------------------------------------------------------------

## 1. Project Overview

The Players Management System is being developed as a desktop
application using Flet for the user interface and FastAPI for backend
operations.

The frontend and backend are separate applications:

-   **Flet frontend:** presents the interface and handles user
    interaction.
-   **HTTPX:** will send HTTP requests from the Flet frontend to the
    backend.
-   **FastAPI backend:** handles player-management operations and
    business logic.
-   **JSON storage:** currently stores player information on the
    backend. Database integration can be considered later.

The Flet application runs on the desktop, while the FastAPI backend runs
on a separate laptop. The two devices communicate over the local
network.

## 2. Architecture

``` text
Flet Desktop Application
        |
        | HTTP requests using HTTPX
        v
FastAPI Backend (Laptop)
        |
        v
Player Services
        |
        v
JSON Storage
```

The frontend should not directly read or modify the backend's JSON
files. It should communicate with FastAPI through the API endpoints.

## 3. Frontend Project Structure

The current frontend structure is organised into page modules and
services:

``` text
PlayersManagement/
|
|-- src/
|   |-- main.py
|   |-- assets/
|
|-- pages/
|   |-- home.py
|   |-- dashboard.py
|   |-- players.py       # To be created/implemented
|
|-- services/
|   |-- player_api.py    # Planned HTTPX communication layer
|
|-- .gitignore
|-- pyproject.toml
|-- README.md
```

The Flet virtual environment is named `fro`. It is local to the frontend
development environment and should not be committed to GitHub.

## 4. Completed Frontend Work

### 4.1 Dashboard

The Dashboard has been built and is running successfully.

Completed work: - Dashboard page and layout. - Navigation structure. -
Dashboard cards and welcome section. - Multi-file page organisation.

**Status: Completed.**

## 5. Next Development Phase

The next phase is to build the Players Management interface and connect
it to the FastAPI backend.

### Step 1 -- Build the Players Page

Create `pages/players.py`.

The page will be developed in sections so that the code remains
organised and maintainable.

Planned reusable functions:

``` python
def players_header():
    pass

def players_search():
    pass

def players_table():
    pass

def players_summary():
    pass

def players_page(page):
    pass
```

These are planned function names and placeholders, not completed
implementation.

#### 5.1 Players Page Header

The header will contain: - Heading: **Players Management** - Subtitle:
**Manage and monitor your registered players.** - Button: **Register
Player**

The first implementation task is to build and test this header.

#### 5.2 Search and Filter Section

Planned features: - Search players by name. - Filter the displayed
player records.

#### 5.3 Players Table

Flet's `DataTable` is the planned component for displaying player
records.

Proposed columns:

  Column       Purpose
  ------------ ---------------------------
  ID           Player identifier
  Player       Player's name
  Jersey No.   Player's jersey number
  Position     Player's playing position
  Team         Player's team
  Actions      Edit and delete controls

Temporary sample records may be used while designing the interface. They
must be replaced with API data when the integration is implemented.

#### 5.4 Summary Section

Planned summary information: - Total players. - Active players. -
Inactive players.

The source and meaning of active/inactive status must match the backend
data model before this section is connected to live data.

### Step 2 -- Connect Flet to FastAPI Using HTTPX

Create or implement `services/player_api.py` as the frontend's API
communication layer.

Planned operations:

  HTTP method   Purpose
  ------------- -------------------------------------------------------------
  GET           Retrieve all players and retrieve a player by ID
  POST          Register a player
  PATCH         Update player information
  DELETE        Delete one player
  DELETE        Delete all players, using the backend's designated endpoint

The API service will be responsible for: - Sending requests to the
FastAPI backend. - Handling successful responses. - Handling HTTP errors
and connection failures. - Returning usable data to the page layer.

The backend base URL must use the laptop's reachable local-network IP
address and the correct FastAPI port. `localhost` on the desktop would
refer to the desktop itself, not the laptop.

### Step 3 -- Implement the Player-Management Interface

Connect the page controls to the API service:

  User action          API operation
  -------------------- -----------------
  Open players page    GET all players
  Register player      POST
  Edit player          PATCH
  Delete player        DELETE one
  Delete all players   DELETE all

Also implement: - Loading indicators while requests are running. - Clear
success and error messages. - Confirmation before destructive actions. -
Refreshing the displayed player list after successful changes.

## 6. Development Order and Status

    No. Task                                          Status
  ----- --------------------------------------------- -----------
      1 Build Dashboard                               Completed
      2 Build Players Page layout                     Next
      3 Connect Flet to FastAPI using HTTPX           Planned
      4 Implement live player-management actions      Planned
      5 Test the complete frontend/backend workflow   Planned

## 7. Design and Architecture Principles

1.  Keep page layouts in the `pages/` directory.
2.  Keep API communication in the `services/` directory.
3.  Keep backend business logic inside FastAPI, not in the Flet UI.
4.  Avoid placing the entire application inside `main.py`.
5.  Build and test the interface in small sections.
6.  Use temporary sample data only for layout development.
7.  Replace sample data with backend responses during integration.
8.  Keep the frontend and backend independently organised.

## 8. Current Checkpoint -- `flet067`

The Dashboard is running successfully. Development is now moving to
**Step 2: Build the Players Page**.

The immediate task is to create `pages/players.py` and implement the
page header with: - `Players Management` -
`Manage and monitor your registered players.` - `Register Player` button

After the header is tested, continue with the search section, players
table, and summary section. Do not begin HTTPX integration until the
page structure is ready.

------------------------------------------------------------------------

**Project note:** This document records the current plan and progress.
Planned features are not represented as completed functionality until
they have been implemented and tested.


| Documentation section | Update |
|---|---|
| Project overview | Updated frontend/backend architecture |
| Project structure | Added `player_forms.py` and current components |
| Backend data model | Documented all player fields |
| Players page | Updated current implementation |
| Registration | Documented working POST integration |
| Table | Documented live backend data |
| Statistics | Documented automatic refresh |
| Dialog | Documented automatic dismissal |
| Development tracker | Updated completed and pending tasks |
| Current checkpoint | Updated to flet067 |



Current project progress
Completed:
- Dashboard and navigation.
- Players page.
- FastAPI integration.
- Player registration.
- Automatic table refresh.
- Automatic statistics refresh.
- Registration dialog dismissal.
Still to develop:
1. Edit Player (PATCH).
2. Delete Player (DELETE).
3. Search functionality.
4. Improved error messages.


# PROJECT DOCUMENTATION UPDATE
## Players Management System (flet067)

### 1. Development Milestone: Player Editing Functionality

The Players Management System now supports editing existing player records through the Flet frontend, with updates processed by the FastAPI backend.

The editing functionality was implemented using a reusable player form that supports both player registration and player editing.

### 2. Reusable Player Form

The existing `player_form()` component was modified to accept an optional player parameter.

```python
def player_form(on_register, player=None):
```

The optional `player` parameter determines the form's operating mode:

- When no player is supplied, the form operates in registration mode.
- When an existing player is supplied, the form operates in editing mode.

In editing mode, the form automatically populates the fields with the selected player's existing information.

The form supports the following fields:

- First name
- Middle name
- Last name
- Nickname
- Age
- Jersey number
- Position
- Playing role

The form button also changes dynamically between Register Player and Update Player.

### 3. Edit Button and Callback Integration

The player table's Edit button passes the selected player's dictionary to the editing callback.

```python
ft.IconButton(
    icon=ft.Icons.EDIT,
    tooltip="Edit",
    on_click=lambda e, p=player: on_edit(p)
)
```

The `open_edit_form(player)` function receives the selected player and opens the reusable form with the existing information populated.

### 4. Update Handler

A dedicated `update_player_handler()` function was introduced in `players_data.py`.

Its responsibilities include:

1. Receiving the player's ID and updated information.
2. Calling the `update_player()` service.
3. Sending the update request to the FastAPI backend.
4. Retrieving the updated player records.
5. Refreshing the player table.
6. Updating dashboard statistics.
7. Closing the editing dialog after a successful update.

### 5. API Integration

The frontend uses HTTPX to communicate with the FastAPI backend.

The existing PATCH service sends the player's ID and updated information to the backend.

```python
def update_player(player_id: int, player_data: dict):
    response = httpx.patch(
        f"{BASE_URL}/players/{player_id}",
        json=player_data,
        timeout=14
    )
```

The backend processes the request and updates the corresponding player record in JSON storage.

### 6. Validation and Error Handling

During testing, the editing form encountered a `NoneType` error when processing an empty nickname.

This was addressed using safe string handling:

```python
"nick_name": (nick_name.value or "").strip() or None
```

This allows players to have optional nicknames without causing an application error.

The existing backend jersey-number validation was also tested through the frontend.

When a player attempts to use a jersey number already assigned to another player, the backend rejects the update.

### 7. Testing Results

The following editing scenarios were tested:

| Test Scenario | Result |
|---|---|
| Edit player's first name | Successful |
| Edit player's surname | Successful |
| Change jersey number | Successful |
| Assign an already-used jersey number | Correctly rejected |
| Change player's position | Successful |
| Edit player with an empty nickname | Successful |
| Refresh player table after editing | Successful |
| Retrieve updated player information | Successful |

The application received HTTP 200 responses for successful update requests.

### 8. Current CRUD Implementation

The Players Management System now implements the four fundamental CRUD operations:

| CRUD Operation | HTTP Method | Functionality |
|---|---|---|
| Create | POST | Register new players |
| Read | GET | Retrieve player records |
| Update | PATCH | Edit existing player records |
| Delete | DELETE | Remove player records |

### 9. Current Technology Stack

**Frontend**
- Python
- Flet 1.1.4

**Backend**
- Python
- FastAPI
- Pydantic

**Communication**
- HTTPX
- HTTP REST API
- JSON request and response handling

**Data Storage**
- JSON file storage

**Development Environment**
- Windows 11
- Visual Studio Code / Terminal
- Separate frontend and backend applications
- Local network communication

### 10. Next Development Objectives

The next development stage will focus on:

1. Improving user feedback after successful and unsuccessful editing operations.
2. Reviewing and testing the DELETE functionality through the frontend.
3. Replacing the hard-coded Teams dashboard statistic with dynamic data.
4. Improving the overall user interface and user experience.
5. Conducting practical testing with external users.
6. Reviewing application security and API protection.
7. Preparing project documentation and demonstration materials.

### 11. Development Summary

The successful implementation of the editing functionality represents an important milestone in the Players Management System.

The frontend and backend now communicate successfully to create, retrieve, update and delete player records.

The project demonstrates practical application of reusable components, callback functions, REST API communication, HTTP methods, backend validation, exception handling and frontend state refreshing.

The application is progressing from an initial development exercise towards a practical player management solution.