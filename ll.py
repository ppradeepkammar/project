# # # # # # # # # def add_numbers(a,b):
# # # # # # # # #     return a+b
# # # # # # # # # result = add_numbers(10,5)
# # # # # # # # # print("sum",result)
# # # # # # # # # def is_even(num):
# # # # # # # # #     return num % 2 == 0
# # # # # # # # # print(is_even(66))
# # # # # # # # # # print(is_even(6))

# # # # # # # # print(is_even(5))

# # # # # # # # def greet(name="Guest"):
# # # # # # # #     print("Hello",name)

# # # # # # # # greet("pradeep") 
# # # # # # # # greet()
# # # # # # # def student_info(name, age, course):
# # # # # # #     print("Name =", name )
# # # # # # #     print("Age =",age)
# # # # # # #     print("Course =",course)

# # # # # # # student_info(age=20,name="paddu",
# # # # # # # course="hebbahavu
# # # # # # class student:
# # # # # #     x = 10 
# # # # # #     def __init__(self):
# # # # # #         print("vaini called.")
# # # # # #     def display(self):
# # # # # #         print("hello, i am shanti i love you toppen.")

# # # # # # s = student()
# # # # # # s.display()        
# # # # # class student :
# # # # #     def __init__(self, Name, Mark):
# # # # #       self.name = Name
# # # # #       self.mark= Mark

# # # # #     def display_details( self ):
# # # # #         print("Name :",self.name)
# # # # #         print("Mark :",self.mark)

# # # # # student1 = student("TCE",25)
# # # # # student2 = student("CSE",28)
    
# # # # # student1 .display_details()
# # # # # print()
# # # # # student2 .display_details()
# # # # # print() 


# # # # # class Parent:
# # # # #     def run (self):
# # # # #         print("Parent is running")


# # # # # class Child(Parent):
# # # # #     def walk (self):
# # # # #         print("child  is walkding")


# # # # # c1 =Child()
# # # # # c1.walk()
# # # # # c1.run()   
# # # # # 
# # # # # 
# # # # #  
# # # # class chikkamma:
# # # #     def money(self):
# # # #         print("chikkamma is money")


# # # # class doddamma:
# # # #     def shot (self):
# # # #         print("doddamma is giving  shot")


# # # # class Child(chikkamma,doddamma):
# # # #     def walk (self):
# # # #         print("child  is walkding")


# # # # c1 =Child()
# # # # c1.walk()
# # # # c1.money()
# # # # c1.shot() 
# # # #    
# # # class Student:
# # #     def __init__(self, name, roll_number):
# # #         self.name = name
# # #         self.roll_number = roll_number

# # #     def display_detail(self):
# # #         print("name = ", self.name) 
# # #         print("Roll_number = ", self.roll_number) 

# # # student1 = Student("pradeep","14")

# # from abc import ABC,abstractmethod

# # class Parent(ABC):
# #     @abstractmethod 
# #     def my_method(self):
# #         pass

# # class Child(Parent):
# #     def my_method(self):
# #         print("This is the implementation of the abstract method."888
              
# # # student1.display_detail()        
              
# class rectangle:
#     def area(self, width, length ):
#         return width * length 
# rect = rectangle()
# print(rect.area (5,10))
class BankAccount:
   def __init__(self, ):
    self.__balance = 0

     def deposit(self, amount ):
    self.__balance +=0

     def get_balance(self):
     return self.__balance 
account =BankAccount ()
account.deposit(100)

print(account.get_balance())