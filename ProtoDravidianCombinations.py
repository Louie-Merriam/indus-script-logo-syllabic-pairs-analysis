import numpy as np
import multiprocessing as mp
import csv
import copy
import re

# Read words from list3.txt and list1.txt
with open("list3.txt", "r") as f:
    numbers = f.read().split(", ")
    numbers = [re.sub('"', '', num) for num in numbers]

with open("list1.txt", "r") as f:
    list2 = f.read().split(", ")
    list2 = [re.sub('"', '', word) for word in list2]

def levenshtein_distance(a, b):
    dp = np.zeros((len(a) + 1, len(b) + 1))
    for i in range(len(a) + 1):
        dp[i][0] = i
    for j in range(len(b) + 1):
        dp[0][j] = j
    for i in range(1, len(a) + 1):
        for j in range(1, len(b) + 1):
            if a[i - 1] == b[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = min(
                    min(dp[i - 1][j], dp[i][j - 1]) + 1, dp[i - 1][j - 1] + 1
                )
    return dp[len(a)][len(b)]

def process_combination(args):
    word1, list2 = args
    results = []
    for word3 in list2:
        combined1 = word3 + word1
        for term1 in list2:
            distance1 = levenshtein_distance(combined1, term1)
            if distance1 <= 1:
                results.append((combined1, word3, word1, term1, distance1))
    return results

# Parallel processing
with mp.Pool(mp.cpu_count()) as pool:
    args_list = [(word1, list2) for word1 in numbers]
    all_results = pool.map(process_combination, args_list)

results = []
for partial_result in all_results:
    results.extend(partial_result)

# Write results to CSV
with open("levenshtein_combinations.csv", "w", newline="") as csvfile:
    writer = csv.writer(csvfile)
    writer.writerow(["Combined1", "Word3", "Word1", "Term1", "Levenshtein Distance"])
    for combined1, word3, word1, term1, distance in results:
        writer.writerow([combined1, word3, word1, term1, distance])

print("Results written to levenshtein_combinations.csv")
