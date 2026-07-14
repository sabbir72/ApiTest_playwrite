import json
import logging
from urllib.request import Request, urlopen

# Configure Logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def test_get_todo():

    # API Endpoint
    url = "https://jsonplaceholder.typicode.com/todos/1"

    # Request
    request = Request(
        url,
        headers={"Content-Type": "application/json"},
        method="GET"
    )

    # Send Request
    with urlopen(request) as response:
        status = response.getcode()
        body = json.loads(response.read().decode())

    # -----------------------------
    # Print Output (Learning)
    # -----------------------------
    print("\n===== PRINT OUTPUT =====")
    print("Status Code:", status)
    print("Response Body:", body)

    # -----------------------------
    # Logging Output (Professional)
    # -----------------------------
    logging.info("===== LOGGING OUTPUT =====")
    logging.info("Status Code: %s", status)
    logging.info("Response Body: %s", body)

    # Assertions
    assert status == 200
    assert body["id"] == 1

    print("✅ API Test Passed")
    logging.info("✅ API Test Passed")