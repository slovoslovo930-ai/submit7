def group_words_by_first_letter(words: list[str]) -> dict[str, list[str]]:
  grouped: dict[str, list[str]] = {}
  for word in words:
    if not word:
      continue
    first_letter = word[0]
    grouped.setdefault(first_letter, []).append(word)
  return grouped



text = "apple ant bat ball cherry"
print(group_words_by_first_letter(text.split()))

