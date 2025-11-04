from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    "The best way to predict the future is to invent it. — Alan Kay",
    "Simplicity is the soul of efficiency. — Austin Freeman",
    "Code is like humor. When you have to explain it, it’s bad. — Cory House",
    "Make it work, make it right, make it fast. — Kent Beck"
]

@app.route('/')
def home():
    return jsonify({"quote": random.choice(quotes)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
    
