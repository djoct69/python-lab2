# average.py
nums = [float(input(f"Введіть число {i+1}: ")) for i in range(3)]
average = sum(nums) / len(nums)
print("Середнє арифметичне:", average)
