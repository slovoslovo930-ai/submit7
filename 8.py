def group_words_by_length(words: list[str]) -> dict[int, list[str]]:
  grouped: dict[int, list[str]] = {}
  for word in words:
    length = len(word)
    grouped.setdefault(length, []).append(word)
  return grouped



text = "cat dog elephant fox ant"
print(group_words_by_length(text.split()))
