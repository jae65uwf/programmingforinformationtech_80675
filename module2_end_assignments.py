"""
These are the the projects at the end of chapter 2.
"""

#1. The tax calculator program of the case study outputs a floating-point number that 
#might show more than two digits of precision. 
#Use the round function to modify the program to display at most two 
#digits of precision in the output number.

tax_rate = 0.20
standardDeduction = 10000.0 
dependentDeduction = 3000.0 
grossIncome = float(input("Enter the gross income: "))
numDependents = int(input("Enter the number of dependents: "))

taxableIncome = grossIncome - standardDeduction - dependentDeduction * numDependents
incomeTax = taxableIncome * tax_rate
exactTax = round(incomeTax, 2)

print(f'The income tax is ${str(exactTax)}')

#2. You can calculate the surface area of a cube if you know the length of an edge. Write a program that 
#takes the length of an edge (an integer) as input and prints the cube’s surface area as output.

length = int(input('How long is the cube? '))

area = length ** 2

print(f'The area of the cube is {area} square foot.')

#3. Five Star Retro Video rents VHS tapes and DVDs to the same connoisseurs who like to buy 
# LP record albums. The store rents new videos for $3.00 a night, and oldies for $2.00 a night. 
# Write a program that the clerks at Five Star Retro Video can use to calculate the total charge for 
# a customer’s video rentals. The program should prompt the user for the number of each type of video 
# and output the total cost.

videos = 3.00
oldies = 2.00

amtVideos = int(input('How many videos are you renting? '))
amtOldies = int(input('How many oldies are you renting? '))

subTotal = (amtVideos * videos) + (amtOldies + oldies)
salesTax = 0.08 * subTotal
saleTotal = subTotal + salesTax

print(f'You owe ${saleTotal}')

#4. Write a program that takes the radius of a sphere (a floating-point number) 
# as input and then outputs the sphere’s diameter, circumference, surface area, and volume.

print('You have a sphere.')

r = float(input('What is the radius? '))

d = 2 ** r
c = 2 * 3.14 * r 
a = 4 * 3.14 * d
v = (4/3) * 3.14 * (r ** 3)

print(f'The radius of the sphere is {r}. This makes the diameter {d}, the circumference {c}, the surface area {a}, and the volume {v}')

#5. An object’s momentum is its mass multiplied by its velocity. 
# Write a program that accepts an object’s mass (in kilograms) and velocity (in meters per second) 
# as inputs and then outputs its momentum.

pound = float(input('How much do you weight? (in pounds) '))
speed = float(input('How fast is the car going? (in mph) '))

kilo = pound / 2.205
velocity = speed / 2.237

momentum = kilo * velocity

print(f'Your velocity as you were traveling was {round(momentum, 2)}')


#6. The kinetic energy of a moving object is given by the formula KE 5 ) 
#( where m is the object’s mass and v is its velocity. Modify the program you created in 
#Project 5 so that it prints the object’s kinetic energy as well as its momentum.

pound = float(input('How much do you weight? (in pounds) '))
speed = float(input('How fast is the car going? (in mph) '))

kilo = pound / 2.205
velocity = speed / 2.237

momentum = kilo * velocity
ke = (1/2) * kilo * velocity

print(f'Your velocity as you were traveling was {round(momentum, 2)}')
print(f'And if you wanted to know what your kinetic energy what, it is {round(ke, 2)}')

#7. Write a program that calculates and prints the number of minutes in a year.

hoursDay = 24
hoursWeek = hoursDay * 7
hoursMonth = hoursWeek * 4 
hoursYear = hoursMonth * 12
minutesYear = hoursYear * 60

print(f'There are {minutesYear} minutes in a year if you go by the calender being 4 weeks a month.')

#8. Light travels at 3*108 meters per second. A light-year is the distance a light beam 
#travels in one year. Write a program that calculates and displays the value of a light-year.

#8. Light travels at 3*108 meters per second. A light-year is the distance a light beam 
#travels in one year. Write a program that calculates and displays the value of a light-year.
hoursDay = 24
hoursWeek = hoursDay * 7
hoursMonth = hoursWeek * 4 
hoursYear = hoursMonth * 12
minutesYear = hoursYear * 60
secondsYear = minutesYear * 60
speedLight = (3 * (10**8)) * secondsYear

print(f'There are {minutesYear} minutes in a year if you go by the calender being 4 weeks a month.')
print(f'With that said, light travels the length of {round(speedLight)} in a year.')

#9. Write a program that takes as input a number of kilometers and prints the corresponding 
# number of nautical miles. Use the following approximations: 
#    • A kilometer represents 1/10,000 of the distance between the North Pole and the equator. 
#    • There are 90 degrees, containing 60 minutes of arc each, between the North Pole and the equator. 
#    • A nautical mile is 1 minute of an arc.

kilometers = int(input('How many kilometers did you travel? '))

minutesArc = 90 * 60
kilometersPerNauticalMile = 10000 / minutesArc

nautMiles = kilometers / kilometersPerNauticalMile

print(f'You traveled {nautMiles} nautical miles.')

#10. An employee’s total weekly pay equals the hourly wage multiplied by the total number 
# of regular hours plus any overtime pay. Overtime pay equals the total overtime hours multiplied 
# by 1.5 times the hourly wage. Write a program that takes as inputs the hourly wage, total regular 
# hours, and total overtime hours and displays an employee’s total weekly pay.

hourlyWage = float(input('What is your hourly wage? '))
regularHours = float(input('How many regular hours did you work? '))
overtimeHours = float(input('How many overtime hours did you work? '))

overtimePay = overtimeHours * (1.5 * hourlyWage)
totalWeekly = (hourlyWage * regularHours) + overtimePay

print(f'You should be paid grossly ${round(totalWeekly, 2)}.')
