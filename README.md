# Webhook Repo

This repository contains the Flask application that receives GitHub webhooks and displays them in a UI.

## Setup

1.  **Install Dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

2.  **Start MongoDB**:
    Ensure MongoDB is running locally on port 27017.

3.  **Run Application**:
    ```bash
    python app.py
    ```

4.  **View Dashboard**:
    Open [http://localhost:5000](http://localhost:5000).

## Endpoints
- `POST /webhook`: Receives GitHub events.
- `GET /`: Displays the dashboard.
- `GET /api/events`: JSON API for event data.
