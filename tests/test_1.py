import json
from urllib.request import Request, urlopen

def test_get_todo():

    url = "https://jsonplaceholder.typicode.com/todos/1"

    request = Request(
        url,
        headers={"Content-Type":"application/json"},
        method="GET"
    )

    with urlopen(request) as response:

        status = response.getcode()
        body = json.loads(response.read().decode())

    print(status)
    print(body)

    assert status == 200
    assert body["id"] == 1