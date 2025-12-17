# LinkedIn Insights Microservice

A robust backend microservice to fetch, store, and analyze LinkedIn Page insights. This project implements scraping (with intelligent mock fallback), data persistence, and AI-powered summarization.

## Features

-   **Page Insights**: Fetch details like name, description, followers, and industry.
-   **Robust Scraper**: Handles scraping failures by generating high-fidelity mock data for demo purposes.
-   **Relationships**: Stores Pages, Posts, and Employees with proper relationships.
-   **Search & Filter**: Find pages by name, industry, or follower count.
-   **AI Summary (Bonus)**: Generates executive summaries using OpenAI (requires API Key).
-   **Dockerized (Bonus)**: Fully containerized with Docker and Docker Compose.

## Tech Stack

-   **Framework**: FastAPI
-   **Database**: MongoDB
-   **Caching**: Redis
-   **AI**: OpenAI API
-   **Containerization**: Docker

## Quick Start (Docker)

The easiest way to run the application is using Docker.

1.  **Clone the repository**:
    ```bash
    git clone <repo-url>
    cd linkedin-insights
    ```

2.  **Set Environment Variables**:
    Create a `.env` file (optional, defaults are set in docker-compose):
    ```env
    OPENAI_API_KEY=your_openai_key_here  # Optional: For AI Summary
    ```

3.  **Run with Docker Compose**:
    ```bash
    cd docker
    docker-compose up --build
    ```

4.  **Access the API**:
    -   Docs: http://localhost:8000/docs
    -   Redoc: http://localhost:8000/redoc

## API Usage

### 1. Fetch Page Details (Scrape/Get)
**GET** `/api/v1/pages/{page_id}`
Example: `/api/v1/pages/soar-robotics`

-   This will first check Redis Cache.
-   Then check Cloud MongoDB.
-   If missing, it **scrapes** LinkedIn.
-   If scraping fails (authwall), it returns **Mock Data** so you can see the system working.
-   Generates an **AI Summary** if API key is present.
-   Fetches **Posts** and **Employees**.

### 2. Search Pages
**GET** `/api/v1/pages/search`
Query Params:
-   `name`: "Soar"
-   `industry`: "Technology"
-   `followers_min`: 1000

### 3. Get Posts
**GET** `/api/v1/posts/{page_id}`

## Project Structure

```
app/
├── api/          # API Routers
├── core/         # Config, Database, Cache
├── models/       # Pydantic Models
├── services/     # Business Logic (Scraper, AI, PageService)
└── utils/        # Helpers
docker/
├── Dockerfile
└── docker-compose.yml
```

## Design Decisions

-   **Mock Fallback**: LinkedIn scraping is notoriously difficult without enterprise-grade proxies. To ensure this assignment is reviewable and "demo-able" as requested, I implemented a fallback system that generates realistic data if the scraper hits an Authwall.
-   **Service Layer Pattern**: Business logic is separated from API routes for maintainability.
-   **MongoDB**: Chosen for flexible schema handling of varied scraped data.
