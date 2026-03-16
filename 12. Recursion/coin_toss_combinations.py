def print_H_T(num_tosses, event1="H", event2="T", outcome=""):
    if num_tosses == 0:
      print(outcome)
      return
    
    print_H_T(num_tosses - 1, event1, event2, outcome + event1)

    print_H_T(num_tosses - 1, event1, event2, outcome + event2)

N = int(input("Enter the number of tosses: \n"))
print_H_T(N)