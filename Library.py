#library.py

books=[]
issued_books=[]
#^ADD BOOKS
def add_books():
   name=input("Enter the books name:")
   books.append(name)
   print("books added")

# ^ SHOW BOOKS
def show_books():
   if len(books)==0:
      print("NO BOOKS AVALAIBLE")
   else:
      print("BOOKS AVALAIBLE")
      for b in books:
         print(b)


# ^ ISSUE BOOKS
def issue_books():
   name=input("enter the book name:")
   if name in books:
      books.remove(name)
      issued_books.append(name)
      print("Book issued")
   else:
      print("book not avalaible")

#RETURN BOOK

def return_books():
   name=input("enter the book name:")
   if name in issued_books:
      issued_books.remove(name)
      books.append(name)
      print("book returned")
   else:
      print("book not issued")



#MAIN BODY
def library():
    while True:
      print("\n1.Add Books")
      print("2.Show Books")
      print("3.Issue Books")
      print("4.Return Books")
      print("5.Exit")

      choice=int(input("Enter your choice:"))

      if choice==1:
         add_books()
      elif choice==2:
         show_books()
      elif choice==3:
         issue_books()
      elif choice==4:
         return_books()
      elif choice==5:
         print("thankyou")
         break
      else:
         print("invalid choice")
library()
       


