from flask import Flask, request, jsonify, render_template_string
import os
from scraper import WebScraper

app = Flask(__name__)

@app.route('/')
def index():
    with open('../frontend/index.html', 'r') as f:
        return f.read()

@app.route('/style.css')
def style():
    with open('../frontend/style.css', 'r') as f:
        return f.read(), 200, {'Content-Type': 'text/css'}

@app.route('/script.js')
def script():
    with open('../frontend/script.js', 'r') as f:
        return f.read(), 200, {'Content-Type': 'application/javascript'}

@app.route('/scrape', methods=['POST'])
def scrape():
    try:
        data = request.json
        website_url = data['website_url']
        sheet_url = data['sheet_url']
        options = data['options']

        scraper = WebScraper()
        result = scraper.scrape_and_save(website_url, sheet_url, options)

        return jsonify({'success': True, 'message': 'Data scraped successfully'})
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
