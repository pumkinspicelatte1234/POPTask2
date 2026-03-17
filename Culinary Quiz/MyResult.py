# MyResult.py
# Quiz Results

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ANSWER_FILE = "Answers.txt"

# Answers
data = pd.read_csv(
    ANSWER_FILE,
    header=None,
    names=["Name", "Q1", "Q2", "Q3", "Q4", "Score"]
)

print("\nParticipants Data")
print(data)

# Statistical Analysis
average_score = np.mean(data["Score"])
median_score = np.median(data["Score"])
mean_score = data["Score"].mean()

print("\nStatistical Analysis Results")
print("Average Score:", average_score)
print("Median Score:", median_score)
print("Mean Score:", mean_score)

# Total marks per question
q1_total = data["Q1"].count()
q2_total = data["Q2"].count()
q3_total = data["Q3"].count()
q4_total = data["Q4"].count()

print("\nTotal Participants per Question")
print("Q1:", q1_total)
print("Q2:", q2_total)
print("Q3:", q3_total)
print("Q4:", q4_total)

# Plot score distribution
plt.figure(figsize=(6,4))
plt.bar(data["Name"], data["Score"])
plt.title("Quiz Score by Participant")
plt.xlabel("Participants")
plt.ylabel("Score")
plt.show()