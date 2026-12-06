#pseudocode

#1. Ask the user to enter the bill amount.

#2. Ask the user to enter the tip percentage.

#3. Ask the user to enter the number of people sharing the bill.

#4. Calculate the tip:
   #TIP = BILL × TIP_PERCENTAGE / 100

#5. Calculate the total bill:
   #TOTAL = BILL + TIP

#6. Check if the number of people is greater than zero.

 #  IF PEOPLE > 0:
    #   Calculate each person's payment:
    #   EACH = TOTAL / PEOPLE

      # Display the tip amount.
       #Display the total bill.
     #  Display each person's payment.

#   ELSE:
    #   Display "Error: Number of people must
    #   be greater than zero."

#7. Check the tip percentage.

   #IF TIP_PERCENTAGE < 5:
     #  Display "That is a small tip."

#   ELSE IF TIP_PERCENTAGE <= 15:
   #    Display "That is a normal tip."

#   ELSE:
    #   Display "That is a generous tip."


          
                    
     
# Python code

bill = float(input("Bill amount: "))
tip_percent = float(input("Tip percentage (i.e 10): "))
people = int(input("Number of people: "))



tip = bill * (tip_percent / 100)
total = bill + tip



print(f"Tip: {round(tip, 2)}")
print(f"Total: {round(total, 2)}")



if people > 0:
    each = total / people
    print(f"Each person pays: {round(each, 2)}")
else:
    print("Error: Number of people must be greater than zero.")



if tip_percent < 5:
    print("That is a small tip.")
elif tip_percent <= 15:
    print("That is a normal tip.")
else:
    print("That is a generous tip!")
            