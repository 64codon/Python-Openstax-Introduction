iris_dataset = open("C:\\Users\\karim\\Documents\\PyLearn\\14. Files\\iris.csv")

# Move the pointer one line down
iris_dataset.readline()
# Initialize variables
# Stream over each line in the file
sum_lengths = 0 # The variable to store the sum of setosa lengths
num = 0 # The variable to count the setosa
for line in iris_dataset:
  line = line.strip("\n")
  row = line.split(",")

  if not line:
    continue
  
  if row[4] == "setosa":
    sum_lengths += float(row[2])
    num += 1

iris_dataset.close()

avg = round((sum_lengths / num), 4)
print(f"The average petal length of Iris Setosa is {avg} length units")