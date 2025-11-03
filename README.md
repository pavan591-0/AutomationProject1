# 🤖 Robot Driver — Playwright Browser Automation

## 📍 Project Overview

This project demonstrates Python automation skills using **Playwright** to control a web browser and perform a fixed task with reliability and clear output.
It includes:

1. **Core Required Task:** A Python script that opens a browser, logs into a demo site, searches for a product, and prints its price.
2. **Optional Challenge:** A FastAPI-based web service that allows remote execution of the automation.

---

## ✅ 1. Required Core: The Robot Driver (Foundational Skills)

### 🎯 Goal

Automate a browser using Playwright to log into a website, search for a product, and output its price with reliability.

### 🧠 What the Script Does

The `robot_driver.py` script performs the following steps:

| Step | Action                                                           |
| ---- | ---------------------------------------------------------------- |
| 1    | Launches a Chromium browser (headless)                           |
| 2    | Opens **[https://www.saucedemo.com](https://www.saucedemo.com)** |
| 3    | Logs in using test credentials                                   |
| 4    | Waits for inventory page to load                                 |
| 5    | Searches for a specific product                                  |
| 6    | Extracts its price and prints the result                         |
| 7    | Handles errors and retry logic to avoid crashes                  |

**Default product searched:**
`Sauce Labs Backpack`

### 🔒 Reliability Features

The script includes:

- **Retries**: Up to 3 attempts on failures
- **Timeout handling** for slow pages
- **Safe text extraction**
- **Graceful error messaging**
- **Clear success, fail, or error console output**

### 📦 Requirements

- Python **3.8+**
- Install dependencies from `requirements.txt`

```bash
pip install -r requirements.txt
```

Install Playwright browsers (required once):

```bash
playwright install
```

---

### ▶️ Run the Script (Core Task)

Run:

```bash
python robot_driver.py
```

Expected console output examples:

✅ **Success Case:**

```
[Attempt 1] Navigating to https://www.saucedemo.com ...
Success! Product 'Sauce Labs Backpack' found — Price: $29.99
```

❌ **Fail Case:**

```
Fail: Product 'Sauce Labs Backpack' not found on the page.
```

⚠️ **Error Example:**

```
[Attempt 1] Warning: Login form did not appear within timeout.
Retrying in 2 seconds...
```

---

## 🌐 2. Optional Challenge: Making It Shareable (Deployment Skills)

> This section showcases the bonus requirement by exposing the automation as an **API service** using FastAPI.

### 🚀 Goal

Turn the core script into a **network-accessible automation service**.

### 🔧 How It Works

A separate FastAPI application (`fastapi_stub.py`) provides a web endpoint to **trigger the robot automation remotely**.

#### API Features

| Endpoint  | Method | Description                               |
| --------- | ------ | ----------------------------------------- |
| `/`       | GET    | Health check & instructions               |
| `/launch` | POST   | Runs `robot_driver.py` and returns result |

The `/launch` endpoint runs the Playwright script and returns:

- Execution status
- Console output
- Runtime duration
- Return code

### 📁 Optional Challenge Folder Structure

```
optional/
└── fastapi_stub.py       # FastAPI service to trigger robot_driver.py
```

### ⚙️ Run the FastAPI Web Service

1. Ensure requirements are installed (same as above)

2. Start the server:

```bash
uvicorn optional.fastapi_stub:app --reload --port 8000
```

3. Test the API:

Open docs in browser:
👉 [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs)

or send a POST request:

#### Windows CMD:

```bash
curl -X POST http://127.0.0.1:8000/launch -H "Content-Type: application/json" -d "{\"message\": \"start robot\"}"
```

#### MacOS/Linux(Terminal):

```bash
curl -X POST http://127.0.0.1:8000/launch \
     -H "Content-Type: application/json" \
     -d '{"message": "start robot"}'
```

#### Expected JSON Response:

```json
{
  "message": "Task executed: start robot",
  "status": "success",
  "return_code": 0,
  "duration_seconds": 9.43,
  "stdout": "Success! Product 'Sauce Labs Backpack' found — Price: $29.99",
  "stderr": ""
}
```

---

## 📁 Project File Summary

| File                       | Purpose                                         |
| -------------------------- | ----------------------------------------------- |
| `robot_driver.py`          | Core Playwright browser automation script       |
| `requirements.txt`         | Library dependencies                            |
| `optional/fastapi_stub.py` | (Optional) Web API wrapper for remote execution |
| `README.md`                | Documentation & setup instructions (this file)  |

---

## 🏁 Final Notes

- The **core task fully meets all required criteria**: automation, reliability, clear result output.
- The **optional FastAPI challenge** shows deployment readiness and system packaging skills.
- Both components are intentionally separated to maintain clean architecture.
