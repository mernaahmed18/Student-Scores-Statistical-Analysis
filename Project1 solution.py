import pandas as pd
import matplotlib.pyplot as plt
import math

# 1. Raw data
# data = pd.read_csv("data.csv")
# print(data.head())


data = [80, 74, 81, 90, 73, 73, 91, 83, 70, 80, 70, 70, 77, 56, 58, 69, 65, 78,
        66, 61, 90, 73, 76, 61, 70, 76, 63, 79, 69, 72, 69, 94, 75, 64, 83, 63,
        77, 55, 62, 77, 82, 77, 74, 72, 60, 68, 70, 86, 78, 57, 78, 71, 68, 81,
        85, 84, 67, 72, 78, 85, 70, 73, 64, 63, 83, 89, 74, 85, 79, 69, 79, 90,
        75, 91, 50, 83, 76, 72, 76, 55, 73, 79, 90, 70, 67, 70, 84, 78, 70, 80,
        76, 85, 68, 72, 71, 60, 78, 78, 75, 73]

N = len(data)               
num_classes = 8  
print(N)
          

# 2. Determine class limits

minimum = min(data)         
maximum = max(data)        
data_range = maximum - minimum
class_width = math.ceil(data_range / num_classes)   # Width of each class

lower_limit = minimum
classes = []

# Create classes as tuples of (lower, upper)
for i in range(num_classes):
    upper_limit = lower_limit + class_width - 1
    classes.append((lower_limit, upper_limit))
    lower_limit = upper_limit + 1

# 3. Calculate frequencies mariem.moh.397

freq = []
for lower, upper in classes:
    count = sum(1 for x in data if lower <= x <= upper)
    freq.append(count)

rel_freq = [f / N for f in freq]   # Relative frequency

cum_freq = []          # Cumulative frequency
cum_relfreq = []       # Cumulative relative frequency
sumf = 0
rsumf = 0
for f in freq:
    sumf += f
    cum_freq.append(sumf)
for rf in rel_freq:
    rsumf += rf
    cum_relfreq.append(rsumf)


# 4. Calculate class boundaries and midpoints

boundaries = [(m - 0.5, n + 0.5) for m, n in classes]   # Class boundaries
midpoints = [(m + n) / 2 for m, n in classes]          # Class midpoints

# 5. Create grouped frequency table using pandas

df = pd.DataFrame({
    "Class Limits": classes,
    "Class Boundaries": boundaries,
    "Midpoint": midpoints,
    "Frequency": freq,
    "Relative Freq": rel_freq,
    "Cumulative Freq": cum_freq,
    "Cumulative Relative Freq": cum_relfreq
})

print("Grouped Frequency Distribution:")
print()
print(df)


# 6. Draw Histogram

bin_edges = [b[0] for b in boundaries] + [boundaries[-1][1]]  
plt.hist(data, bins=bin_edges, edgecolor="black", color="pink")  
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.title("Histogram of Students' Scores")
plt.xticks(bin_edges)
plt.yticks(range(0, max(freq)+5, 2))
plt.show()


# 7. Draw Frequency Polygon

plt.plot(midpoints, freq, marker='o', color="lightblue")  
plt.xlabel("Scores")
plt.ylabel("Frequency")
plt.title("Frequency Polygon of Students' Scores")
plt.xticks(midpoints)
plt.yticks(range(0, max(freq)+5, 2))
plt.show()


# 8. Draw Ogive (Cumulative Frequency Curve)

x = [b[1] for b in boundaries]   
y = cum_freq
plt.plot(x, y, marker='o', color="darkgoldenrod")  
plt.xlabel("Scores")
plt.ylabel("Cumulative Frequency")
plt.title("Ogive (Cumulative Frequency Graph)")
plt.xticks(bin_edges)
plt.yticks(range(0, N+5, 5))
plt.show()


# 9. Calculate Mean, Standard Deviation, and Coefficient of Variation

# Mean
mean_raw = sum(data) / N
mean_grouped = sum(f * m for f, m in zip(freq, midpoints)) / N

# Standard Deviation 
std_raw = (sum((x - mean_raw) ** 2 for x in data) / (N-1)) ** 0.5
std_grouped = (sum(f * (m - mean_grouped) ** 2 for f, m in zip(freq, midpoints)) / (N-1)) ** 0.5

#  CV in percentage
cv_raw = (std_raw / mean_raw) * 100
cv_grouped = (std_grouped / mean_grouped) * 100


print("\nMean of Raw Data:", round(mean_raw,2))
print("Mean of Grouped Data:", round(mean_grouped,2))
print("Standard Deviation of Raw Data:", round(std_raw,2))
print("Standard Deviation of Grouped Data:", round(std_grouped,2))
print("Coefficient of Variation of Raw Data (%):", round(cv_raw,2))
print("Coefficient of Variation of Grouped Data (%):", round(cv_grouped,2))
