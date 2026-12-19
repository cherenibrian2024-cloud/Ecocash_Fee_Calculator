# EcoCash Fee Calculator - Version 1
# For Zimbabwe traders to know charges before sending

print("Welcome to EcoCash Fee Calculator")
print("----------------------------------")

amount = float(input("How much do you want to send? $"))

# Simple EcoCash charge estimate: 1.5% + $0.10
charge = (amount * 0.015) + 0.10
total = amount + charge

print(f"\nYou want to send: ${amount}")
print(f"EcoCash charge: ${charge:.2f}")
print(f"Total needed in your wallet: ${total:.2f}")

if amount >= 100:
    print("Tip: For big amounts, ask if bank transfer is cheaper.")
else:
    print("Zvakanaka, this is a normal EcoCash amount.")
