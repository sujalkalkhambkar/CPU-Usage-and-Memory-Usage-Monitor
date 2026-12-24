import flask
import psutil

from flask import Flask, render_template

app = Flask(__name__)
p = psutil.Process()

@app.route("/system")

def system():
    cpu_percent = p.cpu_percent()
    message = f"The CPU Utilization is {cpu_percent}%"
    memory_percent = p.memory_percent()
    message = f"The Memory Utilization is {memory_percent}%"
    return render_template("index.html",cpu_percent=cpu_percent,memory_percent=memory_percent,message=message)

if __name__ == "__main__":
    app.run(debug=True)    