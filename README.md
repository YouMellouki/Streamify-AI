# Streamify AI PRO

## Setup

1. python -m venv venv
2. venv\Scripts\activate
3. pip install -r requirements.txt

## ENV VARIABLES

set OPENAI_API_KEY=your_key
set SPOTIFY_CLIENT_ID=your_id
set SPOTIFY_CLIENT_SECRET=your_secret

## Run

docker run -p 6379:6379 redis
uvicorn app:app --reload

## Test

POST /ask
{
 "text":"chill music"
}
