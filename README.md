# mini. — Make your URLs mini.

A full-stack URL Shortener built with **FastAPI, React, and PostgreSQL**. Mini converts long URLs into short, shareable links and redirects users to their original destinations.

---

## Overview

Mini is a full-stack web application designed to simplify long URLs. Users can submit a URL, generate a unique short link, copy it, and access their original destination through the generated link.

The project demonstrates REST API development, database integration, frontend-backend communication, URL redirection, automated testing, and version control.

## Features

- **URL Shortening:** Convert long URLs into short, unique links.
- **Unique Short Codes:** Generate six-character alphanumeric codes.
- **URL Redirection:** Redirect users to the original URL using HTTP 307.
- **URL Validation:** Accept valid HTTP and HTTPS URLs.
- **Click Tracking:** Track the number of times a shortened URL is accessed.
- **URL Expiration:** Support optional expiration dates for shortened URLs.
- **URL Details:** Retrieve information about a shortened URL.
- **Copy to Clipboard:** Copy generated short links easily.
- **URL History:** Display recently shortened URLs during the current frontend session.
- **Responsive Interface:** Designed for desktop and mobile screens.
- **Automated Testing:** Backend API tests using pytest and HTTPX.
- **Database Migrations:** Manage database schema changes using Alembic.

## Tech Stack

| Category | Technologies |
|---|---|
| Frontend | React, Vite, Tailwind CSS |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Data Validation | Pydantic |
| Database Migrations | Alembic |
| API Testing | Postman |
| Automated Testing | pytest, HTTPX |
| Version Control | Git, GitHub |

## System Architecture Overview

The following illustration provides a high-level view of Mini's architecture and data flow.

![Mini URL Shortener - System Architecture](docs/images/system-architecture.webp)

> Note: The illustration also shows possible future features such as custom aliases, authentication, and analytics. These are not part of the current implementation.

## System Architecture

Mini follows a modular monolithic architecture. The frontend communicates with the FastAPI backend through REST APIs, while the backend handles business logic and database operations.

```mermaid
flowchart TB
    U["User"]
    FE["React Frontend<br/>Vite + Tailwind CSS"]
    API["FastAPI Backend<br/>REST API"]
    S["Service Layer<br/>URL Shortening Logic"]
    ORM["SQLAlchemy ORM"]
    DB[("PostgreSQL Database")]

    U --> FE
    FE -->|"HTTP Requests"| API
    API --> S
    S --> ORM
    ORM --> DB
    DB --> ORM
    ORM --> S
    S --> API
    API -->|"JSON / Redirect Response"| FE
```

### Architecture Components

1. **Frontend:** Provides the user interface for submitting URLs, displaying shortened links, copying links, and viewing URL history.
2. **API Layer:** Handles incoming HTTP requests and routes them to the appropriate operations.
3. **Service Layer:** Contains the URL-shortening business logic.
4. **Database Layer:** Uses SQLAlchemy to interact with PostgreSQL.
5. **Database:** Stores original URLs, short codes, creation timestamps, expiration timestamps, and click counts.

## Database Design

The application uses a PostgreSQL table named `urls`.

### URLs Table

| Column | Data Type | Description |
|---|---|---|
| id | BIGINT | Primary key |
| original_url | TEXT | Original destination URL |
| short_code | VARCHAR(10) | Unique short identifier |
| created_at | TIMESTAMP WITH TIME ZONE | Creation timestamp |
| expires_at | TIMESTAMP WITH TIME ZONE | Optional expiration timestamp |
| click_count | BIGINT | Number of redirects |

### Database Schema Diagram

```mermaid
erDiagram
    URLS {
        BIGINT id PK
        TEXT original_url
        VARCHAR short_code UK
        TIMESTAMPTZ created_at
        TIMESTAMPTZ expires_at
        BIGINT click_count
    }

**Database constraints:**
- `id` is the primary key.
- `short_code` must be unique and cannot be NULL.
- `original_url` cannot be NULL.
- `click_count` cannot be negative.
- `click_count` defaults to zero.
- `expires_at` is optional.

## Application Workflow


For the URL-shortening workflow:

```markdown
### 1. URL Shortening

```mermaid
flowchart TD
    A["User enters a long URL"] --> B["Frontend validates URL"]
    B --> C["POST /api/v1/urls/"]
    C --> D["FastAPI validates request"]
    D --> E["Generate unique short code"]
    E --> F["Store URL in PostgreSQL"]
    F --> G["Return shortened URL"]
    G --> H["Display result in React"]
    H --> I["User copies short URL"]


For URL redirection:

```markdown
### 2. URL Redirection

