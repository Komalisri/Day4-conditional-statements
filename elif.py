amount=int(input("Enter the amount:"))
if amount>50000:
    print(f"Go to Investments")
elif amount>20000:
    print(f"Go for the trip")
elif amount>10000:
    print(f"Go for the clubbings")
elif amount>5000:
    print(f"Go for cafe/res")
elif amount>1000:
    print(f"Go for the shopping")
elif amount>500:
    print(f"Go for the movie")
elif amount>100:
    print(f"Go to hotstar subscription")
elif 20<amount<99:
    print(f"Go to street food")
else:
    print(f"better to sleep")
