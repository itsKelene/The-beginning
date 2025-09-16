import math

#height in feet is variable hif
hif= 30/12

#diameter in feet is variable dif     
dif=8/12

#radius is variable rad
rad= dif/2

#surface area is varible sa
sa= math.pi * (rad) * (math.sqrt(rad ** 2 + (hif ** 2)))

redCost= sa*.10

blueCost= sa* .15

greenCost= sa* .18

print(f"The Surface area is", round(sa,3), "square feet")
print( "The painting cost for:")
print(f"\t Red is {round(redCost,3)} dollars")
print(f"\t Blue is {round(blueCost,3)} dollars")
print(f"\t Green is {round(greenCost,4)} dollars")


