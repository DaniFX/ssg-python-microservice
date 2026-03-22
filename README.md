# Hello World Python Service

A simple Hello World service written in Python/Flask as part of the SSG microservices ecosystem.

## Features

- Service discovery endpoint (`/_discover`)
- Health check endpoint (`/healthz`)
- Hello world endpoint (`/api/hello`)
- Echo endpoint (`/api/echo`) for POST requests

## Running the Service

```bash
pip install -r requirements.txt
python main.py
```

The service will be available at `http://localhost:5000` (or the port specified by the PORT environment variable).

## Dependencies

See `requirements.txt` for dependencies.

## API Endpoints

### GET /_discover
Returns service metadata and available endpoints.

### GET /healthz
Returns health status of the service.

### GET /api/hello
Returns a friendly greeting message.

### POST /api/echo
Echoes back the request body.

## License

MIT