```mermaid
flowchart TD
    A["User opens short URL"] --> B["GET /{short_code}"]
    B --> C["Find short code in database"]
    C --> D{"URL exists?"}
    D -->|No| E["Return 404 Not Found"]
    D -->|Yes| F{"URL expired?"}
    F -->|Yes| G["Return 410 Gone"]
    F -->|No| H["Increment click count"]
    H --> I["Return HTTP 307 Redirect"]
    I --> J["Open original destination"]
## API Documentation

The backend exposes the following REST API endpoints.

| Method | Endpoint | Description |
|---|---|---|
| POST | `/api/v1/urls/` | Create a shortened URL |
| GET | `/{short_code}` | Redirect to the original URL |
| GET | `/api/v1/urls/{short_code}` | Retrieve URL details |
| GET | `/health` | Check backend and database health |

### API Behaviour

**1. Create Short URL**

`POST /api/v1/urls/`

Accepts an original URL and creates a shortened link.

**2. Redirect to Original URL**

`GET /{short_code}`

Looks up the short code, checks its expiration status, increments the click count, and redirects to the original URL.

**3. Retrieve URL Details**

`GET /api/v1/urls/{short_code}`

Returns the stored details of the requested shortened URL.

**4. Health Check**

`GET /health`

Checks whether the backend can communicate with the PostgreSQL database.

### Important HTTP Status Codes

| Status Code | Meaning |
|---|---|
| 307 | Temporary Redirect |
| 404 | Short URL not found |
| 410 | Short URL has expired |
| 422 | Invalid request data |
| 503 | Service unavailable |

## Project Structure

```text
mini-url-shortener/
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── db/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   └── main.py
│   │
│   ├── tests/
│   ├── alembic/
│   ├── .env.example
│   ├── requirements.txt
│   └── .gitignore
│
├── frontend/
│   ├── src/
│   │   ├── components/
│   │   ├── services/
│   │   ├── App.jsx
│   │   ├── main.jsx
│   │   └── index.css
│   │
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── .gitignore
└── README.md
```

## Getting Started

Follow these instructions to run the project locally.

### Prerequisites

Make sure you have the following installed:

- Python
- Node.js and npm
- PostgreSQL
- Git

### 1. Clone the Repository

```bash
git clone https://github.com/subhilogix/mini-url-shortener.git
cd mini-url-shortener
```

### 2. Backend Setup

Navigate to the backend directory:

```bash
cd backend
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment on Windows:

```bash
venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file inside the backend directory using `.env.example` as a template.

Configure the database URLs:

```env
DATABASE_URL=postgresql://username:password@localhost:5432/url_shortener
TEST_DATABASE_URL=postgresql://username:password@localhost:5432/url_shortener_test
```

Replace the placeholders with your local PostgreSQL credentials and make sure the databases exist.

Run database migrations:

```bash
alembic upgrade head
```

Start the FastAPI development server:

```bash
uvicorn app.main:app --reload
```

Backend will be available at:

`http://127.0.0.1:8000`

FastAPI interactive API documentation:

`http://127.0.0.1:8000/docs`

### 3. Frontend Setup

Open another terminal and navigate to the frontend directory:

```bash
cd frontend
```

Install dependencies:

```bash
npm install
```

Start the Vite development server:

```bash
npm run dev
```

Frontend will be available at:

`http://localhost:5173`

### 4. Run the Application

Make sure both the backend and frontend servers are running.

Open the frontend in your browser, enter a valid URL, and generate your shortened link.

## Testing

The backend includes automated tests using pytest and HTTPX.

Navigate to the backend directory, activate the virtual environment, and run:

```bash
pytest -v
```

The tests cover:

- Successful URL creation
- Invalid URL input
- Retrieving URL details
- Handling unknown short codes
- URL redirection
- Click count updates
- Expired URL handling
- Backend and database health checks

The test suite uses a separate PostgreSQL test database to avoid interfering with the development database.

## Error Handling and Reliability

- Validates incoming URL data.
- Handles missing and expired shortened URLs.
- Handles potential short-code collisions with retry logic.
- Uses database transactions for click-count updates.
- Returns appropriate HTTP status codes.
- Provides a health-check endpoint to monitor database connectivity.

## Future Improvements

Potential enhancements for future versions include:

- Persistent URL history.
- User authentication and personalized dashboards.
- Custom short URL aliases.
- QR code generation.
- URL analytics and statistics.
- Rate limiting and abuse prevention.
- URL deletion and management.
- Production deployment and monitoring.

## Learning Outcomes

Through this project, the following concepts were implemented and practised:

- Designing and building RESTful APIs.
- Developing a full-stack application.
- Integrating React with FastAPI.
- Working with relational databases and SQLAlchemy.
- Managing database schema changes with Alembic.
- Implementing URL redirection and click tracking.
- Handling API errors and database transactions.
- Writing automated backend tests.
- Managing source code with Git and GitHub.

---

## Author

**Subhiksha**

GitHub: [@subhilogix](https://github.com/subhilogix)

---

*Mini — Make your URLs mini.*