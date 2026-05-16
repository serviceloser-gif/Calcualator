import time
import os

def main():
   print("=" * 30)
   print("Simple Calculator")
   print("=" * 30)
   print("Type ( exit ) to break the loop")
   print("\n")

   while True:
       operator = input("Enter an operator (+ * - /) :")
       if operator == "exit":
           break
       try:
           num1 = int(input("Enter first number :"))
           num2 = int(input("Enter a second number :"))
       except ValueError:
           print("Enter a Valid number!")
           return


       if operator == "+":
           print("Result :", num1 + num2)
       elif operator == "*":
           print("Result :", num1 * num2)
       elif operator == "-":
           print("Result :", num1 - num2)
       elif operator == "/":
               if num2 == 0:
                   print("can't divide")
                   return
               print("Result :",num1 / num2)
       time.sleep(3)
       os.system("clear")
main()
