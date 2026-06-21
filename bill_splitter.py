running_total = 0

num_of_friends = input("input the amount of your friend")

appetizers = input("input the price of appetizers")
main_courses = input("input the price of main courses" )
desserts = input("input the price of desserts")
drinks = input("input the price of drinks")

running_total += appetizers + main_courses + desserts + drinks
print('Total bill so far:', running_total)

tip = running_total * 0.25
print('Tip amount:', tip)

running_total += tip
print('Total with tip:', running_total)

final_bill = running_total / num_of_friends
print('Bill per person:', final_bill)

each_pays=round(final_bill,2)
print(f"Each person pays: {each_pays}")
