def count_words(sentence: str) -> dict[str, int]:
  counts: dict[str, int] = {}
  for word in sentence.split():
    counts[word] = counts.get(word, 0) + 1
  return counts



s = "to be or not to be"
print(count_words(s))
