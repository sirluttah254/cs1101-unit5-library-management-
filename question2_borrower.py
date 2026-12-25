borrower = ("John Doe", "B1023", "2025-10-15")
print("Borrower tuple:", borrower)

try:
    borrower[0] = "Jane Doe"
except TypeError as exc:
    print("Modification error (TypeError):", exc)

print("Number of fields:", len(borrower))
for index, field in enumerate(borrower, start=1):
    print(f"Field {index}: {field}")
