app_name = "library"
version = "0.1"
is_active = True
book_count = 0
library = []
print(f"Library app '{app_name}' version{version} is active: {is_actibe}" )

def create_book(title, author, year, genre="Unknown"):
   
    book={
           "title":title,
           "author":author, 
           "year":year,
           "is_read":is_read, 
           "genre":genre 
           }
    return book
    
def is_classic(book:dict):
    if book["year"]<1950:
        return True
    return False
book1 = create_book("kelile ve dimna","bilinmir",1949)
print(is_classic(book1))
book1=create_book()

def book_era(book:dict):
    if book['year']>=2000:
        return "new"
    elif book['year']>=1950:
        return "middle"
    else:
        return "classic"
    
def add_books(book, library)->None:
    library.append(book)
    print(f"{book['title']} {len(library)}")
def remove_book(title:str):
    not_found=False
    for book in library:
        if book['title'] == title:
            library.remove(which_book)
            print(f'book with title {title} is removed')
            return
    print(f'book with title {title} not found')

add_book(create_book("Əli və Nino", "Qurban Səid", 1937, "Roman"))
add_book(create_book("1984", "George Orwell", 1949, "Distopiya"))
add_book(create_book("Sapiens", "Yuval Noah Harari", 2011, "Tarix"))

book_id = ("ISBN-001", "Əli və Nino")
print(f"ID tuple: {book_id}")

def get_all_genres():
    genres=set()
    for i in library:
        genres.add(i["genres"]) 
    return genres

my_genres = {"Roman", "Tarix", "Fantastika"}
friend_genres = {"Roman", "Detektiv", "Fantastika"}
print("Ortaq:", my_genres & friend_genres)
print("Birləşmə:", my_genres | friend_genres)
print("Fərq:", my_genres - friend_genres)

classic_books=[book["title"] for book in library if book["year"]<1950]
print(f'these are classic books: {classic_books}')

authors = [book["author"] for book in library]
print(f'these are authors: {authors}')

year_2000 = [book["year"] for book in library if book["year"]>2000]
print(f'these are books after 2000 {year_2000}')

class book:
    def __init__( self,title, author, year, genre="Unknown"):
        self.title= title
        self.author = author
        self.year = year
        self.genre = genre
        self.is_read = False

        def mark_as_read(self):
            self.is_read = True
            prin(f"book '{self.title}' marked as read.")
        
        def display_info(self):
            if self.is_read:
                read_status = "read"
            else:
                read_status="not read"
            
class Library:
    def __init__(self):
        self.books = []
    
    def add_book(self, book):
        self.books.append(book)
        print(f"book '{book.title}' added to Library. Total books:{len(self.books)}")

    def show_all_books(self):
        for book in self.books:
            print(f"{book.title} by {book.author} ({book.year}) -Genre:{book.genre} ")
app_name = "library"
version = "0.1"
is_active = True
book_count = 0
library = []

print(f"Library app '{app_name}' version {version} is active: {is_active}")


def create_book(title, author, year, genre="Unknown"):
    book = {
        "title": title,
        "author": author,
        "year": year,
        "is_read": False,
        "genre": genre
    }
    return book


def is_classic(book: dict):
    return book["year"] < 1950


def book_era(book: dict):
    if book["year"] >= 2000:
        return "new"
    elif book["year"] >= 1950:
        return "middle"
    else:
        return "classic"


def add_book(book, library_list) -> None:
    library_list.append(book)
    print(f"{book['title']} added. Total books: {len(library_list)}")


def remove_book(title: str, library_list):
    for book in library_list:
        if book["title"] == title:
            library_list.remove(book)
            print(f"Book with title '{title}' is removed")
            return
    print(f"Book with title '{title}' not found")


def get_all_genres(library_list):
    genres = set()
    for item in library_list:
        genres.add(item["genre"])
    return genres


book1 = create_book("Kelile ve Dimna", "Bilinmir", 1949)
print(is_classic(book1))
print(book_era(book1))

add_book(create_book("Əli və Nino", "Qurban Səid", 1937, "Roman"), library)
add_book(create_book("1984", "George Orwell", 1949, "Distopiya"), library)
add_book(create_book("Sapiens", "Yuval Noah Harari", 2011, "Tarix"), library)

book_id = ("ISBN-001", "Əli və Nino")
print(f"ID tuple: {book_id}")

print("Genres:", get_all_genres(library))

my_genres = {"Roman", "Tarix", "Fantastika"}
friend_genres = {"Roman", "Detektiv", "Fantastika"}
print("Ortaq:", my_genres & friend_genres)
print("Birləşmə:", my_genres | friend_genres)
print("Fərq:", my_genres - friend_genres)

classic_books = [book["title"] for book in library if book["year"] < 1950]
print(f"These are classic books: {classic_books}")

authors = [book["author"] for book in library]
print(f"These are authors: {authors}")

year_2000 = [book["year"] for book in library if book["year"] > 2000]
print(f"These are books after 2000: {year_2000}")


class Book:
    def __init__(self, title, author, year, genre="Unknown"):
        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.is_read = False

    def mark_as_read(self):
        self.is_read = True
        print(f"Book '{self.title}' marked as read.")

    def display_info(self):
        read_status = "read" if self.is_read else "not read"
        print(f"{self.title} by {self.author} ({self.year}) - Genre: {self.genre} - {read_status}")


class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print(f"Book '{book.title}' added to library. Total books: {len(self.books)}")

    def show_all_books(self):
        if not self.books:
            print("Library is empty.")
            return

        for book in self.books:
            print(f"{book.title} by {book.author} ({book.year}) - Genre: {book.genre}")


book_obj1 = Book("The Little Prince", "Antoine de Saint-Exupéry", 1943, "Fiction")
book_obj2 = Book("Atomic Habits", "James Clear", 2018, "Self-help")

book_obj1.display_info()
book_obj1.mark_as_read()
book_obj1.display_info()

my_library = Library()
my_library.add_book(book_obj1)
my_library.add_book(book_obj2)
my_library.show_all_books()
