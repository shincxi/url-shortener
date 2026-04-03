# URL Shortener — Python Flask REST API

A REST API that converts long URLs into short 6-character codes.
Visiting the short URL redirects to the original page.

## Tech Stack
- Python 3, Flask, SQLite

## How to Run
pip install -r requirements.txt
python app.py

## API Endpoints
POST /shorten        — send a URL, get a short code back
GET  /redirect/code  — redirects to the original URL

## What I Learned
- Building REST APIs with Flask
- SQLite database design
- HTTP status codes and redirects
- SQL injection prevention
- Separation of concerns