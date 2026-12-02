import random

roll_count = 0

while True:
 choice = input("Roll the dice? (Y/N): ").lower()
 if choice == "y":
   try:
     num_dice =int(input("How many dice? "))
     num_sides = int(input("How many sides? "))
     if num_dice <= 0 or num_sides <= 0:
      print("Please enter a positive number.")
      continue
   except ValueError:
     print("Please enter a valid number.")

   roll_count += 1
   rolls = [random.randint(1, num_sides) for _ in range(num_dice)]
   print(f"({', '.join(map(str, rolls))}) [Rolls num: {roll_count}]")
 elif choice == "n":
   print("Goodbye!")
   break
 else:
   print("Invalid input. Please enter Y or N.")