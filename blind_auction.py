import auction_art 
print(auction_art.art_logo)
dict={}
while True:
    n=input("Enter your name:")
    p=int(input("Enter your bid price: ₹"))
    dict[n]=p
    ch=input("Are there any other bidders? y/n?")
    if ch in "yY":
        print("\n"*100)
    elif ch in "nN":
        bid=0
        name=""
        for i in dict:
            if dict[i]>bid:
                bid=dict[i]
                name= i
            else:
                continue
        break
print(f"The highest bidder is {name} with {bid} bid")
