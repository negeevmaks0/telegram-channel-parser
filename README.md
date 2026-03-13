# Telegram Channels Parser

A Python tool for parsing Telegram channels and exporting **links or messages** to Excel.

The script connects to Telegram using a user account and scans messages from specified channels.

---

# Features

- Parse multiple Telegram channels
- Extract:
  - links
  - full messages
- Export results to Excel
- Detects:
  - https links
  - domains (`example.com`)
  - `t.me` links
  - Telegram usernames (`@user`)
- Logging system
- Async Telethon client

---

# Requirements

- Python **3.9+**
- [Telegram API credentials](https://my.telegram.org/auth)
- Telethon

---

# Install

Install dependencies using **requirements.txt**

::: tabs

@tab Windows

```
pip install -r requirements.txt
```

@tab Linux

```
pip3 install -r requirements.txt
```

@tab macOS

```
pip3 install -r requirements.txt
```

:::

---

# Setup

## 1 Create `.env`

Copy `.env.example` and fill your credentials.

```
APP_ID=123456
APP_HASH=your_api_hash
PHONE_NUMBER=+123456789
```

---

## 2 Configure channels

Edit `channels.txt`

```
https://t.me/example_channel
https://t.me/another_channel
```

Each channel must be on a **new line**.

---

# Parser Modes

Inside the script you can choose parsing mode:

```
mode = "links"
```

Available options:

```
links
messages
```

---

# Schedule & Channels Configuration

::: tabs

@tab Schedule

Edit parsing limits or scheduling parameters inside the script:

```python
message_limit = 4000
```

This value controls how many messages will be scanned from each channel.

---

@tab Channels

Channels are defined in `channels.txt`.

Example:

```
https://t.me/channel_one
https://t.me/channel_two
```

You can add unlimited channels.

:::

---

# Run

Start the parser:

::: tabs

@tab Windows

```
python parser.py
```

@tab Linux

```
python3 parser.py
```

@tab macOS

```
python3 parser.py
```

:::

---

# Output

Results will be saved as Excel files:

```
result_0.xlsx
result_1.xlsx
result_2.xlsx
```

Each file corresponds to one channel.

Columns:

```
Link / Message
Sender
Date
```

---

# Example Extracted Links

The parser detects links such as:

```
https://example.com
example.com
www.example.com
t.me/channel
@username
```

---

# Logging

Example log output:

```
2026-03-13 21:40:40 | INFO | Link found in https://t.me/example: https://site.com
2026-03-13 21:40:41 | INFO | Saved → result_0.xlsx
```

---

# License

MIT License