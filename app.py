from flask import Flask, request, jsonify, redirect, render_template
import sqlite3
import hashlib
import time
import os
from urllib.parse import urlparse

app = Flask(__name__)

# Database initialization
def init_db():
    conn = sqlite3.connect('urls.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS urls (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            short_code TEXT UNIQUE NOT NULL,
            original_url TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            access_count INTEGER DEFAULT 0
        )
    ''')
    conn.commit()
    conn.close()

# Generate short code from URL
def generate_short_code(url):
    # Combine URL with timestamp for uniqueness
    unique_string = f"{url}{time.time()}"
    # Generate hash and take first 8 characters
    hash_object = hashlib.md5(unique_string.encode())
    return hash_object.hexdigest()[:8]

# Validate URL format
def is_valid_url(url):
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except:
        return False

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/shorten', methods=['POST'])
def shorten_url():
    try:
        data = request.get_json()
        
        if not data or 'url' not in data:
            return jsonify({'error': 'URL is required'}), 400
        
        original_url = data['url'].strip()
        
        if not is_valid_url(original_url):
            return jsonify({'error': 'Invalid URL format'}), 400
        
        # Generate short code
        short_code = generate_short_code(original_url)
        
        # Store in database
        conn = sqlite3.connect('urls.db')
        cursor = conn.cursor()
        
        # Check if URL already exists
        cursor.execute('SELECT short_code FROM urls WHERE original_url = ?', (original_url,))
        existing = cursor.fetchone()
        
        if existing:
            short_code = existing[0]
        else:
            # Insert new URL
            cursor.execute('INSERT INTO urls (short_code, original_url) VALUES (?, ?)', 
                         (short_code, original_url))
            conn.commit()
        
        conn.close()
        
        short_url = request.host_url + short_code
        
        return jsonify({
            'original_url': original_url,
            'short_url': short_url,
            'short_code': short_code
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/<short_code>')
def redirect_to_original(short_code):
    try:
        conn = sqlite3.connect('urls.db')
        cursor = conn.cursor()
        
        # Get original URL and update access count
        cursor.execute('SELECT original_url FROM urls WHERE short_code = ?', (short_code,))
        result = cursor.fetchone()
        
        if result:
            original_url = result[0]
            # Update access count
            cursor.execute('UPDATE urls SET access_count = access_count + 1 WHERE short_code = ?', 
                         (short_code,))
            conn.commit()
            conn.close()
            return redirect(original_url)
        else:
            conn.close()
            return jsonify({'error': 'Short URL not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/stats/<short_code>')
def get_stats(short_code):
    try:
        conn = sqlite3.connect('urls.db')
        cursor = conn.cursor()
        
        cursor.execute('SELECT short_code, original_url, created_at, access_count FROM urls WHERE short_code = ?', 
                      (short_code,))
        result = cursor.fetchone()
        
        conn.close()
        
        if result:
            return jsonify({
                'short_code': result[0],
                'original_url': result[1],
                'created_at': result[2],
                'access_count': result[3]
            })
        else:
            return jsonify({'error': 'Short URL not found'}), 404
            
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    init_db()
    app.run(debug=True, host='0.0.0.0', port=5000)
