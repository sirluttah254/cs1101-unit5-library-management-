borrowed_books = [23, 19, 31, 27, 22, 30, 25]
print("Original weekly statistics:", borrowed_books)

# Week 2 is index 1; week 5 is index 4 -> slice [1:5] gives weeks 2, 3, 4, 5
weeks_2_to_5 = borrowed_books[1:5]
print("Sliced (Week 2 to Week 5):", weeks_2_to_5)

# Replace week 1 (index 0) with 20
borrowed_books[0] = 20
print("Updated weekly statistics:", borrowed_books)
