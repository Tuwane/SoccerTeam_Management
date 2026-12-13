PlayersManagement — Architecture & Project Structure

A cross-platform soccer team management system built with a Flet frontend and a FastAPI backend, following a clean Separation of Concerns (SoC) architecture.

1. Directory Structure


Current Structure

Show Code
Download diagram SVG

Target Refactor Structure (Next Phase)

Show Code
Download diagram SVG

2. Main Application & Page Layout


Navigation Shell (main.py)

Show Code
Download diagram SVG

Players Page Wireframe (pages/players.py)

Show Code
Download diagram SVG

3. System Architecture & Separation of Concerns


Layer Responsibilities

• services/player_api.py: Handles all HTTP communication with the FastAPI backend.
• pages/players.py: Coordinates page state, event handlers, and UI components.
• components/player_table.py: Renders player records inside a Flet DataTable.

System Deployment Mapping

text
FLET APPLICATION (Desktop)
        │
        │  HTTP Request
        ▼
FASTAPI SERVER (Laptop / Host)
        │
        ▼
PLAYER SERVICE
        │
        ▼
JSON STORAGE (players.json)
Use code with caution.

Data Read Flow

Show Code
Download diagram SVG

4. Feature Workflows


Unified Form Design (player_form())

A single reusable form component handles both creating and updating player records:
Show Code
Download diagram SVG

Player Registration Modal & Flow

Show Code
Download diagram SVG
Show Code
Download diagram SVG

Player Editing Workflow

text
PLAYER TABLE
     │
     │  Click Edit
     ▼
open_edit_form(player)
     │
     ▼
player_form(player=player)  <-- Pre-populated Form Dialog
     │
     │  User modifies fields & submits
     ▼
submit_player()
     │
     ▼
update_player_handler(id, data)
     │
     ▼
update_player()  ──►  FastAPI (HTTP PATCH)  ──►  edit_player()  ──►  players.json
     │
     ▼
get_players()
     │
     ▼
Refresh Player Table & Statistics
Use code with caution.

Search Architecture

Show Code
Download diagram SVG
(Note: Currently supports instant client-side filtering on loaded player records, with room to scale to backend query parameters via player_api.py.)

5. Future Roadmap (Next Phases)

Buid SQL Data base