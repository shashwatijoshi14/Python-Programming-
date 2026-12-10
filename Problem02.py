marks1 = int(input ("Enter marks for subject 1: "))
marks2 = int(input ("Enter marks for subject 2: "))
marks3 = int(input ("Enter marks for subject 3: "))

#Check total percentage 

total_percentage = (100*(marks1 + marks2 + marks3))/300

if (total_percentage>=40 and marks1>=33 and marks2>=33 and marks3>=33):
    print("Your are pass: ",total_percentage)

else:
    print ("Your are fail: ",total_percentage)