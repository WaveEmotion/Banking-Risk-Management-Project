
from flask import Flask, render_template
app = Flask(__name__)

@app.route('/protocols')
def protocols():
    return render_template('protocols.html')

if __name__ == '__main__':
    app.run(port=5005)
