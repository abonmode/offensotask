#Time Conversion – Parking Application
parking_time = int(input("Enter Parking Time in Minutes: "))

hours = parking_time // 60
minutes = parking_time % 60

billable_hours = (parking_time + 59) // 60

parking_fee = billable_hours * 20

print("Parking Duration:", hours, "Hours", minutes, "Minutes")
print("Billable Hours:", billable_hours)
print("Parking Fee:", parking_fee)
