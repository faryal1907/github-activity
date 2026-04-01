#!/usr/bin/env python3

import sys
import urllib.request
import json


def fetch_events(username):
    url = f"https://api.github.com/users/{username}/events"

    try:
        response = urllib.request.urlopen(url)
        data = response.read()
        events = json.loads(data)
        return events
    except Exception as e:
        print("Error fetching data:", e)
        sys.exit()


def display_events(events):
    if isinstance(events, dict) and events.get("message"):
        print("Error:", events["message"])
        sys.exit()

    for event in events[:10]:
        event_type = event["type"]
        repo = event["repo"]["name"]

        if event_type == "PushEvent":
            commits = len(event["payload"]["commits"])
            print(f"- Pushed {commits} commits to {repo}")

        elif event_type == "IssuesEvent":
            action = event["payload"]["action"]
            print(f"- {action.capitalize()} an issue in {repo}")

        elif event_type == "WatchEvent":
            print(f"- Starred {repo}")

        elif event_type == "ForkEvent":
            print(f"- Forked {repo}")

        else:
            print(f"- Did {event_type} on {repo}")


def main():
    username = sys.argv[1]
    events = fetch_events(username)

    print("Fetched events type:", type(events))
    print("Number of events fetched:", len(events))

    display_events(events)


if __name__ == "__main__":
    main()