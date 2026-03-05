# # # # class grandparent:
# # # #     def money(self):
# # # #         print("grandparent is money")


# # # # class parent(grandparent):
# # # #     def shot (self):
# # # #         print("parent is giving  shot")


# # # # class Child(parent):
# # # #     def walk (self):
# # # #         print("child  is walkding")


# # # # c1 =Child()
# # # # c1.walk()
# # # # c1.money()
# # # # c1.shot()    

# # # # class Parent:
# # # #     def money(self):
# # # #         print("parent is money")


# # # # class boy(Parent):
# # # #     def love(self):
# # # #         print("boy is giving  love")


# # # # class girl(Parent):
# # # #     def beauty (self):
# # # #         print("girl  is having beauty ")


# # # # c1 = boy()
# # # # c1.money()
# # # # c1.love()

# # # # d1 = girl()
# # # # d1.money()
# # # # d1.beauty()    

# # # class Parent:
# # #     def money(self):
# # #         print("parent is money")


# # # class boy(Parent):
# # #     def love(self):
# # #         print("boy is giving  love")


# # # class girl(Parent):0
# # #     def beauty (self):
# # #         print("girl  is having beauty ")
# # # class child(girl):
# # #     def beauty (self):
# # #         print("child is running  ")



# # # c1 = boy()
# # # c1.run()
# # # c1.beauty
# # # d1 = money()

# # class Parent:
# #     def money(self):
# #         print("Parent have money ")


# # class girl(Parent):
# #     def beauty (self):
# #         print("girl  is having beauty ")

# # c1= girl()
# # c1.beauty()
    
# class Parent:
#     def sum(self):
#         print("summing")

#     def sum(self,a,b) :
#         print("summing with the two parameter ",a + b)  

#     def sum(self,a,b,c) :
#         print("summing with the two parameter ",a + b + c)       
# P=Parent()
# P.sum()        
# P.sum(1,2)
# P.sum(1,2,3)
class Parent:
    def sum(self):
        print("Summiing")
class Child(Parent) :
    def sum(self):
        print("summing in child class")  
c = Child() 
c.sum()     