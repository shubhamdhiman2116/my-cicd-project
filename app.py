from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello Vaishali Moti Hatthi, I Love you moti, kamm khaya kar itna kon khata hai 5 roti thanks your shubham pyarra sa"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)