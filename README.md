# System Monitor

A simple web page that shows how much CPU and memory this Python app is using. It is made with Flask and psutil.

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
├── app.py              # Python code
├── templates/
│   └── index.html      # Web page
└── README.md
```

## How to Run

You need Python 3.9 or newer.

1. Download the project:

```bash
git clone https://github.com/<your-username>/<your-repo>.git
cd <your-repo>
```

2. Install the packages:

```bash
pip install flask psutil
```

3. Start the app:

```bash
python app.py
```

4. Open this link in your browser: <http://127.0.0.1:5000/system>

## How It Works

1. Python reads the CPU and memory use of the app.
2. Flask puts these numbers into the web page.
3. The page asks for new numbers about every 2 seconds and updates the screen.

## Things to Know

- It shows use by this app only, not by your whole computer.
- The first CPU value after starting the app is 0.
- Opening many tabs can make the CPU value less accurate.
- Refreshing the page clears the graph.
- The app runs in debug mode. Use it only on your own computer.

## Future Ideas

- Add disk and network use
