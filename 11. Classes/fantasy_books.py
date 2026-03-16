class Book:
  imprint = "Fantasy Tomes"

  def __init__(self):
    self.title = ''
    self.author = ''
    self.year = 0
    self.pages = 0
  
  def print_info(self):
    print(self.title, 'by', self.author, 'published by', self.imprint, 
          'in', self.year, 'with', self.pages, 'pages')
    
book_num = int(input("How many books?: "))
book_library = []

for i in range(book_num):
  new_book = Book()

  new_book.title = input()
  new_book.author = input()
  new_book.year = input()
  new_book.pages = input()

  new_book.print_info()

  book_library.append(new_book)

print(book_library)