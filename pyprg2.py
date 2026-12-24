capacity=10
array=[None]*10
original_array=[None]*10
size=0
count=0
swap=0


class SortSearch:

  def bubble_sort(self):
     global count, swap
     count=0
     swap=0

     for i in range(size):
         array[i]=original_array[i]

     for i in range(size):
         for j in range(size-i-1):
             count+=1

             if array[j]>array[j+1]:
                 temp=array[j]
                 array[j]=array[j+1]
                 array[j+1]=temp
                 swap+=1

     print("Sorted Array: ")
     for i in range(size):
          print(array[i], end=" ")

     print("\n Comparisons: ", count)
     print("Swap: ", swap)

  def selection_sort(self):
      global count, swap
      count=0
      swap=0

      for i in range(size):
         array[i]=original_array[i]


      for i in range(size):
          min_index=i

          for j in range(i+1,size):
              count+=1

              if array[j]<array[min_index]:
                 min_index=j

          if min_index!=i:
             temp=array[i]
             array[i]=array[min_index]
             array[min_index]=temp
             swap+=1

      print("Sorted Array: ")
      for i in range(size):
          print(array[i], end=" ")

      print("\n Comparisons: ", count)
      print("Swap: ", swap)


  def binary_search(self,low,high,value):
      global count

      if low>high:
         return -1

      mid=(low+high)//2
      count+=1

      if array[mid]==value:
         return mid

      elif array[mid]>value:
         return self.binary_search(low,mid-1,value)

      else:
         return self.binary_search(mid+1,high,value)


#Main Program

obj=SortSearch()

n=int(input("Enter number of elements: "))

if n<=0 or n>capacity:
   print("Invalid Size")

else:
   for i in range(n):
       array[i]=int(input("Enter element: "))
       original_array[i]=array[i]

   size=n

while True:
   print("\n----MENU----")
   print("1. Bubble Sort")
   print("2. Selection Sort")
   print("3. Binary Search")
   print("4. Exit")

   choice=int(input("Enter your choice: "))

   if choice == 1:
     obj.bubble_sort()

   elif choice == 2:
      obj.selection_sort()

   elif choice == 3:
      for i in range(n):
        for j in range(n-i-1):
           if array[j]>array[j+1]:
              temp=array[j]
              array[j]=array[j+1]
              array[j+1]=temp

      value=int(input("Enter element to search: "))
      count=0

      result=obj.binary_search(0,size-1,value)

      if result == -1:
         print("Element not found")
      else:
         print("Element found at index: ", result+1)

      print("Comparisons: ", count)

   elif choice == 4:
      print("Exiting Program")
      break

   else:
      print("Please enter a valid choice!")
