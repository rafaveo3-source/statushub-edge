import httpx

from app.core.config import settings


class HttpClient:
    def __init__(self) -> None:
        self.client = httpx.Client(
            timeout=settings.TIMEOUT,
            follow_redirects=True,
            headers={
                "User-Agent": (
                    "Mozilla/5.0 "
                    "(Windows NT 10.0; Win64; x64) "
                    "AppleWebKit/537.36 "
                    "(KHTML, like Gecko) "
                    "Chrome/137.0.0.0 Safari/537.36"
                ),
                "Accept": "application/json",
            },
        )

    def get(self, url: str, **kwargs) -> httpx.Response:
        response = self.client.get(url, **kwargs)

        print("\n" + "=" * 80)
        print("REQUEST")
        print("=" * 80)
        print(f"METHOD : {response.request.method}")
        print(f"URL    : {response.request.url}")
        print(f"STATUS : {response.status_code}")

        if response.status_code >= 400:
            print("\nRESPONSE")
            print("-" * 80)
            print(response.text[:1000])

        response.raise_for_status()

        return response