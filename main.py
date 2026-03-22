#!/usr/bin/env python3
"""
Hello World Service in Python
"""

import json
import logging
import os
from datetime import datetime, timezone
from typing import Dict, List, Any

from flask import Flask, jsonify, request

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

app = Flask(__name__)

# Configuration
PORT = int(os.getenv("PORT", 8080))
SERVICE_NAME = "hello-world-python"
SERVICE_VERSION = "1.0.0"


@app.route('/_discover', methods=['GET'])
def discover():
    """Service discovery endpoint"""
    response = {
        "serviceName": SERVICE_NAME,
        "description": "A simple Hello World service written in Python",
        "version": SERVICE_VERSION,
        "metadata": {
            "language": "python",
            "runtime": f"Python {os.getenv('PYTHON_VERSION', '3.x')}"
        },
        "endpoints": [
            {
                "path": "/api/hello",
                "method": "GET",
                "summary": "Returns a friendly greeting",
                "inputSchema": {},  # No input required
                "outputSchema": {
                    "type": "object",
                    "properties": {
                        "message": {"type": "string"},
                        "time": {"type": "string", "format": "date-time"}
                    },
                    "required": ["message", "time"]
                },
                "authRequired": False,
                "rateLimit": {
                    "requestsPerMinute": 60,
                    "burst": 10
                }
            },
            {
                "path": "/api/echo",
                "method": "POST",
                "summary": "Echoes back the request body",
                "inputSchema": {
                    "type": "object",
                    "properties": {
                        "message": {"type": "string"}
                    },
                    "required": ["message"]
                },
                "outputSchema": {
                    "type": "object",
                    "properties": {
                        "echo": {"type": "string"}
                    },
                    "required": ["echo"]
                },
                "authRequired": False,
                "rateLimit": {
                    "requestsPerMinute": 30,
                    "burst": 5
                }
            }
        ]
    }
    
    logger.info("Discovery endpoint called")
    return jsonify(response)


@app.route('/healthz', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({
        "status": "healthy",
        "time": datetime.now(timezone.utc).isoformat()
    })


@app.route('/api/hello', methods=['GET'])
def hello():
    """Hello world endpoint"""
    response = {
        "message": "Hello, World! This service is written in Python.",
        "time": datetime.now(timezone.utc).isoformat()
    }
    
    logger.info("Hello endpoint called")
    return jsonify(response)


@app.route('/api/echo', methods=['POST'])
def echo():
    """Echo endpoint for testing POST"""
    data = request.get_json()
    if not data or 'message' not in data:
        return jsonify({"error": "Missing 'message' in request body"}), 400
    
    response = {
        "echo": data['message']
    }
    
    logger.info("Echo endpoint called")
    return jsonify(response)


if __name__ == '__main__':
    logger.info(f"Starting Hello World service on port {PORT}")
    app.run(host='0.0.0.0', port=PORT, debug=False)