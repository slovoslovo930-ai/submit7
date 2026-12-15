NUMBER_WORDS: dict[str, int] = {
    "zero": 0,
    "one": 1,
    "two": 2,
    "three": 3,
    "four": 4,
    "five": 5,
    "six": 6,
    "seven": 7,
    "eight": 8,
    "nine": 9,
}


def sum_number_words(expression: str) -> int:
  total = 0
  for token in expression.lower().split():
    if token in NUMBER_WORDS:
      total += NUMBER_WORDS[token]
  return total



s = "one plus four plus two"
print(sum_number_words(s))
