def clean_dict(data: dict[str, str | None]) -> dict[str, str | None]:
  return {k: v for k, v in data.items() if v is not None and v != ""}



n = int(input())
raw: dict[str, str | None] = {}

for _ in range(n):
  parts = input().split(maxsplit=1)
  key = parts[0]
  val_str = parts[1].strip() if len(parts) > 1 else ""
  raw[key] = None if val_str.upper() == "NONE" else val_str

print(raw)
cleaned = clean_dict(raw)
print(cleaned)
