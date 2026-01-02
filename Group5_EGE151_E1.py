
menu = { #dictionary
  'Drinks': [ #category
      {'code': 'CD10', 'item': 'Neo’s Green Tea', 'price': 3.00},
      {'code': 'M13', 'item': 'Melo Chocolate Malt Drink', 'price': 2.85},
      {'code': 'V76', 'item': 'Very-Fair Full Cream Milk', 'price': 3.50},
      {'code': 'N14', 'item': 'Nirigold UHT Milk', 'price': 4.15}
  ],
  'Beer': [ #category
      {'code': 'L11', 'item': 'Lion (24 x 320 ml)', 'price': 52.0},
      {'code': 'P21', 'item': 'Panda (24 x 320 ml)', 'price': 78.0},
      {'code': 'A54', 'item': 'Axe (24 x 320 ml)', 'price': 58.0},
      {'code': 'H91', 'item': 'Henekan (24 x 320 ml)', 'price': 68.0}
  ],
  'Frozen': [ #category
      {'code': 'E11', 'item': 'Edker Ristorante Pizza 355g', 'price': 6.95},
      {'code': 'F43', 'item': 'Fazzler Frozen Soup 500g', 'price': 5.15},
      {'code': 'CP31', 'item': 'CP Frozen Ready Meal 250g', 'price': 4.12},
      {'code': 'D72', 'item': 'Duitoni Cheese 270g', 'price': 5.60}
  ],
  'Household': [ #category
      {'code': 'FP76', 'item': 'FP Facial Tissues', 'price': 9.50},
      {'code': 'FP32', 'item': 'FP Premium Kitchen Towel', 'price': 5.85},
      {'code': 'K22', 'item': 'Klinex Toilet Tissue Rolls', 'price': 7.50},
      {'code': 'D14', 'item': 'Danny Softener', 'price': 9.85}
  ],
  'Snacks': [ #category
      {'code': 'SS93', 'item': 'Singshort Seaweed', 'price': 3.10},
      {'code': 'MC14', 'item': 'Mei Crab Cracker', 'price': 2.05},
      {'code': 'R35', 'item': 'Reo Pokemon Cookie', 'price': 4.80},
      {'code': 'HS11', 'item': 'Huat Seng Crackers', 'price': 3.55}
  ]
}

# Discount percentage
discounts = {
  'Seniors': 0.10,
  'Members': 0.08,
  'NS Men': 0.05
}

# Display menu by category
def display_menu(): #display the menu with categories
  print("Categories:")
  for category in menu:
      print(category)
  print()

# Choose category
def choose_category():
  while True:
      display_menu() #display menu user defined function
      category = input("Choose a category (Drinks, Beer, Frozen, Household, Snacks) or back to go back to main menu: ").strip().capitalize() #users chose the catrgory
      if category in menu: #if the category is in the menu
          return category #print the items in the category
      elif category.lower() == "back":
          main_menu()
      else:
          print("Invalid category. Please choose from the listed categories.\n")

# Display the items in category with a reciept like-style
def display_items(category):
  print(f"\nItems available in {category}:") #most of it is for aesthetic with f string printing
  print("Item Code | Item Name                      | Price")
  print("---------------------------------------------------")
  for item in menu[category]:
      print(f"{item['code']} | {item['item']:30} | ${item['price']:.2f}")
  print()

# chosing items to put into the cart
def select_items(category, shopping_cart):
  while True:
      display_items(category) #show the items in the category
      item_code = input("Enter item code to add to cart (or 'done' to finish, 'back' to go to categories): ").strip().upper()

      if item_code == 'DONE': #go back to chosing remove cart, add cart or checkout
          break
      elif item_code == 'BACK': #go back to chosing categories
          return 'back'

      for item in menu[category]: #if the item is in the chosen category
          if item['code'] == item_code: #which item is allocated to item code
              while True:
                  try:
                      quantity = int(input(f"Enter quantity for {item['item']}: ")) #how many items
                      if quantity <= 0:
                          raise ValueError #error
                      break
                  except ValueError:
                      print("This is invalid.\n")
              shopping_cart.append({'code': item_code, 'item': item['item'], 'price': item['price'], 'quantity': quantity}) #append to the shopping cart
              break
      else:
          print("Invalid item code. Please try again.\n")

