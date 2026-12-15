def char_counts(text: str) -> dict[str, int]:
  counts: dict[str, int] = {}
  for char in text:
    counts[char] = counts.get(char, 0) + 1
  return counts


def check_anagram(s1: str, s2: str) -> str:
  if len(s1) != len(s2):
    return "Not Anagram"
  return "Anagram" if char_counts(s1) == char_counts(s2) else "Not Anagram"



print(check_anagram("listen", "silent"))
