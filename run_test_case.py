import os
import json
from app.delivery.service import DeliverySystem
from app.config import TEST_CASES_DIR


def run_all_tests():
    files = sorted(
        f for f in os.listdir(TEST_CASES_DIR)
        if f.endswith(".json")
    )

    if not files:
        print("❌ No test case files found in 'tests/' directory.")
        return

    passed = 0
    failed = 0

    print("\n🚀 Running All Test Cases")
    print("-" * 40)

    for file in files:
        path = os.path.join(TEST_CASES_DIR, file)
        print(f"\n▶️ Running {file}")

        try:
            with open(path, "r") as f:
                data = json.load(f)

            system = DeliverySystem(data)
            system.deliver_packages()
            result = system.generate_report()

            print("✅ SUCCESS")
            print(json.dumps(result, indent=2))

            passed += 1

        except Exception as e:
            print(f"❌ FAILED: {e}")
            failed += 1

    print("\n" + "-" * 40)
    print(f"✅ Passed: {passed}")
    print(f"❌ Failed: {failed}")
    print(f"📦 Total: {passed + failed}")


if __name__ == "__main__":
    run_all_tests()
