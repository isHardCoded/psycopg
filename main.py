from repository import get_books

def main():
  books = get_books()

  for book in books:
    print(book)

main()
