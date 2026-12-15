#Comminication of Two diff App

import httpx

#BASE_URL = "http://127.0.0.1:9000"
#BASE_URL = "http://192.168.137.2:9000"
BASE_URL = "https://players-management-api.onrender.com"


def get_players():
    try:
        response = httpx.get(
            f"{BASE_URL}/players/",
            timeout=10
        )
        
        response.raise_for_status()
        print("Status code ",response.status_code)
    
        return response.json()

    except httpx.RequestError as error:
        print("Connection error: {error}")
        return []
    
    except httpx.HTTPStatusError as error:
        print(f"API error : {error}")
        return []
    
    
def register_player(player_data:dict):
    
    try:
        response = httpx.post(
            f"{BASE_URL}/players/",
            json=player_data,
            timeout=10
        )
        response.raise_for_status()
        
        print("Status Code: ", response.status_code)
        
        return response.json()
    
    except httpx.HTTPStatusError as error:
        print("API error request", response.status_code)
        print(f"Connection Detail:",error.response.text)
        return None
    
    except httpx.RequestError as error:
        print(f"Connection error:",error)
        return None
    
def update_player(player_id:int, player_data:dict):
    try:
        response = httpx.patch(
            f"{BASE_URL}/players/{player_id}",
            json=player_data,
            timeout=14
        )
        response.raise_for_status()
        return response.json()
    except httpx.HTTPStatusError as er:
        print(f"API error: {er.response.text}")
        return None
    except httpx.RequestError as er:
        print(f"Connection error: {er}")
        return None
    #Temp Test

def delete_player(player_id:int):
    try:
        response = httpx.delete(
            f"{BASE_URL}/players/{player_id}",
            timeout=15
        )
        
        response.raise_for_status()
        
        return response.json()
    except httpx.HTTPStatusError as er:
        print(f"API error: {er.response}")
        return None

    except httpx.RequestError as er:
        print(f"Connection error: {er}")
        return None
if __name__=="__main__":
    
    players = get_players()
    print("\nPlayers status")
    
    
    #part of testing
    #result = register_player(new_player)
    
    print("\nRegistration result:")
    #print(result)
    
    for p in players:
        print(p)