import os
import sys
from firstime_login import first_time_login
from ninjaone_caller import ninjaone_caller

ninja = ninjaone_caller()

def clear_screen():
  if os.name == 'nt':
    os.system('cls')
  
  else:
    os.system('clear')

def print_menu():
  clear_screen()

  print("""  

______            _     _   _____ _      _        _   
| ___ \          (_)   | | |_   _(_)    | |      | |  
| |_/ /__ _ _ __  _  __| |   | |  _  ___| | _____| |_ 
|    // _` | '_ \| |/ _` |   | | | |/ __| |/ / _ \ __|
| |\ \ (_| | |_) | | (_| |   | | | | (__|   <  __/ |_ 
\_| \_\__,_| .__/|_|\__,_|   \_/ |_|\___|_|\_\___|\__|
           | |                                        
           |_|                                        
                                                      

   """)

  print("1. Send Ticket")
  
  print("2. Refresh Token")

  print("3. Quit")


try:
  while True:
    print_menu()

    choice = input("Enter choice (1-3): ")
    
    if choice == '1':
      ticket = input("Enter in your ticket information: ")
      ninja.create_ticket(ticket)
	
    elif choice == '2':
      ninja.refresh_token()
    
    elif choice == '3':
      print("Exiting program")
      clear_screen()
      break
    
    else:
      print("Invalid choice. Try again")
      clear_screen()
  
except KeyboardInterrupt:
  print()
  sys.exit(0)

