# Task 2: URL Shortener

A simple URL shortener service built using Flask.

## 🚀 Features

- Shorten long URLs to 6-character short codes
- Redirect short codes to original URLs
- Track click count and creation timestamp
- In-memory storage (no DB)
- Basic validation and error handling

## 📦 Setup

```bash
pip install flask pytest
python -m flask --app app.main run
```

## 🧪 Run Tests

```bash
pytest
```