# displaying the cart
def view_cart(shopping_cart):
    if not shopping_cart: #no items in shopping cart
        print("\nYour cart is empty.")
    else:
        print("Item Code | Item Name                      | Quantity | Price")
        print("-------------------------------------------------------------")
        total_amount = 0
        for item in shopping_cart:
            item_total = item['price'] * item['quantity']
            total_amount += item_total
            print(f"{item['code']} | {item['item']:30} | {item['quantity']:8} | ${item_total:.2f}")
        print("-------------------------------------------------------------")
        print(f"Total Amount: ${total_amount:.2f}\n")


# Remove items from cart
def remove_items(shopping_cart):
    while True:
        view_cart(shopping_cart) #viewing items in the shopping cart
        if not shopping_cart: #nothing in the shopping cart
            break

        item_code = input("Enter item code to remove from cart (or 'done' to finish): ").strip().upper() #chose which item

        if item_code == 'DONE': #go back to remove, add, checkout items
            break

        for item in shopping_cart: #if the item (code) is in the shopping cart
            if item['code'] == item_code: #if the code has an allocated item
                while True:
                    quantity_input = input(
                        f"Enter quantity to remove for {item['item']} (max {item['quantity']}): ").strip() #chose to reduce how many items
                    try:
                        quantity = float(quantity_input) #chose the amount to remove
                        if quantity > 0:
                            break #continue on the code
                        else:
                            print("Please enter a positive number.\n")  #number given is not positivec
                    except ValueError:
                        print("Invalid input. Please enter a number.\n") #input given is not a number/float

                quantity = int(quantity)  # ensure quantity is an integer
                if quantity >= item['quantity']: #if the quantity removed is more than items in the cart
                    shopping_cart.remove(item) #removec ALL the items
                else:
                    item['quantity'] -= quantity #if not just minus how many asked
                break
        else:
            print("Invalid item code. Please try again.\n") #wrong item code

# Calculate total
def calculate_total(shopping_cart): #calculating the price of shopping cart
    subtotal = sum(item['price'] * item['quantity'] for item in shopping_cart) #math module
    return subtotal

# Apply discount
def apply_discount(subtotal, discount_type):
    if discount_type in discounts: #if discount is the 3 of the ones given
        discount_rate = discounts[discount_type] #given the rate wanted
        discount_amount = subtotal * discount_rate #calculations
        return discount_amount #return the amount of discoun done
    else:
        return 0 #if input is nothing or wrong, dont give any discount

# Generate bill
def generate_bill(shopping_cart, subtotal, discount_amount, deli_method):
    gst_rate = 0.07  # 7% GST
    gst_amount = subtotal * gst_rate
    total_amount = subtotal - discount_amount + gst_amount #calculated total amount


    if total_amount < 50:
        delivery_fee = 20
        total_amount += delivery_fee


    else:
        delivery_fee = 0


    print("\n===== Bill Statement =====")  # for aesthetics wise
    print("Item           | Quantity | Price   ")
    print("-----------------------------------")
    for item in shopping_cart:
        print(f"{item['item']:15} | {item['quantity']:8} | ${item['price'] * item['quantity']:.2f}")

    print("-----------------------------------")
    print(f"Subtotal: ${subtotal:.2f}")
    print(f"Discount: ${discount_amount:.2f}")
    print(f"GST (7%): ${gst_amount:.2f}")
    if deli_method == 'delivery':
        print(f'Delivery fee: ${delivery_fee}')
        print(f"Total Payable: ${total_amount:.2f}")
        print("==========================\n")
    else:
        print(f"Total Payable: ${total_amount:.2f}")
        print("==========================\n")



def delivery_time():
    date = input('Please enter date of delivery (dd/mm/yyyy): ')
    print("\nSelect Delivery Timing:")
    print("1. 10 AM - 12 PM")
    print("2. 1 PM - 3 PM")
    print("3. 4 PM - 6 PM")
    print("4. 7PM - 9 PM")

    while True:
        try:
            time = int(input('Please select (1-4) for timing: '))
            if time == 1:
                print(f'Selected time slot 10 AM - 12 PM on {date}')
                print(f'Thank you for shopping with us. Your items would arrive on {date} between 10 AM - 12 PM')
                break

            elif time == 2:
                print(f'Selected time slot 1 PM - 3 PM on {date}')
                print(f'Thank you for shopping with us. Your items would arrive on {date} between 1 PM - 3 PM')
                break

            elif time == 3:
                print(f'Selected time slot 4 PM - 6 PM on {date}')
                print(f'Thank you for shopping with us. Your items would arrive on {date} between 4 PM - 6 PM')
                break

            elif time == 4:
                print(f'Selected time slot 7 PM - 9 PM on {date}')
                print(f'Thank you for shopping with us. Your items would arrive on {date} between 7 PM - 9 PM')
                break

        except ValueError:
            print('Invalid selection')


