def invert_dict(d: dict) -> dict:
  return {value: key for key, value in d.items()}



data = {'a': 1, 'b': 2, 'c': 3}
print(invert_dict(data))
