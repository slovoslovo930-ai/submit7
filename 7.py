def merge_dicts(d1: dict, d2: dict) -> dict:
  return d1 | d2



dict1 = {'a': 1, 'b': 2}
dict2 = {'b': 3, 'c': 4}
print(merge_dicts(dict1, dict2))
