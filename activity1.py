medcause = input("Do you have a medical cause Yes=Y, No=N")
attendence= int(input("Please enter the students attendence"))


if medcause == "Y":
    print ("you are allowed")
else:
    if attendence > 75:
     print ("allowed")

    else: 
        print ("not allowed")