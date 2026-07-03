from app.collector.client import StatusHubClient


def main():

    client = StatusHubClient()

    response = client.get(
        "/api/event/by-date",
        params={
            "startOfDay": 1783047600,
            "endOfDay": 1783133999,
        },
    )

    print()

    print("=" * 80)

    print("STATUS:", response.status_code)

    print()

    print(response.json().keys())

    print("=" * 80)


if __name__ == "__main__":
    main()