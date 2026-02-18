import requests

url = "https://overpass.kumi.systems/api/interpreter"

query = """
[out:json][timeout:25];
(
  node["amenity"="cafe"](12.97,77.59,12.99,77.61);
);
out;
"""


try:
    response = requests.get(url, params={'data': query}, timeout=60)

    if response.status_code != 200:
        print("Server returned status:", response.status_code)
        print(response.text[:500])
        exit()

    if not response.text.strip():
        print("Empty response from server.")
        exit()

    data = response.json()

    elements = data.get('elements', [])
    print(f"\nTotal cafes found: {len(elements)}\n")

    unnamed = []

    for cafe in elements:
        tags = cafe.get('tags', {})
        if 'name' not in tags:
            unnamed.append(cafe)

    print(f"Cafes without name tag: {len(unnamed)}\n")

    for cafe in unnamed[:10]:
        lat = cafe.get('lat')
        lon = cafe.get('lon')
        print(f"- Unnamed cafe at: {lat}, {lon}")

except Exception as e:
    print("Error:", e)
