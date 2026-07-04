a=input("Enter your gender :  ")
if a=='m' or a=='M' :
    print("hello sir how are you:")
elif a=='f' or a=='F' :
    print("hello maam how are you ")
else :
    print("invalid input..")

#data type andconversion -> bool , float , complex,str,int 
a=39.6
print(type(39.6))
print(int(a))
print(type((int(a))))
a=input("Enter a string that can be converted to integer: ") # will take only integer value because already they had taken integer 
print(int(a))
print(type(int(a)))

b=input("Enter an int value that can be converted to float: ") # will take only integer value because already they had taken integer
print(float(b))
print(type(float(b)))
print(str(a))
float_num = 3.14159
str_num = str(float_num)
print(str_num)
print(type(str_num))
z = 3 + 4j
print(str(z))  # Returns "(3+4j)"
z = 1.23456 + 7.89101j
print(f"{z:.2f}")  # Returns "1.23+7.89j"
z = 5 + 2j
custom_str = f"{z.real} + {z.imag}i" # Returns "5.0 + 2.0i"
print(custom_str)
