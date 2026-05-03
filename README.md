# Sensor Data Logger

This repository contains a Python script (`sensor_data_ingestor.py`) designed to read data from a serial sensor and store it into an SQLite database.

## Features

-   **Serial Communication:** Reads data from a specified serial port.
-   **Data Persistence:** Stores sensor readings, along with a timestamp, into an SQLite database.
-   **Error Handling:** Includes basic error handling for serial communication and database operations.

## Setup

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/JairKunPE/sensor-data-logger.git
    cd sensor-data-logger
    ```

2.  **Create a virtual environment (recommended):**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    The script requires the `pyserial` library.
    ```bash
    pip install pyserial
    ```

4.  **Configure the Serial Port:**
    Open `sensor_data_ingestor.py` and modify the `SERIAL_PORT` and `BAUD_RATE` variables to match your sensor's configuration.

    ```python
    SERIAL_PORT = '/dev/ttyUSB0'  # Example: '/dev/ttyUSB0' on Linux, 'COM3' on Windows
    BAUD_RATE = 9600              # Must match your sensor's baud rate
    ```

## Usage

To start logging data from your sensor:

```bash
source venv/bin/activate # If you created a virtual environment
python sensor_data_ingestor.py
```

The script will create a `sensor_data.db` file in the same directory, where all sensor readings will be stored. You can stop the script at any time by pressing `Ctrl+C`.

## Database Structure

The `sensor_data.db` SQLite database will contain a table named `readings` with the following columns:

-   `id`: INTEGER (Primary Key, Auto-increment)
-   `timestamp`: TEXT (Format: YYYY-MM-DD HH:MM:SS)
-   `sensor_value`: REAL (The numerical value read from the sensor)

## Contributing

Feel free to open issues or submit pull requests if you have suggestions or improvements.
