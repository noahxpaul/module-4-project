# API Documentation

## 1. JSONPlaceholder

### Base URL

https://jsonplaceholder.typicode.com

### Authentication

None

### Endpoints Tested

#### GET /users

Returns all users.

Example Response:

```json
[
  {
    "id": 1,
    "name": "Leanne Graham",
    "email": "leanne@example.com"
  }
]
```

#### GET /users/1

Returns a single user.

#### GET /posts?userId=3

Returns posts created by user 3.

#### GET /users/1/posts

Returns all posts belonging to user 1.

#### POST /posts

Creates a new post.

Example Request:

```json
{
  "title": "API Explorer Project",
  "body": "Testing POST requests",
  "userId": 1
}
```

### Rate Limits

No noticeable rate limits during testing.

### Observation

POST requests return a created resource even though data is not permanently stored.

---

## 2. PokeAPI

### Base URL

https://pokeapi.co/api/v2

### Authentication

None

### Endpoints Tested

#### GET /pokemon/pikachu

Returns details about Pikachu.

Example Response:

```json
{
  "name": "pikachu",
  "height": 4,
  "weight": 60
}
```

### Rate Limits

No limits encountered.

### Observation

The API returns a large amount of related data and URLs for additional resources.

---

## 3. Open-Meteo

### Base URL

https://api.open-meteo.com/v1

### Authentication

None

### Endpoints Tested

#### GET /forecast

Returns weather forecast data.

Parameters:

* latitude
* longitude
* current_weather

Example Response:

```json
{
  "current_weather": {
    "temperature": 22.4,
    "windspeed": 8.2
  }
}
```

### Rate Limits

No limits encountered during testing.

### Observation

The API uses query parameters extensively instead of deeply nested endpoints.
