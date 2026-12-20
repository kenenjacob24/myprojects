import numpy as np

# Countries and Olympic years
countries = ["USA", "China", "UK", "Russia", "Germany"]
years = [2008, 2012, 2016, 2020]

# Gold medal data (example values)
medals = np.array([
    [36, 46, 46, 39],
    [48, 38, 26, 38],
    [19, 29, 27, 22],
    [23, 19, 19, 20],
    [16, 11, 17, 10]
])

# Display the data
print("Olympic Gold Medal Data:")
print(medals)

# Calculate total medals
print("\nTotal medals:", np.sum(medals, axis=1))

# Calculate average medals
print("Average medals:", np.mean(medals, axis=1))

# Calculate standard deviation
print("Standard deviation:", np.std(medals, axis=1))

# Find best and worst countries
print("\nBest country:", countries[np.argmax(np.sum(medals, axis=1))])
print("Worst country:", countries[np.argmin(np.sum(medals, axis=1))])

# Find the highest medal count for each Olympics
print("\nHighest medals each year:", np.max(medals, axis=0))

# Find countries with more than 30 medals in 2020
print("\nCountries with more than 30 medals in 2020:")
for i in range(len(countries)):
    if medals[i, 3] > 30:
        print(countries[i])

# Calculate percentiles
print("\n50th percentile:", np.percentile(medals, 50))
print("90th percentile:", np.percentile(medals, 90))

# Predict future medals using weighted average
weights = [0.1, 0.2, 0.3, 0.4]

prediction = np.average(medals, axis=1, weights=weights)

print("\nPredicted future medals:")
for i in range(len(countries)):
    print(countries[i], round(prediction[i], 2))