# Study Tracker API Design

## Application Description

Study Tracker allows students to record study sessions, organize subjects, and set learning goals. Users can monitor progress and view performance statistics over time.

---

# Resources

1. Users
2. Subjects
3. Study Sessions
4. Goals

---

# Relationships

One User → Many Subjects

One Subject → Many Study Sessions

One User → Many Goals

---

# Endpoint List

## Users

| Method | Endpoint    | Description |
| ------ | ----------- | ----------- |
| GET    | /users      | List users  |
| GET    | /users/{id} | Get user    |
| POST   | /users      | Create user |
| PUT    | /users/{id} | Update user |
| DELETE | /users/{id} | Delete user |

## Subjects

| Method | Endpoint       | Description    |
| ------ | -------------- | -------------- |
| GET    | /subjects      | List subjects  |
| GET    | /subjects/{id} | Get subject    |
| POST   | /subjects      | Create subject |
| PUT    | /subjects/{id} | Update subject |
| DELETE | /subjects/{id} | Delete subject |

## Study Sessions

| Method | Endpoint       | Description    |
| ------ | -------------- | -------------- |
| GET    | /sessions      | List sessions  |
| GET    | /sessions/{id} | Get session    |
| POST   | /sessions      | Create session |
| PUT    | /sessions/{id} | Update session |
| DELETE | /sessions/{id} | Delete session |

## Goals

| Method | Endpoint    | Description |
| ------ | ----------- | ----------- |
| GET    | /goals      | List goals  |
| GET    | /goals/{id} | Get goal    |
| POST   | /goals      | Create goal |
| PUT    | /goals/{id} | Update goal |
| DELETE | /goals/{id} | Delete goal |

---

# Request Schemas

## POST /subjects

```json
{
  "name": "Python Programming",
  "description": "Learning REST APIs"
}
```

Field Types:

* name: string
* description: string

---

## POST /sessions

```json
{
  "subject_id": 5,
  "duration_minutes": 90,
  "notes": "Studied API authentication",
  "study_date": "2026-06-07T19:00:00Z"
}
```

Field Types:

* subject_id: integer
* duration_minutes: integer
* notes: string
* study_date: datetime

---

# Response Schemas

## GET /subjects/5

```json
{
  "id": 5,
  "name": "Python Programming",
  "description": "Learning REST APIs"
}
```

---

## GET /sessions/10

```json
{
  "id": 10,
  "subject_id": 5,
  "duration_minutes": 90,
  "notes": "Studied API authentication",
  "study_date": "2026-06-07T19:00:00Z"
}
```

---

# Authentication Plan

Method: JWT Authentication

Public Endpoints:

* POST /users
* GET /subjects

Authenticated Endpoints:

* All session endpoints
* All goal endpoints
* User updates/deletes

Authorization Rules:

* Users may edit only their own subjects.
* Users may edit only their own sessions.
* Users may delete only their own goals.

---

# Error Responses

Endpoint: POST /sessions

| Status Code | Meaning                    |
| ----------- | -------------------------- |
| 201         | Session created            |
| 400         | Invalid request body       |
| 401         | Authentication required    |
| 403         | Permission denied          |
| 404         | Subject not found          |
| 409         | Duplicate session detected |
| 500         | Internal server error      |
