import numpy as np

# Example student scores (out of 100)
scores = np.array([88, 92, 79, 93, 85, 78, 95, 90, 82, 87])

# 1. Basic statistics
print("Average score:", np.mean(scores))
print("Highest score:", np.max(scores))
print("Lowest score:", np.min(scores))
print("Standard deviation:", np.std(scores))

# 2. Find students who scored above 90
high_scorers = scores[scores > 90]
print("Students scoring above 90:", high_scorers)

# 3. Normalize scores (0 to 1)
normalized_scores = (scores - np.min(scores)) / (np.max(scores) - np.min(scores))
print("Normalized scores:", normalized_scores)

# 4. Sort scores
sorted_scores = np.sort(scores)
print("Sorted scores:", sorted_scores)
