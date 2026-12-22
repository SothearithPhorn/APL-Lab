saving = 50 
annual_rate = 0.03
monthly_rate = annual_rate / 12 
total = 0

for month in range (1, 13):
    interest = total * monthly_rate
    total = total + saving + interest
    print( month, "|", saving, "|", round(interest, 2), "|", round(total,2),)