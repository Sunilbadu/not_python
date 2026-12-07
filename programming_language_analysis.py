
from collections import Counter

# 1. Store programming languages in a list
languages = [
    "Python", "Java", "Python", "C++", "Java",
    "Python", "C", "JavaScript", "Python", "Java",
    "C++", "Python", "C", "Python", "Java",
    "C++", "JavaScript", "Python", "C", "C++"
]

# 2. Count frequency of each language
frequency = Counter(languages)

# 3. Calculate total observations
total = sum(frequency.values())

# 4. Display frequency and percentage
print("PROGRAMMING LANGUAGE FREQUENCY")

for language, count in frequency.items():
    percentage = (count / total) * 100
    print(f"{language}: {count} Occurrences, {percentage}%")

# 5. Identify the most popular language
print("\nMost Popular Language:", frequency.most_common(1))

# 6. Display top three languages
print("Top Three Languages:", frequency.most_common(3))

# 7. Display total observations
print("Total Observations:", total)
5