import requests
from django.shortcuts import render

API_URL = "https://dogapi.dog/api/v2/breeds"

def breed_list(request):
    response = requests.get(API_URL)
    data = response.json()
    
    breeds = data.get('data', [])  # lista de razas
    
    return render(request, 'breeds/breed_list.html', {'breeds': breeds})


def breed_detail(request, breed_id):
    response = requests.get(API_URL)
    data = response.json()
    
    breeds = data.get('data', [])
    
    # Buscar la raza por ID
    breed = None
    for b in breeds:
        if b['id'] == str(breed_id):
            breed = b
            break

    return render(request, 'breeds/breed_detail.html', {'breed': breed})