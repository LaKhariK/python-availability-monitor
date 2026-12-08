
# Python Availability Monitor

A Python-based availability monitoring tool that checks the health of multiple services using HTTP requests.

## Features

- Monitors three independent services.
- Uses HTTP GET requests to check service availability.
- Tracks response times in milliseconds.
- Detects HTTP errors and connection failures.
- Sends alerts after three consecutive failures.
- Detects service recovery.
- Records events in a log file using UTC timestamps.
- Runs continuously at a configured interval.

## Technologies

- Python
- Requests
- Flask (for local testing)
- Logging


## Installation

1. Clone or download this repository.
2. Navigate to the project directory.
3. Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Running the Monitor

1. Configure the service URLs in `conf.py`.
2. Start the availability monitor:

```bash
python3 monitor.py
```

The monitor will continuously check the configured services and record results in `logs/monitor.log`.


## Alerting and Recovery

- A service is considered healthy when it returns an HTTP 2xx status code.
- HTTP errors and connection failures are counted as failures.
- An alert is generated after three consecutive failures.
- When a service recovers, the failure counter resets and a recovery message is logged.
- Each service is monitored independently.


## Configuration

Service URLs and monitoring settings are stored in `conf.py`.

The monitor uses:
- A 5-second request timeout.
- HTTP GET requests.
- Redirects disabled.
- TLS certificate verification enabled.
- A configurable monitoring interval.

