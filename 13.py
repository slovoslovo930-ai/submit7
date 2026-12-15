def evaluate_students(scores: dict[str, int], passing_score: int = 60) -> None:
  print(scores)
  for name, score in scores.items():
    status = "Pass" if score >= passing_score else "Fail"
    print(f"{name}: {status}")


# Example reading lines until EOF
scores: dict[str, int] = {}
while True:
  try:
    line = input().strip()
  except EOFError:
    break
  if not line:
    continue
  name, score_str = line.split()
  scores[name] = int(score_str)

evaluate_students(scores)
