def read_student_records(n: int) -> dict[str, list[str | float]]:
  records: dict[str, list[str | float]] = {}
  for _ in range(n):
    student_id, name, major, gpa_str = input().split()
    records[student_id] = [name, major, float(gpa_str)]
  return records


def print_student_records(records: dict[str, list[str | float]]) -> None:
  for student_id, details in records.items():
    print(f"{student_id}: {details}")



n = int(input())
students = read_student_records(n)
print_student_records(students)
