import requests


def main():
    url = "http://127.0.0.1:5000/"
    try:
        resp = requests.get(url, timeout=5)
        print(f"Status: {resp.status_code}")
        try:
            print(resp.json())
        except ValueError:
            print(resp.text)
    except requests.RequestException as e:
        print("Request failed:", e)


if __name__ == "__main__":
    main()
