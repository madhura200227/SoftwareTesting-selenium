import subprocess
import sys
from pathlib import Path

TESTS = [
    "set_a/test_college_system.py",
    "set_a/test_online_banking.py",
    "set_b/test_feedback_faq.py",
    "set_b/test_feedback_form.py",
    "set_b/test_library_borrow.py",
]

root = Path(__file__).resolve().parent
failed = []

for test in TESTS:
    print(f"\n--- Running {test} ---")
    result = subprocess.run([sys.executable, str(root / test)])
    if result.returncode != 0:
        failed.append(test)

print("\n=== Summary ===")
print(f"Passed: {len(TESTS) - len(failed)}/{len(TESTS)}")
if failed:
    print("Failed:", ", ".join(failed))
    sys.exit(1)
