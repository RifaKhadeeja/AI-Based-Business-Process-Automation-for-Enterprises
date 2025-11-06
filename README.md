# AI-Based Business Process Automation (Minimal Working Project)

This is a minimal, working example of an **AI-Based Business Process Automation** project suitable for enterprises to prototype document classification + automated workflow triggers.

## Features
- Simple Flask backend with an AI document classifier (TF-IDF + LogisticRegression).
- Endpoint to upload text, classify, and trigger simulated automation actions.
- Lightweight frontend (single-page) to test uploads and view actions.
- Dockerfile + docker-compose for easy local deployment.
- Training script to reproduce and extend the classifier using `sklearn`.

## Quick start (local)
1. Build and run with Docker Compose:
   ```bash
   docker-compose up --build
   ```
   Backend will be available at `http://localhost:5000`.

2. Open `frontend/index.html` in your browser (or use `curl`).

## Quick start (without Docker)
1. Create a virtualenv and install the requirements in `backend/requirements.txt`.
2. Run `python backend/train_and_create_model.py` to train a sample model file `backend/model/model.pkl`.
3. Run `python backend/app.py` to start the Flask server.
4. Open `frontend/index.html`.

## API
- `POST /classify` - JSON `{"text": "<document text>"}` -> returns `{"label": "...", "confidence": float, "actions": [...]}`

## Notes & Next steps
- Replace synthetic training data with real enterprise documents.
- Replace the simulated automation actions with integrations (Jira, ServiceNow, email, RPA bots).
- Add authentication, observability, error handling for production use.

