# Define print_scores()
def print_scores(score_list, score_bonus):
  for i in range(len(score_list)):
    final_score = score_list[i] + score_bonus
    print(f"Original Score: {score_list[i]}")
    print(f"Final Score: {final_score}")
    print(f"Bonus: {score_bonus}")
    print()

print_scores([67, 68, 72, 71, 69], 10)
print("- - - \n") # Print newline
print_scores([67, 68, 72, 71, 69], 5)