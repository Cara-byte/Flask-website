from flask import Flask, render_template

app = Flask(__name__)

@app . route("/")
def home():
    return render_template("index.html" , contents="true")

@app . route("/admin")
def admin():
    return "<hi>App Settings!</h1>"

@app . route("/u/<name>")
def user(name):
    if name == "sanjida":
        return f"Welcome, president !"
    elif name == "tawfiqur":
        return f"Welcome, vice president !"
    else:
        
        return f"<h1>{name} 's Profile</h1>"


if __name__ == "__main__":
    app . run ()
