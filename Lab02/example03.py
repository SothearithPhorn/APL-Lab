rate = 0.056
saving = 50 
years = 30

for year in range (1, years + 1):
    deposit = saving
    interest = deposit * rate 
    saving = deposit + interest
    print( year, "|", round(deposit, 2), "|", round(interest,2), "|", round(saving, 2),)