def delivery_method():
    method = input("How would you like to receive your items?\n(a) pick up\n(b) delivery\n").strip().lower()
    if method == 'b':
        while True:
            try:
                postal_code = input('Please enter postal code: ')
                if len(postal_code) == 6:
                    confirmation = input(f'Please confirm if {postal_code} is your address (Y/N): ').lower()
                    if confirmation == 'y':
                        delivery_time()
                        return 'delivery'
                    elif confirmation == 'n':
                        continue


                else:
                    print("Enter a valid Postal Code.")
                break
            except ValueError:
                print("Please enter a valid number.")

    elif method == 'a':
        pickup_options = {
            '1': 'NTUC Yio Chu Kang',
            '2': 'NTUC Ang Mo Kio Hub',
            '3': 'NTUC Nex',
            '4': 'NTUC Northpoint'
        }

        while True:
            print("Select a pickup location:")
            for key, location in pickup_options.items():
                print(f"{key}. {location}")

            choice = input("Enter the number of your choice: ")

            if choice in pickup_options:
                location = pickup_options[choice]
                confirmation = input(f'Please confirm pickup location at {location} (Y/N): ').lower()
                if confirmation == 'y':
                    print(
                        f'Thank you for shopping with us. Your items will be available for pickup in about 30 minutes at {location}.')
                    return 'pickup'

                elif confirmation == 'n':
                    continue
            else:
                print("Invalid location. Please select a valid option.")
            break
    else:
        print('Invalid answer. Please try again.')



# Staff functionalities
def staff_login(): #logging in for staff with password
  attempts = 0 #original number of attempts are zero
  while attempts < 5: #if attempts are less than 5, can continue trying password
      password = input("Enter staff password: ")
      if password == 'STAFFONLY': #'STAFFONLY' is the password
          return True #continue on the code
      else:
          print("Invalid input, try again.") #ask users to try again
          attempts += 1 #each attempt is +1 time until 5 times
  print("Too many tries, locked out.") #5th time you get locked out and  code breaks
  return False

def add_item(): #adding an entire item to dictionary
    print('Staff adding section (STAFF ONLY)')
    print("====================================")
    category = choose_category()  # chosing the category with user defined function display
    item_code = input("Enter item code: ").upper()
    item_name = input("Enter item name: ")
    while True:
        try:
            item_price = float(input("Enter item price: "))
            break
        except ValueError:
            print("Invalid price. Please enter a number.")

    new_item = {'code': item_code, 'item': item_name, 'price': item_price}  # appending item to menu
    menu[category].append(new_item)
    print(f"Item {item_name} added to {category} category.")
    print(f"Updated {category} category: {menu[category]}")

def remove_item(): #removing item from menu
  category = choose_category() #user defined function
  display_items(category) #display nicely
  item_code = input("Enter item code to remove: ").upper()

  for item in menu[category]:
      if item['code'] == item_code:
          menu[category].remove(item) #removing the item
          print(f"Item {item['item']} removed from {category} category.")
          return
  print("Item not found.")

def edit_item(): #editing the price of item
    category = choose_category()
    display_items(category)
    variable_change = input("Enter variable to change(code, name, price)")

    if variable_change == "code":
        item_code = input("Enter item code to edit: ").upper()
        for item in menu[category]:
            if item['code'] == item_code:
                while True:
                    new_code = input(f"Enter new code for {item['item']}: ")
                    item['code'] = new_code  # new price variable
                    print(f"Code for {item['item']} updated to {new_code}.")  # replacing the old price with new price with variable
                    return

        else:
            print("Item not found.")
                #continue

    elif variable_change == "name":
        item_code = input("Enter item code to edit: ").upper()
        for item in menu[category]:
            if item['code'] == item_code:
                while True:
                    new_name = input(f"Enter new name for {item['item']}: ")
                    olditem = item['item']
                    item['item'] = new_name  # new price variable
                    print(f"Name for {olditem} updated to {new_name}.")  # replacing the old price with new price with variable
                    return

        else:
            print("Item not found.")




    elif variable_change == "price":
        item_code = input("Enter item code to edit: ").upper()

        for item in menu[category]:
            if item['code'] == item_code:
                while True:
                    try:
                        new_price = float(input(f"Enter new price for {item['item']}: "))
                        item['price'] = new_price #new price variable
                        print(f"Price for {item['item']} updated to ${new_price:.2f}.") #replacing the old price with new price with variable
                        return
                    except ValueError:
                        print("Invalid price. Please enter a number.")
        else:
            print("Item not found.")

