capacity = 10
array = [None]*10
size = 0

class ArrayADT:

  def insert_pos(self,pos,value):
       global size

       if size == capacity:
          print("Array is full")
          return

       for i in range(size,pos-1,-1):
           array[i]=array[i-1]

       array[pos-1]=value
       size=size+1

       print("Element inserted successfully")


  def delete_pos(self,pos):
       global size

       if size == 0:
          print("Array is empty")
          return

       if pos<1 or pos>size:
          print("Invalid position")
          return 

       for i in range(pos-1,size-1):
           array[i]=array[i+1]

       size=size-1
       print("Element deleted successfully")


  def traverse(self):
     if size == 0:
        print("Array is empty")
        return

     print("Array elements:")
     for i in range(size):
         print(array[i], end=" ")
     print()


  def update(self,pos,value):
     if pos<1 or pos>size:
        print("Invalid position")
        return

     array[pos-1]=value
     print("Element updated successfully")


  def linear_search(self,value):
     for i in range(size):
        if array[i] == value:
           return i

     return -1


  def binary_search(self,value):
       low=0
       high=size-1

       while low<=high:
           mid=(low+high)//2

           if array[mid] == value:
              return mid

           elif array[mid]>value:
              high=mid-1

           else:
              low=mid+1

       return -1

obj=ArrayADT()

while True:
   print("\n----MENU----")
   print("1. Insert")
   print("2. Delete")
   print("3. Traverse")
   print("4. Update")
   print("5. Linear Search")
   print("6. Binary Search")
   print("7. Exit")

   choice=int(input("Enter your choice: "))

   if choice == 1:
      pos=int(input("Enter the position: "))
      value=int(input("Enter value: "))
      obj.insert_pos(pos,value)

   elif choice == 2:
      pos=int(input("Enter position to delete: "))
      obj.delete_pos(pos)

   elif choice == 3:
      obj.traverse()

   elif choice == 4:
      pos=int(input("Enter position: "))
      value=int(input("Enter new value: "))
      obj.update(pos,value)

   elif choice == 5:
     value=int(input("Enter value to search: "))
     result=obj.linear_search(value)

     if result == -1:
        print("Element not found")
     else:
        print("Element found at position ", result+1)

   elif choice == 6:
     value=int(input("Enter value to search: "))

     for i in range(size-1):
         if array[i]>array[i+1]:
            print("Array must be in ascending order")
            break
     else:
        result=obj.binary_search(value)

        if result == -1:
            print("Element not found")
        else:
            print("Element found at position ", result+1)

   elif choice == 7:
      print("Exiting program")
      break

   else:
     print("Please enter a valid choice!")

