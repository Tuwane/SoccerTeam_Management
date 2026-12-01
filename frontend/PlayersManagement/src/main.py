import sys
from pathlib import Path


import flet as ft
from pages.dashboard import dashboard_page

PROJECT_ROOT = Path(__file__).resolve().parent.parent
sys.path.append(str(PROJECT_ROOT))

def main(page:ft.Page):
    
    page.title="Players Management"
    page.window.width = 700
    page.window.width = 500
    
    
    page.add(
        dashboard_page()
    )
    
    
if __name__ == "__main__":
    ft.run(main)