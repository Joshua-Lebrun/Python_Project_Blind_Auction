from art import logo
print(logo)


bid_info = {}


bidding_over = False

while not bidding_over:

    name = input("What is your name? ").lower()
    bid = int(input("What is your bid? $ "))
    bid_info[name] = bid

    other_bids = input("Are there any other bidders? Type 'yes' or 'no' ").lower()
    if other_bids == "no":
        bidding_over = True
        highest_key = max(bid_info, key=bid_info.get)
        highest_value = bid_info[highest_key]
        print("\n" * 100)
        print(f"The winner is {highest_key} with a bid of ${highest_value}.")

    else:
        print("\n" * 100)

