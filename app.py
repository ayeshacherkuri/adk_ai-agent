from database.db import create_tables
from flask import Flask, request, jsonify
from agents.main_agent import main_agent

app = Flask(__name__)

# ✅ Home route (for browser test)
@app.route("/")
def home():
    return "ADK Gen AI is running 🚀"

# ✅ Chat API route
@app.route("/chat", methods=["POST"])
def chat():
    user_input = request.json.get("message")
    response = main_agent(user_input)
    return jsonify({"response": response})

# ✅ Run server
if __name__ == "__main__":
    print("Server running...")
    create_tables()
    app.run(debug=True)