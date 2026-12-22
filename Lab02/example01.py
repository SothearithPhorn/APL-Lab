total_saving = 0
for month in range(1, 13):
    saving = int(input("input saving for month" + str(month ) + ": " )) 
    total_saving += saving

print("Your total saving in a year:", total_saving, "$")