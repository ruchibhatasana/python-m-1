
fee = 1500
rate = 8.5
gym_name = "Bright Fitness"
is_open = True
workouts = ["Yoga", "Cardio", "Zumba"]
trainer = {"name": "Rahul", "age": 30}

print("Fee Type       :", type(fee))
print("Rate Type      :", type(rate))
print("Gym Name Type  :", type(gym_name))
print("Open Flag Type :", type(is_open))
print("Workouts Type  :", type(workouts))
print("Trainer Type   :", type(trainer))

fee_copy = fee

print("\nBefore Changing Value:")
print("ID of fee      :", id(fee))
print("ID of fee_copy :", id(fee_copy))

fee_copy = 2000

print("\nAfter Changing Value:")
print("ID of fee      :", id(fee))
print("ID of fee_copy :", id(fee_copy))

print("\nFee      :", fee)
print("Fee Copy :", fee_copy)
