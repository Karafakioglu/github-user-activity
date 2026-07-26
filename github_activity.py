import sys
import urllib.request
import json
from urllib.error import URLError, HTTPError


if len(sys.argv) < 2:
    sys.exit("Enter a value to make a request")

USERNAME = sys.argv[1]
response_json = []

deleteEvents = {}
pushEvents = {}
watchEvents = {}
createEvents = []

try:

    url = f"https://api.github.com/users/{USERNAME}/events"
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0", "accept": "application/vnd.github+json"})
    response = urllib.request.urlopen(req)
    data = response.read()
    response_json = json.loads(data)


except HTTPError as e:
    print(f'HTTP error: {e.code} {e.reason}')
    sys.exit(f"It failed due to {e.reason}")
except URLError as e:
    print(f"URL error: {e.reason}")
    sys.exit(f"It failed due to {e.reason}")


for response in response_json:
    if response["type"] == "DeleteEvent":
        if response["repo"]["name"] not in deleteEvents:
            deleteEvents[response["repo"]["name"]] = 1
        else:
            deleteEvents[response["repo"]["name"]] += 1
    elif response["type"] == "PushEvent":
        if response["repo"]["name"] not in pushEvents:
            pushEvents[response["repo"]["name"]] = 1
        else:
            pushEvents[response["repo"]["name"]] += 1
    elif response["type"] == "WatchEvent":
        if response["repo"]["name"] not in watchEvents:
            watchEvents[response["repo"]["name"]] = 1
        else:
            watchEvents[response["repo"]["name"]] += 1
    elif response["type"] == "CreateEvent":
        placeholder = {"repo": response["repo"]["name"], "ref_type": response["payload"]["ref_type"], "ref": response["payload"]["ref"]}
        createEvents.append(placeholder)
    else:
        print(f"{USERNAME} made {response["type"]} in {response["repo"]["name"]}")



for key , value in deleteEvents.items():
    print(f"User {USERNAME} deleted {key}")

for key , value in pushEvents.items():
    print(f"User {USERNAME} pushed {value} commit/s to {key}")

for key , value in watchEvents.items():
    print(f"User {USERNAME} started watching {key}")

for event in createEvents:
    if event["ref_type"] == "repository":
        print(f"user {USERNAME} created {event["ref_type"]} in {event["repo"]}")
    else:
        print(f"user {USERNAME} created {event["ref_type"]} {event["ref"]} in {event["repo"]}")
