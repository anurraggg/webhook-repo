import requests
import json
from datetime import datetime, timezone

BASE_URL = "http://localhost:5000/webhook"

def send_push_event():
    payload = {
        "ref": "refs/heads/staging",
        "pusher": {
            "name": "Travis"
        },
        "head_commit": {
            "id": "commit123",
            "timestamp": "2021-04-01T21:30:00Z"
        }
    }
    headers = {"X-GitHub-Event": "push", "Content-Type": "application/json"}
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers)
        print(f"PUSH Event: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"PUSH Event Failed: {response.status_code} - {response.text}")

def send_pull_request_event():
    payload = {
        "action": "opened",
        "pull_request": {
            "id": 101,
            "user": {
                "login": "Travis"
            },
            "head": {
                "ref": "staging"
            },
            "base": {
                "ref": "master"
            },
            "updated_at": "2021-04-01T09:00:00Z",
            "merged": False
        }
    }
    headers = {"X-GitHub-Event": "pull_request", "Content-Type": "application/json"}
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers)
        print(f"PULL_REQUEST Event: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"PULL_REQUEST Event Failed: {response.status_code} - {response.text}")

def send_merge_event():
    payload = {
        "action": "closed",
        "pull_request": {
            "id": 102,
            "user": {
                "login": "Travis"
            },
            "head": {
                "ref": "dev"
            },
            "base": {
                "ref": "master"
            },
            "updated_at": "2021-04-02T12:00:00Z",
            "merged": True
        }
    }
    headers = {"X-GitHub-Event": "pull_request", "Content-Type": "application/json"}
    try:
        response = requests.post(BASE_URL, json=payload, headers=headers)
        print(f"MERGE Event: {response.status_code} - {response.json()}")
    except Exception as e:
        print(f"MERGE Event Failed: {response.status_code} - {response.text}")

if __name__ == "__main__":
    print("Sending PUSH event...")
    send_push_event()
    
    print("\nSending PULL_REQUEST event...")
    send_pull_request_event()
    
    print("\nSending MERGE event...")
    send_merge_event()
