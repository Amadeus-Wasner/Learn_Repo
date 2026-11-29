import os
import requests

BASE_URL = "https://http.cat"
FOLDER = "cat_images"
os.makedirs(FOLDER, exist_ok=True)

while True:
    status = input("Enter status code (or 'exit' to quit): ").strip()

    if status.lower() == "exit":
        print("Program exited!")
        break

    if not status.isdigit():
        print(f"'{status}' is not a valid number!")
        continue

    try:
        rep = requests.get(f"{BASE_URL}/{status}", timeout=5)
        rep.raise_for_status()

        path = os.path.join(FOLDER, f"cat_{status}.jpg")
        with open(path, "wb") as f:
            f.write(rep.content)
        print(f"Picture was saved under '{path}'")

    except requests.exceptions.HTTPError as e:
        print(f"Error for status {status}: {e}")
    except requests.exceptions.RequestException as e:
        print(f"Connection error: {e}")
