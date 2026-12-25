books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Initial books:", books)

books.append("To Kill a Mockingbird")
books.append("The Great Gatsby")
print("After append():", books)

books.remove("Moby Dick")
print("After remove('Moby Dick'):", books)

books.sort()
print("Sorted books:", books)
