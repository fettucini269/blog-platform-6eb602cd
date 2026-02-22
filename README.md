# Blog Platform

A simple blog platform built with Flask and PostgreSQL.

## Features

- Display blog posts from PostgreSQL database
- Clean, responsive UI
- Health check endpoint
- REST API for posts

## Environment Variables

- `POSTGRES_HOST`: PostgreSQL host
- `POSTGRES_PORT`: PostgreSQL port (default: 5432)
- `POSTGRES_USER`: PostgreSQL user
- `POSTGRES_PASSWORD`: PostgreSQL password
- `POSTGRES_DB`: PostgreSQL database name
- `PORT`: Application port (default: 3000)

## Deployment

This application is designed to be deployed on Indiecloud with a PostgreSQL database.

## Local Development

```bash
pip install -r requirements.txt
python app.py
```

Visit http://localhost:3000
