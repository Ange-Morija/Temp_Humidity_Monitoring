# Copy this file to config.py, fill it in, and upload config.py to the ESP32.
# config.py is ignored by Git: never commit real credentials.

SSID = "YOUR_WIFI_NAME"
PASSWORD = "YOUR_WIFI_PASSWORD"

room = "livingroom"
sensor_id = "esp32_01"

INFLUX_URL = (
    "https://YOUR_REGION.cloud2.influxdata.com/api/v2/write"
    "?org=YOUR_ORG&bucket=YOUR_BUCKET&precision=s"
)
# Use a token that can only write to this bucket.
INFLUX_TOKEN = "YOUR_INFLUXDB_TOKEN"
