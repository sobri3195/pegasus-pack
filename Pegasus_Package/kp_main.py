# ----------------------------------------------------------------------#
# Pegasus-pack                                                          #
# The No-Install Python Pen Testing Kit                                 #
#  +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+  #
# Copyright: Pegasus-pack Team, 2026                                     #
# Author: dr. Muhammad Sobri Maulana                                    #
#  +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+  #
# This tool is for educational purposes.                                #
# We do not condone using this tool for any illegal activity.           #
# Make sure you have permission before Pen Testing any entity.          #
#  +-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+  #
# Thank you for the support.                                            #
# Happy Hacking & Code The Planet                                       #
# ----------------------------------------------------------------------#

# Imports
from time import sleep

# Pegasus Package:
# Credits
import Pegasus_Package.cred_script
# Error Handling - The Int Checker & The YN Checker
from Pegasus_Package.Error_Handler import the_int_checker, the_yn_checker


# PenTest Package:
import Pentest_Tools.ptt_main

# PDF Package:
import PDF_Kit.pdfk_main

# General Package:
import General_Tools.general_main

# Wordlister Package:
import Wordlister_Package.wlp_main

# ------------------------------------------------------------
# Title function.
def title():
    print("""
  _____  ______ _____           _____ _    _  _____ 
 |  __ \|  ____/ ____|   /\    / ____| |  | |/ ____|
 | |__) | |__ | |  __   /  \  | (___ | |  | | (___  
 |  ___/|  __|| | |_ | / /\ \  \___ \| |  | |\___ \ 
 | |    | |___| |__| |/ ____ \ ____) | |__| |____) |
 |_|    |______\_____/_/    \_\_____/ \____/|_____/ 
+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+-+     
The No-Install, Python Pen Testing Kit.
---------------------------------------
Version: 1.1 (Pegasus Edition)
------------
    """)
# End of Title function.
# ------------------------------------------------------------




# ------------------------------------------------------------
# Main Menu function.
def pegasus_menu():
    print("""
  _____ _    _ _   _ 
 |  __ \ |  | | \ | |
 | |__) | |  | |  \| |
 |  _  /| |  | | . ` |
 | | \ \| |__| | |\  |
 |_|  \_\\\\____/|_| \_|
  ====================
 [1]: Pen Test Tools ... [HLPR / B64 / URL Checker / Port Scanner]
 [2]: PDF Kit ... [Text Extractor / Password Remover]
 [3]: General Tools ... [CHMODER / DE-133-ER / Note Maker]
 [4]: Wordlister ... [Create a wordlist from a text or PDF]
 [5]: Credits
 [6]: Exit Program.

        """)
    sleep(1)

    # User Input : Choice of the menu.
    user_menu_selection = input("Enter Your Selection: ")

    # Send to The Checker for Error Handling
    # Re-assign the User's input with the value returned from The Checker
    user_menu_selection = the_int_checker(user_menu_selection)

    # Process based on the value assigned by The Checker.
    if int(user_menu_selection) == 1:
        # Pen Test Tools Menu
        Pentest_Tools.ptt_main.ptt_menu()
    elif int(user_menu_selection) == 2:
        # PDF Tools Menu
        PDF_Kit.pdfk_main.pdf_kit_menu()
    elif int(user_menu_selection) == 3:
        # General Tools Menu
        General_Tools.general_main.gen_menu()
    elif int(user_menu_selection) == 4:
        # Wordlister Menu
        Wordlister_Package.wlp_main.wl_menu()
    elif int(user_menu_selection) == 5:
        # Credits
        Pegasus_Package.cred_script.credit_title()
        # If User Input is rejected by the Error Handler
    elif user_menu_selection == -1:
        pegasus_menu()
        # If User Input is rejected by the Error Handler
    elif user_menu_selection == -2:
        pegasus_menu()
    else:
        # Exit Pegasus function goes here
        exit_pegasus()

# End of Main Menu function.
# ------------------------------------------------------------



# ------------------------------------------------------------
# Mini Menu function.
def mini_menu():
    mm_answer = input("""
  __  __ _____ _   _ _____ 
 |  \/  |_   _| \ | |_   _|
 | \  / | | | |  \| | | |  
 | |\/| | | | | . ` | | |  
 | |  | |_| |_| |\  |_| |_ 
 |_|  |_|_____|_| \_|_____|
 ==================
 [1] Pegasus-pack Menu.
 [2] Exit Pegasus-pack.
 Please select one:  """)

    # Send to The Checker for Error Handling
    # Re-assign the User's input with the value returned from The Checker
    mm_answer = the_int_checker(mm_answer)

    # Process based on the value assigned by The Checker.
    if int(mm_answer) == 1:
        pegasus_menu()
    # If User Input is rejected by the Error Handler
    elif mm_answer == -1:
        mini_menu()
    # If User Input is rejected by the Error Handler
    elif mm_answer == -2:
        mini_menu()
    else:
        exit_pegasus()
# End of Mini Menu function.
# ------------------------------------------------------------





# ------------------------------------------------------------
# The Exit Pegasus Function
def exit_pegasus():
    print("\nThank you for using Pegasus-pack."
          "\nPlease wait.")
    sleep(2)

    pegasus_signature = """
      _____  ______ _____           _____ _    _  _____ 
     |  __ \|  ____/ ____|   /\    / ____| |  | |/ ____|
     | |__) | |__ | |  __   /  \  | (___ | |  | | (___  
     |  ___/|  __|| | |_ | / /\ \  \___ \| |  | |\___ \ 
     | |    | |___| |__| |/ ____ \ ____) | |__| |____) |
     |_|    |______\_____/_/    \_\_____/ \____/|_____/ 
                                                        
                 Code The Planet
"""

    print(pegasus_signature)
    sleep(1)

    # -- Any Key to Exit --
    input("\n>->-> [ Please press ENTER key to Exit ] <-<-<")
    exit()
# End of Exit Pegasus Function
# ------------------------------------------------------------


# ------------------------------------------------------------