print("IR FUNCTIONAL GROUP IDENTIFICATION")
print("----------------------------------")

print("1. C=O (Carbonyl)")
print("2. O-H (Hydroxyl)")
print("3. C-H (Alkane)")

peak = float(input("Enter IR peak value: "))

if peak == 1700:
    print("Functional Group: C=O (Carbonyl)")
elif 3200 <= peak <= 3600:
    print("Functional Group: O-H (Hydroxyl)")
elif 2850 <= peak <= 3000:
    print("Functional Group: C-H (Alkane)")
else:
    print("No matching functional group found")
