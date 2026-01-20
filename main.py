from flask import Flask, request, jsonify

app = Flask(__name__)

@app.get("/")
def home():
    return jsonify({"status": "Online", "port": 8080})

# 1. GET Method
# Test in browser: http://127.0.0.1
@app.get("/hello")
def hello_get():
    name = request.args.get("name", "Guest")
    return jsonify({"message": f"Hello {name}, this is a GET request"})

# 2. POST Method
# Test in Postman/Curl: http://127.0.0.1
@app.post("/hi")
def hello_post():
    data = request.get_json(force=True)
    name = data.get("name", "Guest")
    return jsonify({"message": f"Hello {name}, this is a POST request"})

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000, debug=True)
