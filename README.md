# Temperature and humidity monitoring

An ESP32 reads a DHT11 sensor, shows the values on an LCD screen and sends them to InfluxDB Cloud. A small Flask page displays them through an embedded Grafana panel.

![ESP32 with its sensor and display](https://github.com/user-attachments/assets/a649b9ab-faa9-4a02-80ae-27fe8c6d7588)

## How it fits together

ESP32 (MicroPython) sends to InfluxDB Cloud, Grafana reads InfluxDB, and the Flask page embeds the Grafana panel.

```
.
├── app.py                      # Flask page
├── templates/dashboard.html    # Embedded Grafana panel
├── docker-compose.yml          # Flask and Grafana
├── Dockerfile
├── requirements.txt
└── esp32/
    ├── boot.py                 # Runs the scripts at start-up
    ├── Hygrothermograph.py     # Reads the sensor and sends the data
    ├── config.example.py       # Settings to copy to config.py
    ├── I2C_LCD.py              # LCD drivers
    └── LCD_API.py
```

## Set up the ESP32

You need an ESP32 with MicroPython, a DHT11 on pin 18, and an I2C LCD on pins 13 (SDA) and 14 (SCL).

1. Copy the settings file and fill it in:
   ```sh
   cp esp32/config.example.py esp32/config.py
   ```
2. Upload the files of `esp32/` to the board, including `config.py`.

`config.py` holds your Wi-Fi password and your InfluxDB token. Git ignores it: keep it that way. Prefer a token that can only write to your bucket.

## Start the dashboard

```sh
docker compose up --build
```

- Dashboard: http://localhost:5000
- Grafana: http://localhost:3001

In Grafana, add InfluxDB as a data source and create a panel. Then replace the `iframe` address in `templates/dashboard.html` with the address of your own panel.

## License

MIT, see [LICENSE](LICENSE).
