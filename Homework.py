scores = [80, 90, 70, 100, 60]
total_papers = len(scores)
print("All scores:")
for score in scores:
    print(score)
    
total_points = sum(scores)
average_score = total_points / total_papers
lowest_score = min(scores)
highest_score = max(scores)

print("Total points:", total_points)
print("Average score:", average_score)
print("Lowest score:", lowest_score)
print("Highest score:", highest_score)
