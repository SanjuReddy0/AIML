import pandas as pd

# Load the dataset
data = pd.read_csv("workload_data.csv")

hypothesis = None

for index, row in data.iterrows():
    if row["High-Performance Edge"] == "Yes":
        instance = row[:-1].tolist()

        if hypothesis is None:
            hypothesis = instance
        else:
            for i in range(len(hypothesis)):
                if hypothesis[i] != instance[i]:
                    hypothesis[i] = "?"

    print(f"After Row {index+1}: {hypothesis}")

print("\nFinal Hypothesis:")
print(hypothesis)



out put
After Row 1: ['High', 'Large', 'High', 'Dedicated', 'Yes']
After Row 2: ['High', 'Large', 'High', 'Dedicated', 'Yes']
After Row 3: ['High', 'Large', 'High', '?', 'Yes']
After Row 4: ['High', 'Large', 'High', '?', 'Yes']
After Row 5: ['High', 'Large', 'High', '?', '?']

Final Hypothesis:
['High', 'Large', 'High', '?', '?']
