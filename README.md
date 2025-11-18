# Cloud Run Yelp API

A simple Flask API that returns “Hot & New” businesses from the Yelp Fusion API based on a given zipcode.  
The service is containerized with Docker and deployed on Google Cloud Run.

## Endpoints
- `/hot?zipcode=XXXXX&format=json` — returns JSON
- `/hot?zipcode=XXXXX&format=html` — returns a basic HTML page

## Files
- `main.py` — Flask server and Yelp API logic  
- `requirements.txt` — dependencies  
- `Dockerfile` — container configuration  

## What it does
- Calls the Yelp Fusion API using your API key  
- Fetches “Hot & New” businesses  
- Formats the results as JSON or simple HTML  

## Deployment
- Built a Docker image  
- Pushed the image to Google Artifact Registry  
- Deployed to Cloud Run with environment variables for the API key
