import secrets
import string
from flask import Flask, request, redirect, jsonify
from database import init_db, save_url, get_original_url

app = Flask(__name__)
init_db()

def generate_short_code(length=6):
    characters = string.ascii_letters + string.digits
    return ''.join(secrets.choice(characters) for _ in range(length))

@app.route('/shorten', methods=['POST'])
def shorten_url():
    data = request.get_json(force=True, silent=True)
    if not data or 'url' not in data:
        return jsonify({'error': 'Please provide a URL'}), 400
    original_url = data['url']
    short_code = generate_short_code()
    save_url(original_url, short_code)
    return jsonify({
        'short_code':   short_code,
        'short_url':    f'http://localhost:5000/{short_code}',
        'original_url': original_url
    }), 201

@app.route('/redirect/<short_code>', methods=['GET'])
def redirect_to_original(short_code):
    original_url = get_original_url(short_code)
    if not original_url:
        return jsonify({'error': 'Short URL not found'}), 404
    return redirect(original_url, code=301)

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)