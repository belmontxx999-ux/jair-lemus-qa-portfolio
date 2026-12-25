import os

# Set the active server URL through an environment variable.
URL_SERVICE = os.getenv(
    "URBAN_GROCERS_URL",
    "https://your-active-server-url.com"
)

CREATE_USER_PATH = "/api/v1/users/"
CREATE_KIT_PATH = "/api/v1/kits"