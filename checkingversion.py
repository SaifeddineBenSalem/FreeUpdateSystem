import requests
import webbrowser

url = "https://pastebin.com/raw/ZQJ0TUBp"

try:
    response = requests.get(url, timeout=5)
    response.raise_for_status()

    version = response.text.strip()
    print(f"Version found: {version}")

    if version == "1.0.0":
        print("Welcome")
    else:
        print("Update your software please")
        webbrowser.open("https://newsoftwaretoupdate.com")

except requests.RequestException:
    print("Software Closing. No internet.")
