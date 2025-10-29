
from flask import Flask, request, jsonify
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'fix_messages'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload/fix', methods=['POST'])
def upload_fix():
    file = request.files['file']
    if file:
        filepath = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(filepath)
        with open(filepath, 'r') as f:
            content = f.read()
        parsed = parse_fix_message(content)
        return jsonify(parsed)
    return jsonify({"error": "No file uploaded"}), 400

def parse_fix_message(text):
    tags = text.replace('\n', '').split('|')
    parsed = {}
    for tag in tags:
        if '=' in tag:
            key, value = tag.split('=')
            parsed[key] = value
    return parsed

if __name__ == '__main__':
    app.run(port=5004)
