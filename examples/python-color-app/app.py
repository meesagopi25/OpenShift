from flask import Flask, render_template_string
import random

app = Flask(__name__)

COLORS = ["red", "green", "blue", "purple", "orange", "pink", "cyan", "yellow"]

@app.route("/")
def index():
    color = random.choice(COLORS)
    html = f"""
    <html>
      <head>
        <title>Random Color Page</title>
      </head>
      <body style="background-color: {color}; text-align: center; padding: 50px;">
        <h1 style="color: white;">Hello from Flask!</h1>
        <h2 style="color: white;">Background color is: {color}</h2>
      </body>
    </html>
    """
    return render_template_string(html)

if __name__ == "__main__":
    # Bind to all interfaces so OpenShift can route traffic
    app.run(host="0.0.0.0", port=5000, debug=True)
