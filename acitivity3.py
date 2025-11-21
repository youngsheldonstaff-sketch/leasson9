print ("select a ride")
print("1.Car, 2.bike")


ridec =int(input("Enter  for Car and 2 for Bike")) 

if (ridec==2):
    print ("what bike")
    print ("1.scooty ")
    print("2.Scooter")
    input1= int(input("chose scooty or scooter"))
    if input1 == 1:
        print('scooty wins')
    else:
        print ("Scooter wins")

elif (ridec==1):
    print ("what type of car")
    print ("1.sedan")
    print ("2.SUV")
    input2= int(input("which car do you chose"))
    if input2 == 1:
        print ("Sedan wins")
    else:
        print ("SUV wins")    
else:
    print ("invalid input")





