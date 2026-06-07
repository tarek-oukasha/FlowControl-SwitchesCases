math = int(input("what mark did you get out of 50: "))
english = int(input("what mark did you get out of 50: "))
biology = int(input("what mark did you get out of 50: "))
chemistry = int(input("what mark did you get out of 50: "))
physics = int(input("what mark did you get out of 50: "))

percentage = ((math+english+biology+chemistry+physics)/(50*5))*100
print(percentage,"%")