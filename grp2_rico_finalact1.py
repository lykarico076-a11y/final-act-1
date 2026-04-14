# =========================
# PART 1: IDENTIFY & CREATE
# =========================

# 1. Tuple of 5 favorite fruits
fruits = ("apple", "banana", "mango", "grapes", "orange")
print("Fruits (Tuple):", fruits)

# 2. List of 5 daily tasks
tasks = ["Wake up", "Eat breakfast", "Study", "Exercise", "Sleep"]
print("Tasks (List):", tasks)

# 3. Set of unique numbers
numbers = [1, 2, 2, 3, 4, 4, 5]
unique_numbers = set(numbers)
print("Unique Numbers (Set):", unique_numbers)

# 4. Dictionary
student = {
    "name": "Lyka",
    "age": 18,
    "course": "IT"
}
print("Student (Dictionary):", student)


# =========================
# PART 2: MANIPULATION
# =========================

# LIST TASKS
print("\n--- List Tasks ---")
tasks.append("Do homework")  # Add new task
tasks.remove("Exercise")     # Remove one task
tasks.sort()                 # Sort the list
print("Updated Tasks:", tasks)


# TUPLE TASKS
print("\n--- Tuple Tasks ---")
try:
    fruits[0] = "pineapple"
except TypeError as e:
    print("Error:", e)

print("Explanation: Tuples are immutable, meaning they cannot be changed.")


# SET TASKS
print("\n--- Set Tasks ---")
unique_numbers.add(6)      # Add number
unique_numbers.remove(3)   # Remove number
print("Updated Set:", unique_numbers)

# Show duplicates removed
print("Original list:", numbers)
print("Set (duplicates removed):", unique_numbers)


# DICTIONARY TASKS
print("\n--- Dictionary Tasks ---")
student["grade"] = "12"   # Add new key
student["age"] = 19       # Update age

print("Updated Dictionary:", student)

# Print all keys and values
print("Keys:", student.keys())
print("Values:", student.values())
