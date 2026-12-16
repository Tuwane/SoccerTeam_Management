import flet as ft
import asyncio
import requests , os

"""API_URL = [
    "http://127.0.0.1:9000/weather/",
    "http://192.168.137.2:9000/weather/",
    "http://192.168.56",
    "http://192.168.18",
    "API_BASE_URL"
]"""

API_BASE_URL = os.getevn(
    "API_BASE_URL",
    "http://127.0.0.1:9000/weather/"
)

WEATHER_URL = f"{API_BASE_URL.rstrip('/')}/weather/"

def weather_card(page:ft.Page,
                 city="Veeriniging",
                 lat=-26.6731,
                 lon = 27.9261):
    
    temperature = ft.Text(
        "--\u00B0C",
        size = 26,
        weight=ft.FontWeight.BOLD
        
    )
    
    conditions = ft.Text(
             "Awating weather Channel...",
             size=15,
             color = ft.Colors.GREY_600   
            )
    
    location = ft.Text(
        
        f"{city} Meteo Weather update",
        size=15,
        
        color=ft.Colors.GREY_600
    )
    
    weather_icon = ft.Icon(
        ft.Icons.WB_SUNNY,
        size=35,
        color = ft.Colors.AMBER_700 
    )
    
    def get_icon_style(val: int):
        if val == 0:
            return ft.Icons.WB_SUNNY, ft.Colors.AMBER_700
        elif val in (1, 2, 3):
            return ft.Icons.CLOUD, ft.Colors.BLUE_GREY_500
        elif val in (51, 53, 55, 61, 63, 65, 80, 81, 82):
            return ft.Icons.WATER_DROP, ft.Colors.BLUE_600
        elif val in (95, 96, 99):
            return ft.Icons.THUNDERSTORM, ft.Colors.DEEP_PURPLE_600
        return ft.Icons.WB_CLOUDY, ft.Colors.GREY_600
    
    async def fetch_from_backend():
        while True:
            connected = False
            for url in API_URL:
            
                try:
                        
                    response =await asyncio.to_thread(
                        requests.get, url,
                        params={"lat":lat,"lon":lon,"city": city },
                        timeout=11
                        
                        
                    )
                    response.raise_for_status()
                    data = response.json()
        
                    location.value = data["city"]
                    temperature.value =f"{data['temperature']}\u00b0C"
                    conditions.value = data["condition"]
        
                    icon, color = get_icon_style(data["weather_value"])
                    weather_icon.name = icon
                    weather_icon.color = color
                    page.update()
                    connected = True
                    break
                except Exception:
                    continue
            if not connected:
                conditions.value = "Backend offline .."
                page.update()
                
            await asyncio.sleep(600)
    page.run_task(fetch_from_backend)
        
                
    return ft.Container(
        content=ft.Row(
            controls=[
            ft.Container(
                content=ft.Icon(ft.Icons.WB_SUNNY,
                size=35,
                color = ft.Colors.AMBER_700,
                ),
                padding = 15,
                bgcolor=ft.Colors.AMBER_100,
                border_radius= 13
                            
            ),
            ft.Column(
                controls=[
                    location,
                    temperature,
                    conditions
                ],
                spacing=3,
                
                alignment=ft.MainAxisAlignment.CENTER,
                
                
            )
            ],
            vertical_alignment = ft.CrossAxisAlignment.CENTER,
            spacing=15
            
    ),
        height=185,
        padding=20,
        border_radius=13,
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(1,
        ft.Colors.GREY_200),
        shadow=ft.BoxShadow(
            blur_radius=5,
            color=ft.Colors.BLACK_12,
            offset=ft.Offset(0, 2)
        )
        
    )
    
    