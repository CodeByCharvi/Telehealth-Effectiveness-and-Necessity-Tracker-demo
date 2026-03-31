import requests
import json
url = "https://healthsites.io/api/v2/facilities/"
params = {
    "api-key": "demo",          
    "country": "United States", 
    "bbox": "-168,54,-130,72"   # Alaska's coordinates (left,bottom,right,top)
}
print("Fetching Alaska health sites...")
response = requests.get(url, params=params)
data = response.json()
with open("alaska_health.geojson", "w") as f:
    json.dump(data, f)
    print("Done! Found", len(data), "health facilities in Alaska")
print("Saved to alaska_health.geojson")
