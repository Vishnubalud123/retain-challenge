from flask import Flask, request, jsonify, redirect
from datetime import datetime
import string, random

app = Flask(__name__)
url_map = {}  # In-memory mapping of short_code -> data

def generate_code(length=6):
    return ''.join(random.choices(string.ascii_letters + string.digits, k=length))

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json()
    long_url = data.get("url")

    if not long_url or not long_url.startswith(("http://", "https://")):
        return jsonify({"error": "Invalid URL"}), 400

    short_code = generate_code()
    while short_code in url_map:
        short_code = generate_code()

    url_map[short_code] = {
        "url": long_url,
        "clicks": 0,
        "created_at": datetime.now().isoformat()
    }

    return jsonify({
        "short_code": short_code,
        "short_url": f"http://localhost:5000/{short_code}"
    }), 201

@app.route('/<short_code>', methods=['GET'])
def redirect_short_url(short_code):
    if short_code not in url_map:
        return jsonify({"error": "Short code not found"}), 404

    url_map[short_code]["clicks"] += 1
    return redirect(url_map[short_code]["url"])

@app.route('/api/stats/<short_code>', methods=['GET'])
def get_stats(short_code):
    if short_code not in url_map:
        return jsonify({"error": "Short code not found"}), 404

    data = url_map[short_code]
    return jsonify({
        "url": data["url"],
        "clicks": data["clicks"],
        "created_at": data["created_at"]
    })