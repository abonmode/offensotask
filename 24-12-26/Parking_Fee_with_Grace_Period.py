#Parking Fee with Grace Period
parking_duration = int(input("Enter Parking Duration in Minutes: "))

if parking_duration <= 0:

    print("Invalid Parking Duration")

elif parking_duration <= 30:

    print("First 30 Minutes: Free")
    print("Parking Fee: 0")

else:

    billable_duration = parking_duration - 30

    if parking_duration <= 120:

        parking_fee = ((billable_duration + 59) // 60) * 20

    else:

        first_charge = 20

        additional_minutes = parking_duration - 120

        additional_charge = ((additional_minutes + 59) // 60) * 30

        parking_fee = first_charge + additional_charge

    print("First 30 Minutes: Free")
    print("Billable Duration:", billable_duration, "Minutes")
    print("Parking Fee:", parking_fee)
