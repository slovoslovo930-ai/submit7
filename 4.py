def first_unique_char(text: str) -> str | None:
  counts: dict[str, int] = {}
  for char in text:
    counts[char] = counts.get(char, 0) + 1

  for char in text:
    if counts[char] == 1:
      return char

  return None



s = "aabbcddee"
print(first_unique_char(s))