def staff_menu():
  while True:
      print("\nStaff Menu:")
      print("1. Add item")
      print("2. Remove item")
      print("3. Edit item")
      print("4. Exit")
      choice = input("Choose an option (1-4): ")

      if choice == '1':
          add_item() #user defined function
      elif choice == '2':
          remove_item() #user defined function
      elif choice == '3':
          edit_item() #user defined function
      elif choice == '4':
          break
      else:
          print("Invalid option. Please choose a valid option.")

def view_history():
    if not shopping_cart:  # no items in shopping cart
        print("\nYour cart is empty.")
    else:
        print("Item Code | Item Name                      | Quantity | Price")
        print("-------------------------------------------------------------")
        for item in shopping_cart:
            print(
                f"{item['code']} | {item['item']:30} | {item['quantity']:8} | ${item['price'] * item['quantity']:.2f}")
            print()
        shopping_cart.clear()

# Main code that runs when the script is executed
shopping_cart = []  #shopping cart is empty
border = "=" * 40
print(f"\n{border}")
print("Welcome to our Purchasing System".center(40)) #centering for aesthetic wise
print(f"{border}\n")

def reset():
    shopping_cart.clear()
    print('Page has been refreshed')
def main_menu():
    while True:
        print("(a) continue")
        print("(b) staff (password: STAFFONLY)")
        print("(c) history")
        print("(d) reset")
        print("'exit' to exit page")

        initial_choice = input("Enter your choice: ").lower()

        if initial_choice == 'exit':
            print("Thank you for visiting. Goodbye!")
            break #exit code
        elif initial_choice == 'b':
            if staff_login(): #if staff login is successful
              staff_menu() #go into the staff menu
            print("Returning to main menu.")
        elif initial_choice == 'a':
            category = choose_category() #prompts users to immediately chose the category
            while True:
                result = select_items(category, shopping_cart) #shows the selected items in shopping cart
                if result == 'back':
                    category = choose_category() #go back to the user defined category
                else:
                    break

        elif initial_choice == 'c':
            view_history()
            main_menu()

        elif initial_choice == 'd':
            reset()
            main_menu()


        while True:
              if not shopping_cart:
                  print("You need to add at least one item to the cart.") #viewing shopping cart with no items
                  category = choose_category() #display the chose category user defined view
                  while True:
                      result = select_items(category, shopping_cart) #shows the selected items in shopping cart
                      if result == 'back':
                          category = choose_category()
                      else:
                          break
                  continue

              print("\n1. Add items to cart")
              print("2. View cart")
              print("3. Remove items from cart")
              print("4. Checkout")
              choice = input("Choose an option (1-4): ")

              if choice == '1':
                  #category = choose_category()
                  while True:
                      result = select_items(category, shopping_cart)
                      if result == 'back':
                          category = choose_category()
                      else:
                          break
              elif choice == '2':
                  view_cart(shopping_cart)
              elif choice == '3':
                  remove_items(shopping_cart)
              elif choice == '4':
                  if not shopping_cart: #if got nothing in the cart then print this
                      print("Your cart is empty. Please add items to your cart before checking out.")
                      continue



                  subtotal = calculate_total(shopping_cart)
                  discount_type = input(
                      "Are you eligible for any discount (Seniors, Members, NS Men)? Enter discount type (or 'none'): ").strip().capitalize()
                  discount_amount = apply_discount(subtotal, discount_type)
                  deli_method = delivery_method()
                  generate_bill(shopping_cart, subtotal, discount_amount, deli_method)
                  break
              else:
                  print("Invalid option. Please choose a valid option.")



main_menu()