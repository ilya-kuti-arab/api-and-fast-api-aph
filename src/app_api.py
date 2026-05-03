import requests

baseUrl = "http://127.0.0.1:8000/"

def get_item():
    url = f"{baseUrl}/getitems/"
    response = requests.get (url)
    if response.status_code == 200:
        response = response.json()
        return response
    
print (get_item())