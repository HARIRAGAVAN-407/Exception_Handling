try:
    total_ticket = 200
    fan_want = int(input("How many tickets you want da? : "))

    if fan_want > total_ticket:
        raise ValueError("Sorry da, tickets full aayiduchu! Only 200 irukku")

    if fan_want <= 0:
        raise ValueError("Dei zero or negative ticket kekuriya? Sariyaa!")

    ticket_left = total_ticket - fan_want
    print(f"Super da! {fan_want} tickets booked for Jailer 🔥 {ticket_left} tickets left!")

except ValueError as ve:
    print("Problem in booking da:", ve)

except Exception as e:
    print("Something went wrong da!", e)

else:
    print("Booking successful da! Enjoy Rajini mass entry 🕶️")

finally:
    print("Thank you for booking... Theatre ready for next show da!")