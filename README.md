## Update Checker — Pastebin Powered

Make lightweight update checks for your app using a Pastebin-hosted version string. This repository includes two simple Python scripts that fetch a version from a Pastebin raw URL and react accordingly.

---

### What’s inside

- **`checkingversion.py`**: Fetches a version string from Pastebin and compares it against the expected version (`1.0.0`).
  - On match: prints “Welcome”.
  - On mismatch: asks the user to update and opens an update URL in the default browser.
  - On network error: prints an offline message and exits gracefully.

- **`simpleupdate.py`**: Minimal variant that only fetches and prints the raw text so you can verify your Pastebin content and connectivity.

---

### How it works (high level)

1. Both scripts `GET` a raw text from a Pastebin raw link (e.g., `https://pastebin.com/raw/ZQJ0TUBp`).
2. `checkingversion.py` trims the response and compares it to the expected version string (`1.0.0`).
3. If versions differ, it opens a browser pointing to your update page.

---

### Prerequisites

- Python 3.8+
- `pip` to install dependencies

Install dependencies:

```bash
pip install requests
```

---

### Quick start

1. Replace the Pastebin raw URL in both files with your own (see the Pastebin guide below).
2. Optionally change the expected version in `checkingversion.py` (currently `1.0.0`).
3. Run:

```bash
python checkingversion.py
```

For debugging your Pastebin content, run the simpler script:

```bash
python simpleupdate.py
```

---

### File-by-file overview

```12:21:checkingversion.py
    if version == "1.0.0":
        print("Welcome")
    else:
        print("Update your software please")
        webbrowser.open("https://newsoftwaretoupdate.com")
```

- Fetches from `https://pastebin.com/raw/ZQJ0TUBp`
- Compares to `1.0.0`
- Opens update URL on mismatch
- Handles network exceptions with a friendly message

```3:8:simpleupdate.py
url = "https://pastebin.com/raw/ZQJ0TUBp"
resp = requests.get(url, timeout=10)
resp.raise_for_status()
text = resp.text
print("Raw text:", repr(text))
```

- Fetches and prints the raw text for quick verification

---

### Configure your version source on Pastebin

Follow these steps to host a simple version string (e.g., `1.0.0`) on Pastebin and get a stable raw URL your scripts can read.

1. Create an account
   - Go to `https://pastebin.com`
   - Click Sign Up and create a free account (or log in if you already have one)

2. Create a new paste
   - Click “Create New Paste”
   - Paste your version text (for example: `1.0.0`)
   - Set “Syntax Highlighting” to “None”
   - Set “Paste Expiration” to “Never” (or your preferred duration)
   - Set “Paste Exposure” to “Unlisted” (recommended) or “Private” if using Pastebin Pro
   - Give it an optional title (e.g., “App Version”)
   - Click “Create New Paste”

3. Get the raw URL
   - After creation, open your paste
   - Click the “Raw” button — this opens the plain-text view
   - Copy the URL from the address bar; it will look like: `https://pastebin.com/raw/<ID>`

4. Update the scripts
   - In `checkingversion.py` and `simpleupdate.py`, replace the existing `url` value with your raw URL
   - If you change the version to something else (e.g., `1.2.3`), update the comparison in `checkingversion.py`

5. Test
   - Run `python simpleupdate.py` to ensure you see the expected raw text
   - Run `python checkingversion.py` to confirm the logic behaves as intended

---

### Customization tips

- Expected version: edit the string in `checkingversion.py` to match your release (e.g., `"2.0.0"`).
- Update landing page: replace `https://newsoftwaretoupdate.com` with your official download or release notes URL.
- Timeouts: adjust `timeout` in the `requests.get` calls to match your network tolerance.

---

### Troubleshooting

- Network errors: You’ll see an offline message; verify your connection and the raw URL.
- Extra whitespace or newlines in Pastebin: `checkingversion.py` calls `.strip()`, but ensure the paste contains only the version string.
- Wrong URL type: Always use the `raw` link from Pastebin, not the normal paste page.

---

### Important note on data safety

Do not publish sensitive, private, or production credentials on Pastebin. Keep your pastes **Unlisted** (or **Private** with Pro) and never post public data that could expose users, systems, or intellectual property.

---

### License

This project is provided as-is, without warranty. Use responsibly.


