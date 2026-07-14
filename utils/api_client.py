from playwright.sync_api import sync_playwright

class APIClient:
    def __init__(self):
        self.playwright = sync_playwright().start()

        self.request = self.playwright.request.new_context(
            base_url="https://reqres.in",
            extra_http_headers={
                "x-api-key": "reqres_c2d5cf670a4f467c9109120d35ad72f9"
            }
        )

    def close(self):
        self.request.dispose()
        self.playwright.stop()