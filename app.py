
from multiply import do_multiplication
from calc_func import do_addition,do_subtraction 
def main():
    print('welcome to the clculator app')
    print("""
          \nselect the function
          1. add
          2. subtract
          3. Multiply
          """)
    
    user_input = input('select the function')
    
    a = int(input("Value of A"))
    b = int(input("Value of B"))
    
    if user_input == "1":
        result = do_addition(a,b)
    elif user_input == "2":
        result = do_subtraction(a,b)
    elif user_input == '3':
        result = do_multiplication(a,b) 
    
    print('result: ',result)
    
if __name__ == "main":
    main()
        