MENU = {
    "espresso": {
        "ingredients": {
            "water": 50,
            "coffee": 18,
        },
        "cost": 1.5,
    },
    "latte": {
        "ingredients": {
            "water": 200,
            "milk": 150,
            "coffee": 24,
        },
        "cost": 2.5,
    },
    "cappuccino": {
        "ingredients": {
            "water": 250,
            "milk": 100,
            "coffee": 24,
        },
        "cost": 3.0,
    }
}
profit=0
resources = {
    "water": 300,
    "milk": 200,
    "coffee": 100,
}

def is_sufficient(order_ingredients):
    for item in order_ingredients:
        if order_ingredients[item] > resources[item]:
            print(f"Sorry there is not enough {item}")
            return False
    return True

def process_coins():
    print("Insert Coins: ")
    total=int(input("How many Quarters?: "))*0.25
    total+=int(input("How many Dimes?: "))*0.10
    total+=int(input("How many Nickles?: "))*0.05
    total+=int(input("How many Pennies?: "))*0.01

    return total

def transection_successful(cost,user_payment):

    if cost<=user_payment:
        change=round(user_payment-cost,2)
        print(f"Here is ${change} in change.")
        global profit
        profit+=cost
        return True
    else:
        print("Sorry that's not enough money. Money refunded")
        return False
def make_coffee(drink_name,order_ingredients):
    for item in order_ingredients:
        resources[item] -= order_ingredients[item]

    print(f"Here is your {drink_name} ☕️. Enjoy!")



run_coffee_machine= True
while run_coffee_machine:
    choice=input("What would you like? (espresso/latte/cappuccino): ")

    if choice=="off":
        run_coffee_machine=False
    elif choice=="report":
        print("Report: ")
        print(f"Water: {resources['water']}ml")
        print(f"Milk: {resources['milk']}ml")
        print(f"Coffee: {resources['coffee']}g")
        print(f"Money: ${profit}")
    else:
        drink =MENU[choice]

        if is_sufficient(drink["ingredients"]):
           payment= process_coins()
           if transection_successful(drink["cost"],payment):
               make_coffee(choice,drink["ingredients"])









