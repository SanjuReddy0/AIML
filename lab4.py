import csv

def load_csv(filename):
    with open(filename, 'r') as file:
        reader = csv.reader(file)
        data = list(reader)
        # Separate headers and data instances
        headers = data[0][:-1]
        instances = [row[:-1] for row in data[1:]]
        labels = [row[-1] for row in data[1:]]
    return headers, instances, labels

def candidate_elimination(filename):
    headers, concepts, target = load_csv(filename)
    num_attributes = len(concepts[0])

    # Initialization
    # S0: Most Specific Hypothesis ['0', '0', '0', '0']
    # G0: Most General Hypothesis ['?', '?', '?', '?']
    specific_h = ['0'] * num_attributes
    general_h = [['?' for _ in range(num_attributes)] for _ in range(num_attributes)]

    print(f"Initial S0: {specific_h}")
    print(f"Initial G0: {general_h}\n" + "="*50)

    for i, (instance, label) in enumerate(zip(concepts, target), 1):
        print(f"\nProcessing Instance D{i}: {instance} | Target: {label}")

        if label == 'Yes':
            # Handle Positive Instance
            # 1. Update Specific Hypothesis (S)
            for j in range(num_attributes):
                if specific_h[j] == '0':
                    specific_h[j] = instance[j]
                elif specific_h[j] != instance[j]:
                    specific_h[j] = '?'

            # 2. Remove inconsistent hypotheses from G
            general_h = [
                g for g in general_h
                if all(g[k] == '?' or g[k] == specific_h[k] for k in range(num_attributes))
            ]

        elif label == 'No':
            # Handle Negative Instance
            # 1. Minimally specialize G to exclude negative instance
            new_general_h = []
            for g in general_h:
                for j in range(num_attributes):
                    if g[j] == '?':
                        if instance[j] != specific_h[j] and specific_h[j] != '0':
                            new_g = g.copy()
                            new_g[j] = specific_h[j]
                            new_general_h.append(new_g)
            general_h = new_general_h

        # Filter out duplicates and invalid general hypotheses
        general_h = [g for g in general_h if g != ['?'] * num_attributes or label != 'No']

        print(f"S{i} = {specific_h}")
        print(f"G{i} = {general_h}")

    # Final pruning: remove hypotheses from G that are less general than S
    final_general_h = []
    for g in general_h:
        is_consistent = True
        for k in range(num_attributes):
            if g[k] != '?' and g[k] != specific_h[k]:
                is_consistent = False
                break
        if is_consistent:
            final_general_h.append(g)

    print("\n" + "="*50)
    print("FINAL RESULTS")
    print("="*50)
    print(f"S_final: {specific_h}")
    print(f"G_final: {final_general_h}")

if __name__ == "__main__":
    candidate_elimination('dataset.csv')
