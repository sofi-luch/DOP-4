import subprocess

tests = [("2\n3\n", "5"), ("10\n-4\n", "6"),]

ok = True
for inp, expected in tests:
  result = subprocess.run(["./solution"], input=inp, capture_output=True, text=True,)
  actual = result.stdout.strip()

  if result.returncode != 0:
    print(f"FAIL: вход {inp!r}, программа завершилась с кодом {result.returncode}")
    ok = False
  continue

  if actual != expected:
    print(f"FAIL: вход {inp!r}, ожидался {expected!r}, получено {actual!r}")
    ok = False
  else:
    print(f"OK: вход {inp!r} -> {actual!r}")

if not ok:
  print("Есть ошибки")
  exit(1)

print("Все проверки пройдены")
