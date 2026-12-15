def count_chars(text: str) -> dict[str, int]:
  counts: dict[str, int] = {}
  for char in text:
    counts[char] = counts.get(char, 0) + 1
  return counts



s = "banana"
print(count_chars(s))


