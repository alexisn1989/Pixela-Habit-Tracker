from datetime import datetime
import requests
import os

pixela_endpoint = "https://pixe.la/v1/users"
USERNAME = "alexisn1989"
TOKEN = "Aj3093r6y9"
GRAPH_ID = "graph"

header = {"X-USER-TOKEN": TOKEN}

graph_endpoint = f"{pixela_endpoint}/{USERNAME}/graphs"
pixels_creation_endpoint = f"{graph_endpoint}/{GRAPH_ID}"

today = datetime.now()
date_today = today.strftime("%Y%m%d")

# ── CREATE pixel ──────────────────────
pixels_data = {
    "date": date_today,
    "quantity": input("How many miles did you bike today? "),
}
# response = requests.post(url=pixels_creation_endpoint, json=pixels_data, headers=header)
# print(response.text)

# ── READ graph ────────────────────────
# response = requests.get(url=graph_endpoint, headers=header)
# print(response.text)

# ── UPDATE pixel ──────────────────────
pixel_update_endpoint = f"{pixels_creation_endpoint}/{date_today}"
new_pixels_data = {"quantity": "7.2"}
# response = requests.put(url=pixel_update_endpoint, json=new_pixels_data, headers=header)
# print(response.text)

# ── DELETE pixel ──────────────────────
delete_endpoint = f"{pixels_creation_endpoint}/{date_today}"
response = requests.delete(url=delete_endpoint, headers=header)
print(response.text)