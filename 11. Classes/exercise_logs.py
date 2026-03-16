class ExerciseLog:
  def __init__(self, exercise_type, time):
    self.e_type = exercise_type
    self.duration = time

  def __add__(self, other):
    if self.e_type != other.e_type:
      return ExerciseLog(self.e_type + " and " + other.e_type, self.duration + other.duration)
    else:
      return ExerciseLog(self.e_type, self.duration + other.duration)
  
  def __str__(self):
    return f"{self.e_type}: {self.duration} minutes"

exercise1 = input()
duration1 = int(input())
log1 = ExerciseLog(exercise1, duration1)

exercise2 = input()
duration2 = int(input())
log2 = ExerciseLog(exercise2, duration2)

log_combined = log1 + log2
print(log_combined)