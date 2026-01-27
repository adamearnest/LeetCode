# This is a sample Python script.

# Press ⌃R to execute it or replace it with your code.
# Press Double ⇧ to search everywhere for classes, files, tool windows, actions, and settings.


def hello():
     name = input("Hello! What is your name? ")
     for i in range(len(name)):
       print(name[i])



# hello()



def fizzbuzz():
    number = int(input("Please Enter a number: "))
    print("Numbers Divisible by 3 will show as Fizz and numbers divisible by 5 will show as Buzz and numbers divisible by both will show as FizzBuzz. ")

    for i in range(0,number,):
        if number %3== 0 and number % 5 == 0:
            print("FizzBuzz")
            number = number - 1

        elif number %3 == 0:
            print("Fizz")
            number = number - 1

        elif number %5 == 0:
            print("Buzz")
            number = number - 1
        else:
            print(number)
            number = number - 1

# fizzbuzz()


#Leet code problem to merge 2 lists
#Leet codes definition of 2 linked lists 
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


#
class Solution:
    #example of list 1 and list 2
    list1 = [1,2,4]
    list2 = [2,5,6]
    def mergeTwoLists(self, list1, list2):
        #create a dummy node to avoid edge cases of inseting into an empty list
        dummy = ListNode()
        # create a variable to compare the last entry to the next node in the list
        tail = dummy

        #Set up loops to compare lists
        while list1 and list2:
            #compare the first value form each list, if the value from the first list is greater than the second list 
            if list1.val < list2.val:
                #insert the value into the end spot of the list and iterate to the next value 
                tail.next = list1
                list1 = list1.next
            else:
                #else if the value in the second list is bigger then insert the value of the second list into the list and iterate to the next value 
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        #handle the condition if one of the lists becomes empty insert the remainder of the other list into the new list 
        if list1:
            tail.next = list1
        else:
            tail.next = list2

        return dummy.next 
