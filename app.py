from flask import Flask, request, jsonify
from pdf2image import convert_from_bytes
import requests, base64, io

app = Flask(__name__)

@app.route('/', methods=['GET'])
def health():
    return jsonify({'status': 'ok'})

@app.route('/convert', methods=['POST'])
def convert():
    url = request.json.get('url')
    if not url:
        return jsonify({'error': 'url obrigatória'}), 400

    pdf = requests.get(url).content
    images = convert_from_bytes(pdf, first_page=1, last_page=1, dpi=150)

    buf = io.BytesIO()
    images[0].save(buf, format='PNG')
    encoded = base64.b64encode(buf.getvalue()).decode()

    return jsonify({'image': encoded, 'mimeType': 'image/png'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
