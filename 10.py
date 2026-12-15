def max_value_key(scores: dict[str, int]) -> str | None:
  if not scores:
    return None
  return max(scores, key=scores.get)


n = int(input())
scores: dict[str, int] = {}

for _ in range(n):
  key, value = input().split()
  scores[key] = int(value)

print(scores)
print(max_value_key(scores))
