PlayersManagement/
│
├── src/
│   ├── main.py
│   └── assets/
│
├── pages/
│   ├── home.py
│   ├── dashboard.py
│   └── players.py
│
├── services/
│   └── player_api.py
│
└── .gitignore

main page structure 

             main.py
                |
        -----------------
        |               |
     Sidebar        Content Area
        |               |
    Dashboard       Dashboard Page
    Players         Players Page

     ---------------------------------------------------------
| Players Management              [+ Register Player]    |
|                                                        |
| -----------------------------------------------------  |
| Total Players | Active Players | Inactive Players     |
|      85       |       72        |        13            |
| -----------------------------------------------------  |
|                                                        |
| Search Players                                         |
| [ Search by name or jersey number... ]                 |
|                                                        |
| -----------------------------------------------------  |
| Players List                                           |
|                                                        |
| ID | Name | Surname | Position | Jersey | Actions      |
| -----------------------------------------------------  |
|                                                        |
 ---------------------------------------------------------