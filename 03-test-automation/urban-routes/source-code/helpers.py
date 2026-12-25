
def retrieve_phone_code(driver) -> str:
    """Recupera el código de confirmación telefónica desde los registros de Chrome."""

    import json
    import time
    from selenium.common import WebDriverException

    for attempt in range(10):
        try:
            logs = [
                log["message"]
                for log in driver.get_log("performance")
                if log.get("message")
                and "api/v1/number?number" in log.get("message")
            ]

            for log in reversed(logs):
                message_data = json.loads(log)["message"]
                request_id = message_data["params"]["requestId"]

                body = driver.execute_cdp_cmd(
                    "Network.getResponseBody",
                    {"requestId": request_id}
                )

                code = "".join(
                    character
                    for character in body["body"]
                    if character.isdigit()
                )

                if code:
                    return code

        except (WebDriverException, KeyError, ValueError):
            pass

        time.sleep(1)

    raise Exception(
        "No se encontró el código de confirmación del teléfono "
        "después de 10 intentos."
    )

