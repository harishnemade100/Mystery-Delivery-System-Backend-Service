import json
import sys
from app.delivery.service import DeliverySystem


def run_test_case(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)

    system = DeliverySystem(data)
    system.deliver_packages()
    result = system.generate_report()

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python run_test_case.py <test_case.json>")
        sys.exit(1)

    run_test_case(sys.argv[1])
