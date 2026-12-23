
from app.schemas import HouseFeatures
from pydantic import ValidationError


# Données correctes
good = {
    "area_m2": 120,
    "bedrooms": 3,
    "bathrooms": 2,
    "age_years": 10,
    "distance_center_km": 5.5,
    "neighborhood": "Maarif"
}

print("Test des données correctes :")
print(HouseFeatures.model_validate(good))


# Données incorrectes
bad = {**good, "area_m2": -50}

print("\nTest des données incorrectes :")

try:
    HouseFeatures.model_validate(bad)

except ValidationError as error:
    print("Données rejetées :")
    print(error)
