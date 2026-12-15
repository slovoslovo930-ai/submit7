def count_vowels_consonants(text: str) -> dict[str, int]:
  vowels = set("aeiouAEIOU")
  counts: dict[str, int] = {"vowels": 0, "consonants": 0}

  for char in text:
    if char.isalpha():
      if char in vowels:
        counts["vowels"] += 1
      else:
        counts["consonants"] += 1

  return counts



s = "hello world"
print(count_vowels_consonants(s))
