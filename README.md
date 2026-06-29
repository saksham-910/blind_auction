```markdown
# Blind Auction 🎯

A simple Python program that simulates a **blind auction**, where multiple bidders can enter their names and bids.  
At the end of the auction, the program determines and displays the highest bidder.

---

## 📖 Overview
This project is part of the **100 Days of Code: The Complete Python Pro Bootcamp**.  
It demonstrates how to use dictionaries, loops, and conditional logic in Python to build a practical application.

---

## ⚙️ Features
- Collects bids from multiple participants.
- Clears the screen between bidders to keep bids hidden.
- Determines the highest bidder and announces the winner.
- Uses a dictionary to store bidder names and their bid amounts.

---

## 🚀 Usage
Run the program in your terminal or IDE:

```bash
blind_auction.py
```

You’ll be prompted to:
1. Enter your name.
2. Enter your bid amount (₹).
3. Indicate whether there are more bidders (`y/n`).

The program will continue until no more bidders remain, then announce the winner.

---

## 🛠️ Example Run
```
Enter your name: Alice
Enter your bid price: ₹500
Are there any other bidders? y/n? y

Enter your name: Bob
Enter your bid price: ₹700
Are there any other bidders? y/n? n

The highest bidder is Bob with 700 bid
```

---

## 📂 Project Structure
```
Blind Auction/
│
├── blind_auction.py        # Auction program logic
├── auction_art.py # ASCII logo art
└── README.md      # Documentation
```

---

## 📝 Notes
- Bids are stored in a dictionary with names as keys and bid amounts as values.
- The program uses `print("\n"*100)` to simulate clearing the screen between bidders.
- Currency is displayed in ₹ (Indian Rupees), but can be adapted easily.

---
