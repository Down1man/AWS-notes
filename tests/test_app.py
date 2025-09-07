import json
from src import app

def test_response_format():
    event = {"httpMethod": "GET", "path": "/notes"}
    resp = app.lambda_handler(event, None)
    assert "statusCode" in resp
    assert "body" in resp
