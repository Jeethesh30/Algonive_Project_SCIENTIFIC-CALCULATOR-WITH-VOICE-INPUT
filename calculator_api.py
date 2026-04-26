
from flask import Flask, request, jsonify, send_from_directory
from flask_cors import CORS
from text_calculator import calculate
import os

app = Flask(__name__)
CORS(app)

@app.route('/calculate', methods=['POST'])
def handle_calculate():
    data = request.json
    expression = data.get('expression', '')
    if not expression:
        return jsonify({'error': 'No expression provided'}), 400
    
    result = calculate(expression)
    return jsonify({'result': result})


# Serve the frontend HTML as the homepage
@app.route('/')
def serve_frontend():
    return send_from_directory(os.path.dirname(os.path.abspath(__file__)), 'calculator_frontend.html')

if __name__ == '__main__':
    app.run(port=5000)
