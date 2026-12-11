from collections import Counter

with open("input.txt") as f:
    nums = [int(line.strip()) for line in f if line.strip()]

conteo = Counter(nums)
mas = conteo.most_common(3)

parte1 = mas[0][0] * mas[1][0] * mas[2][0]

print(parte1)

menos = conteo.most_common()[-3:]
parte2 = menos[0][0] * menos[1][0] * menos[2][0]

print(parte2)