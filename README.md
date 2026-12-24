# System Monitor

A simple web page that shows the CPU and memory use of your system. It is made with Flask and psutil.

## Screenshot

![Dashboard](screenshot.png)

## What It Does

- Shows CPU and memory use in round meters
- Updates about every 2 seconds on its own
- Shows the average and highest values for about the last 2 minutes
- Draws a graph of recent use
- Tells you if use is **Normal** (below 50%), **Moderate** (50% or more) or **High** (80% or more)
- Shows **Live** when connected and **Disconnected** when not

## Built With

- Python, Flask and psutil
- HTML, CSS and JavaScript

## Files

```
.
├── flask_app.py        # Python code
├── templates/
│   └── index.html      # Web page
├── screenshot.png
└── README.md
```

## How to Run

You need Python 3.9 or newer. These commands are for Linux and WSL.

```bash
git clone https://github.com/sujalkalkhambkar/CPU-Usage-and-Memory-Usage-Monitor.git
cd CPU-Usage-and-Memory-Usage-Monitor
python3 -m venv venv
source venv/bin/activate
pip install flask psutil
python flask_app.py
```

Then open <http://127.0.0.1:5000/system> in your browser.

## How It Works

1. psutil reads the system's CPU and memory use.
2. Flask puts these numbers into the web page.
3. The page asks for new numbers about every 2 seconds and updates the screen.

## Things to Know

- In WSL, the numbers are for the Linux environment, not all of Windows.
- The first CPU value after starting the app is 0.
- Opening many tabs can make the CPU value less accurate.
- Refreshing the page clears the graph.
- The app runs in debug mode. Use it only on your own computer.

## Future Ideas

- Add disk and network use
