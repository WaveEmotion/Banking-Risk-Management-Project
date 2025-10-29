from flask import Flask, request, jsonify
import os

app = Flask(__name__)
UPLOAD_FOLDER = 'swift_messages'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/upload/swift', methods=['POST'])
def upload_swift():
    file = request.files['file']
    if file:
        try:
            filepath = os.path.join(UPLOAD_FOLDER, file.filename)
            file.save(filepath)
            with open(filepath, 'r', encoding='utf-8', errors='replace') as f:
                content = f.read()
            parsed = parse_swift_mt103(content)
            return jsonify(parsed)
        except Exception as e:
            return jsonify({"error": str(e)}), 500
    return jsonify({"error": "No file uploaded"}), 400

def parse_swift_mt103(text):
    lines = text.splitlines()
    parsed = {}
    for line in lines:
        if line.startswith(":20:"):
            parsed['TransactionReference'] = line[4:]
        elif line.startswith(":32A:"):
            parsed['ValueDate'] = line[5:11]
            parsed['Currency'] = line[11:14]
            parsed['Amount'] = line[14:].strip(',')
        elif line.startswith(":50K:"):
            parsed['Sender'] = line[5:]
        elif line.startswith(":59:"):
            parsed['Receiver'] = line[5:]
    return parsed

if __name__ == '__main__':
    app.run(port=5003)

const formData = new FormData();
formData.append('file', fileInput.files[0]);

fetch('http://localhost:5003/upload/swift', {
  method: 'POST',
  body: formData
})
.then(res => res.json())
.then(data => console.log(data));
