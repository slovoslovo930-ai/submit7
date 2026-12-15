def most_frequent_char(text: str) -> str | None:
  if not text:
    return None

  counts: dict[str, int] = {}
  for char in text:
    counts[char] = counts.get(char, 0) + 1

  return max(counts, key=counts.get)



s = "mississippi"
print(most_frequent_char(s))
