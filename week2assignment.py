course1=input("first course title: ")
fee1=float(input("Enrolment fee: "))
course2=input("second course title: ")
fee2=float(input("Enrolment fee: "))
course3=input("third course title: ")
fee3=float(input("Enrolment fee: "))
answer=(input("do you have a active subscribtion (yes/no): "))
has_subscription=(answer=="yes")
subtotal=True
subtotal=fee1+fee2+fee3
discount_applies = subtotal > 100
discount = discount_applies * subtotal * 0.18
after_discount = subtotal - discount
fee_applies=True
fee_applies = not has_subscription
fee = fee_applies * after_discount * 0.07
total = after_discount + fee
print("\n------- ORDER CONFIRMATION -----")
print(f"{course1}: ${fee1:.2f}")
print(f"{course2}: ${fee2:.2f}")
print(f"{course3}: ${fee3:.2f}")
print("--------------------------------")
print(f"\nSubtotal: ${subtotal:.2f}")
print(f"Bundle Discount (18%): -${discount:.2f}")
print(f"Price After Discount: ${after_discount:.2f}")
print(f"Processing Fee (7%): +${fee:.2f}")
print("--------------------------------")
print(f"\nTOTAL AMOUNT: ${total:.2f}")
print("--------------------------------")
print("Discount_applied : True")
print("Fee_applied      : True")
print("--------------------------------")