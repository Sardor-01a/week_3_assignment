print("=== Parking Garage Calculator ===")
print("Enter day type: weekday, weekend, or holiday")
print("Type 'done' when finished entering hours")
weekday=8.00
weekend=6.00
holiday=5.00
total=0.00
while  True:
    day_type=input("Enter day type for one hour(weekday, weekend, holiday or [done]):")
    if day_type == "done":
        break
    elif day_type == "weekday":
        price=weekday
        total += price
        print(f"current price:{weekday}")
        print(f"Current total:{total}")
    elif day_type == "weekend":
        price=weekend
        total += price
        print(f"Current price: {weekend}")
        print(f"Current total:{total}")
    elif day_type == "holiday":
        price=holiday
        total += price
        print(f"Current price: {holiday}")
        print(f"Current total:{total}")
    else:
        print("Error!") 
        continue

subtotal= total
if subtotal>50.00:
    discount=7.00
else:
    discount=0
final_total=subtotal-discount

    #currrent total
print(f"Current total: (total += price)")
print("=== Parking Garage Calculator ===")
print(f"Price: ${price}")
print(f"Current total: {total}")
print(f"Final Total:{final_total}")
print("Thank you for parking with us!")

