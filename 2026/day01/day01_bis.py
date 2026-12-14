import math

counts = {}
with open('input.txt') as input_fd:
    for line in input_fd:
        id_num = str(line.strip())
        counts.setdefault(id_num, 0)
        counts[str(id_num)] += 1

# Get key-value tuples sorted by value
sorted_ids = sorted(counts.items(), key=lambda x: x[1], reverse=True)

n = 3
print(f"Top 10 results: {sorted_ids[:10]}")
topn_ids = [int(i[0]) for i in sorted_ids[:n]]
result1 = math.prod(topn_ids)
print(f"Top {n} IDs: {topn_ids}. Multiplication: {result1}")

print(f"Bottom 10 results: {sorted_ids[-10:]}")
botn_ids = [int(i[0]) for i in sorted_ids[-n:]]
result2 = math.prod(botn_ids)
print(f"Bottom {n} IDs: {botn_ids}. Multiplication: {result2}")
