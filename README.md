# CLI Weather
---
A lightweight Linux CLI utility for checking the weather forecast directly in your terminal or status bars (e.g., Waybar). Powered by the `wttr.in` API.

## Table of Contents

* [Requirements](https://www.google.com/search?q=%23requirements)
* [Installation](https://www.google.com/search?q=%23installation)
* [Usage](https://www.google.com/search?q=%23usage)

## Requirements
---
* Python 3.14.5
* `requests` library

## Installation
---
Clone the repository and navigate into the project directory:

```bash
git clone https://github.com/INEPAKALE/CLI-weather.git
cd CLI-weather

```

*(Optional) Install dependencies globally or in your virtual environment:*

```bash
pip install requests

```

## Usage
---
Run the script using Python 3:

```bash
python3 main.py [flags]

```

### Available Flags:
---
| Short Flag | Long Flag | Description |
| --- | --- | --- |
| `-q` | `--quiet` | Default mode. Suppress full table output, showing only a concise one-line weather string (`☀️ +20°C (+20°C)`). |
| `-v` | `--verbose` | Increase output verbosity, showing a detailed 3-day ASCII weather forecast table. |
| `-h` | `--help` | Show the automatically generated help message and exit. |
| `-l` | `--location` | Manual location selection. |
