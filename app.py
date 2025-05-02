"""
This is an app that checks the status of a website
"""

from flask import Flask, request, jsonify, render_template
import requests

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check_status', methods=['POST'])
def check_status():
    data = request.json
    url = data.get('url')
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36",
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/webp,image/apng,*/*;q=0.8",
        "Accept-Language": "en-US,en;q=0.9",
        "Connection": "keep-alive",
        "Referer": url,  # optional, some sites expect a referrer
        "DNT": "1",  # Do Not Track
        "Upgrade-Insecure-Requests": "1"
    }

    if not url:
        return jsonify({'error': 'URL is required'}), 400

    try:
        response = requests.get(url, headers=headers, timeout=5)
        return jsonify({'url': url, 'status_code': response.status_code, 'status': 'Up' if response.ok else 'Down'})
    except requests.exceptions.RequestException:
        return jsonify({'url': url, 'status': 'Down'}), 500

if __name__ == '__main__':
    app.run(debug=True)
