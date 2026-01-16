"""
Launch all travel microservices simultaneously.

This script starts all four services (Flight, Hotel, Activity, Itinerary) on different ports.
Press Ctrl+C to stop all services.
"""

import subprocess
import sys
import os
import time
import signal

# Service configurations
SERVICES = [
    {
        "name": "Flight Service",
        "dir": "flight_service",
        "port": 8001,
    },
    {
        "name": "Hotel Service",
        "dir": "hotel_service",
        "port": 8002,
    },
    {
        "name": "Activity Service",
        "dir": "activity_service",
        "port": 8003,
    },
    {
        "name": "Itinerary Service",
        "dir": "itinerary_service",
        "port": 8004,
    },
]

processes = []


def start_services():
    """Start all microservices."""
    print("=" * 60)
    print("  Travel Demo - Starting All Microservices")
    print("=" * 60)
    print()

    base_dir = os.path.dirname(os.path.abspath(__file__))

    for service in SERVICES:
        service_dir = os.path.join(base_dir, service["dir"])

        # Start uvicorn for each service
        cmd = [
            sys.executable,
            "-m",
            "uvicorn",
            "main:app",
            "--host",
            "0.0.0.0",
            "--port",
            str(service["port"]),
            "--reload",
        ]

        print(f"Starting {service['name']} on port {service['port']}...")

        process = subprocess.Popen(
            cmd,
            cwd=service_dir,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
        )
        processes.append(process)

    print()
    print("=" * 60)
    print("  All services started successfully!")
    print("=" * 60)
    print()
    print("  API Documentation (Swagger UI):")
    print("    - Flight Service:    http://localhost:8001/docs")
    print("    - Hotel Service:     http://localhost:8002/docs")
    print("    - Activity Service:  http://localhost:8003/docs")
    print("    - Itinerary Service: http://localhost:8004/docs")
    print()
    print("  Press Ctrl+C to stop all services")
    print("=" * 60)
    print()


def stop_services(signum=None, frame=None):
    """Stop all running services."""
    print()
    print("Stopping all services...")
    for process in processes:
        process.terminate()
    for process in processes:
        process.wait()
    print("All services stopped.")
    sys.exit(0)


if __name__ == "__main__":
    # Handle Ctrl+C gracefully
    signal.signal(signal.SIGINT, stop_services)
    signal.signal(signal.SIGTERM, stop_services)

    try:
        start_services()
        # Keep the main process running
        while True:
            time.sleep(1)
            # Check if any process has died
            for i, process in enumerate(processes):
                if process.poll() is not None:
                    print(f"Warning: {SERVICES[i]['name']} has stopped unexpectedly")
    except KeyboardInterrupt:
        stop_services()
