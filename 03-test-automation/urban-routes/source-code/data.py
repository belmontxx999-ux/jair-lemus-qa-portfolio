


import os

# Configure the active test server using an environment variable.
URBAN_ROUTES_URL = os.getenv(
    "URBAN_ROUTES_URL",
    "https://your-active-server.example/?lng=es"
)

# Test data
ADDRESS_FROM = "East 2nd Street, 601"
ADDRESS_TO = "1300 1st St"

PHONE_NUMBER = "+10000000000"

CARD_NUMBER = "0000 0000 0000 0000"
CARD_CODE = "000"

MESSAGE_FOR_DRIVER = "Show me the way to the museum"
