#this program create a banner that collects information about about the operator
#The department, department and workstation, and estimated system uptime
#It then collects the uptime in days and prints it out. I also made it fancy.

print("+--------------------------------------------+")
print("|    SESSION METADATA && OPERATOR BANNER     |")
print("+--------------------------------------------+")

#variables
op_name = input('Enter Operator Name: ')
dep_name = input('Enter Department Name: ')
sysID = input("Enter Workstation ID: ")
hours = int(input('Enter estimated System Uptime in Hours: '))

#calculations
days = hours / 24

#display
print("+--------------------------------------------+")
print("|            SESSION INFORMATION             |")
print("+--------------------------------------------+")

print(f"Operator Name: {op_name}")
print(f"Department Name: {dep_name}")
print(f"Workstation ID: {sysID}")
print(f"Estimated System Uptime: {hours} hours")
print(f"Estimated System Uptime: {days} days")
print("+--------------------------------------------+")

