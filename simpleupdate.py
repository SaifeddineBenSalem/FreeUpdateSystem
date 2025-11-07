import requests

url = "https://pastebin.com/raw/ZQJ0TUBp"
resp = requests.get(url, timeout=10)
resp.raise_for_status()
text = resp.text
print("Raw text:", repr(text))
