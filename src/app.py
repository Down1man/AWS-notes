import json
import boto3
import uuid
import os

dynamodb = boto3.resource("dynamodb")
table = dynamodb.Table(os.environ.get("NOTES_TABLE", "Notes"))

def lambda_handler(event, context):
    http_method = event.get("httpMethod")
    path = event.get("path")
    body = json.loads(event.get("body") or "{}")
    note_id = event.get("pathParameters", {}).get("id") if event.get("pathParameters") else None

    if http_method == "POST" and path == "/notes":
        return create_note(body)
    elif http_method == "GET" and path == "/notes":
        return list_notes()
    elif http_method == "GET" and note_id:
        return get_note(note_id)
    elif http_method == "DELETE" and note_id:
        return delete_note(note_id)
    else:
        return response({"message": "Not found"}, 404)

def create_note(data):
    item = {
        "id": str(uuid.uuid4()),
        "title": data.get("title", ""),
        "content": data.get("content", ""),
    }
    table.put_item(Item=item)
    return response(item, 201)

def list_notes():
    result = table.scan()
    return response(result.get("Items", []))

def get_note(note_id):
    result = table.get_item(Key={"id": note_id})
    if "Item" in result:
        return response(result["Item"])
    return response({"message": "Note not found"}, 404)

def delete_note(note_id):
    table.delete_item(Key={"id": note_id})
    return response({"message": f"Note {note_id} deleted"})

def response(body, status=200):
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(body),
    }
