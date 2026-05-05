#pip install scikit-learn

import math

# scikit_learn.org fonction haversine 
# Fonction pour calculer la distance haversine
def haversine(lat1, lon1, lat2, lon2):
    R = 6371
    phi1 = math.radians(lat1)
    phi2 = math.radians(lat2)
    d_phi = math.radians(lat2 - lat1)
    d_lambda = math.radians(lon2 - lon1)

    a = math.sin(d_phi / 2) ** 2 + math.cos(phi1) * math.cos(phi2) * math.sin(d_lambda / 2) ** 2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return R * c

# Position de base
user_location = (48.8566, 2.3522)

taxis = [
    {"id": "TX001", "lat": 48.8570, "lon": 2.3500},
    {"id": "TX002", "lat": 48.8660, "lon": 2.3330},
    {"id": "TX003", "lat": 48.8000, "lon": 2.4000},
]

def find_closest_taxi(user_lat, user_lon, taxis):
    closest_taxi = None
    min_distance = float('inf')

    for taxi in taxis:
        distance = haversine(user_lat, user_lon, taxi["lat"], taxi["lon"])
        if distance < min_distance:
            min_distance = distance
            closest_taxi = taxi

    return closest_taxi, min_distance

# Lancer l'exécution
closest, distance = find_closest_taxi(user_location[0],user_location[1], taxis)
print(f"Taxie le plus proche : {closest['id']} à {distance:.2f} km")