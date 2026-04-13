# if (1==1):
#     print("this is true condition")
# elif ("test"!="hello"):
#     print("this is str compare")
# else:
#     print("this is else condition")


percentage = float(input("enter your percentage"))

if (percentage>100 or percentage<0):
    print("invalid marks")
elif percentage <= 100 and percentage>=90:
    print("A+")
elif percentage <= 90 and percentage>=80:
    print("A")
elif percentage <= 80 and percentage>=70:
    print("B+")
elif percentage <= 70 and percentage>=60:
    print("B")
elif percentage <= 60 and percentage>=50:
    print("C+")
elif percentage <= 50 and percentage>=40:
    print("C")
else:
    print("fail")