print("===GROCERY COST COMPARISON TOOL===")

Bread_price= 90
Sweets_price= 10
Milk_price= 60
number_of_baskets= 5
family_memebers= 4

cost_per_person= ((Bread_price + Sweets_price + Milk_price) * number_of_baskets)/ family_memebers
print(cost_per_person)

total_items= int(input("Enter total items:"))
people= int(input("Enter number of people:"))
remainder= total_items % people

if remainder== 0:
    print("The items divide equally")
else:
    print("The items do not divide equally")
    print("Items leftover:", remainder)    

weekly_average= 585
storea_average= 470
storeb_average= 520.5
storec_average= 390

if weekly_average < storea_average and weekly_average < storeb_average and weekly_average  < storec_average:
    print("Verdict= Cheaper than all three stores")
elif weekly_average > storea_average and weekly_average > storeb_average  and weekly_average > storec_average:
    print("Verdict= More expensive than all three stores")
else:
   print(" Verdict= Somewhere inbetween the three stores")

        