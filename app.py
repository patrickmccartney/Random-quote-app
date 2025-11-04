from flask import Flask, jsonify
import random

app = Flask(__name__)

quotes = [
    "For the ones who had that notion / that notion deep inside / that it ain't no sin / to be glad you're alive - Bruce Springsteen",
    "DISCE AUT DISCETE (Learn or leave.)",
    "Code is like humor. When you have to explain it, it’s bad. — Cory House",
    "Make it work, make it right, make it fast. — Kent Beck"
]

@app.route('/')
def home():
    return jsonify({"quote": random.choice(quotes)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080)
    
