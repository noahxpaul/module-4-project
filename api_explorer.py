"""
api_explorer.py

Demonstrates consuming multiple public REST APIs.
Uses:
- JSONPlaceholder
- PokeAPI
- Open-Meteo

Requirements covered:
✓ Collection GET
✓ Specific resource GET
✓ Query parameter GET
✓ Nested resource GET
✓ POST request
✓ Error handling
✓ REST concept comments
"""

import requests


def print_response_info(method, url, response):
    """Display key response information."""
    print("\n" + "=" * 60)
    print(f"METHOD: {method}")
    print(f"URI: {url}")
    print(f"STATUS: {response.status_code} {response.reason}")
    print(f"CONTENT-TYPE: {response.headers.get('Content-Type')}")
    print("=" * 60)


def safe_request(method, url, **kwargs):
    """Perform request safely without crashing."""
    try:
        response = requests.request(method, url, timeout=10, **kwargs)
        print_response_info(method, url, response)
        return response
    except requests.exceptions.RequestException as e:
        print(f"\nRequest failed: {e}")
        return None


# ---------------------------------------------------
# 1. GET COLLECTION RESOURCE
# REST Concept:
# Collection endpoint returns multiple resources.
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://jsonplaceholder.typicode.com/users"
)

if response and response.ok:
    users = response.json()
    print(f"Retrieved {len(users)} users")
    print("First user:", users[0]["name"])


# ---------------------------------------------------
# 2. GET SPECIFIC RESOURCE
# REST Concept:
# Resource identified by unique ID.
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://jsonplaceholder.typicode.com/users/1"
)

if response and response.ok:
    user = response.json()
    print(f"User Name: {user['name']}")
    print(f"Email: {user['email']}")


# ---------------------------------------------------
# 3. GET WITH QUERY PARAMETERS
# REST Concept:
# Query parameters filter a collection.
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://jsonplaceholder.typicode.com/posts",
    params={"userId": 3}
)

if response and response.ok:
    posts = response.json()
    print(f"User 3 has {len(posts)} posts")
    print("First title:", posts[0]["title"])


# ---------------------------------------------------
# 4. NESTED RESOURCE
# REST Concept:
# Access posts belonging to a specific user.
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://jsonplaceholder.typicode.com/users/1/posts"
)

if response and response.ok:
    posts = response.json()
    print(f"User 1 has {len(posts)} posts")


# ---------------------------------------------------
# 5. POST REQUEST
# REST Concept:
# Status 201 indicates resource creation.
# ---------------------------------------------------
response = safe_request(
    "POST",
    "https://jsonplaceholder.typicode.com/posts",
    json={
        "title": "API Explorer Project",
        "body": "Testing POST requests",
        "userId": 1
    }
)

if response and response.ok:
    created = response.json()
    print(f"Created post ID: {created['id']}")


# ---------------------------------------------------
# 6. POKEAPI SPECIFIC RESOURCE
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://pokeapi.co/api/v2/pokemon/pikachu"
)

if response and response.ok:
    pokemon = response.json()
    print(f"Pokemon: {pokemon['name']}")
    print(f"Height: {pokemon['height']}")
    print(f"Weight: {pokemon['weight']}")


# ---------------------------------------------------
# 7. OPEN-METEO QUERY PARAMETERS
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": 41.82,
        "longitude": -71.41,
        "current_weather": "true"
    }
)

if response and response.ok:
    weather = response.json()
    current = weather.get("current_weather", {})
    print(f"Temperature: {current.get('temperature')}°C")
    print(f"Wind Speed: {current.get('windspeed')} km/h")


# ---------------------------------------------------
# 8. ERROR HANDLING EXAMPLE
# ---------------------------------------------------
response = safe_request(
    "GET",
    "https://jsonplaceholder.typicode.com/users/99999"
)

if response:
    if response.status_code == 404:
        print("Resource not found.")
    elif response.ok:
        print(response.json())