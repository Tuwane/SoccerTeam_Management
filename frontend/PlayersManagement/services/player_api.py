#Comminication of Two diff App

import httpx

#BASE_URL = "http://192.168.137.2:9000"
BASE_URL = "http://192.168.137.2:9000"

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
    
    
    
    
    #Temp Test
    
if __name__=="__main__":
    
    players = get_players()
    print("\nPlayers status")
    
    for p in players:
        print(p)