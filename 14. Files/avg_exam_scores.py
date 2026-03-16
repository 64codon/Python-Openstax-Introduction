# Open the file
student_csv = open("C:/Users/karim/Documents/PyLearn/14. Files/fe.csv")
# Move the pointer to the next row/line
student_csv.readline()

# Store each row within a nested list
studentinfo_rows = student_csv.readlines()

# Initialize the sum of scores
sum_scores = 0

# Iterate over the list
for row in studentinfo_rows:
  # Form a list to separate the score value from the student ID
  curr = row.split(",")
  # Get the student score
  individual_score = int(curr[-1])
  # Get the sum of scores
  sum_scores += individual_score

# Get the number of students
num_students = len(studentinfo_rows)
# Evaluate the average
avg = sum_scores / num_students

# Close the file
student_csv.close()
  
print(avg)