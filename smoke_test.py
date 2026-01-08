import time
import requests

def main():
    # wait for the service to start
    for _ in range(15):
        try:
            r = requests.get("http://localhost:8000/health", timeout=2)
            if r.status_code == 200:
                break
        except Exception:
            time.sleep(1)

    # send a prediction request
    r = requests.post(
        "http://localhost:8000/predict",
        json={"user_id": "smoke_user"},
        timeout=5
    )

    assert r.status_code == 200
    data = r.json()
    assert "prediction" in data
    assert "score" in data

    print("SMOKE TEST PASSED")

if __name__ == "__main__":
    main()