import json
import random


def create_mock_data(records=50):
    data = []
    for i in range(records):
        entry = {
            "transaction_id": f"TXN-{1000 + i}",
            "amount": round(random.uniform(10.0, 5000.0), 2),
            "status": random.choice(["SUCCESS", "PENDING", "FAILED"]),
            "timestamp": "2024-05-20T10:00:00Z"
        }
        data.append(entry)

    with open('raw_data.json', 'w') as f:
        json.dump(data, f, indent=4)
    print("Mock data generated: raw_data.json")


if __name__ == "__main__":
    create_mock_data()