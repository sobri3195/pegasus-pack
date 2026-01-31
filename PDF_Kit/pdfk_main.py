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


# IMPORTS
import PDF_Kit.text_extractor
import PDF_Kit.password_remover


# Pegasus Package:
# Error Handling - The Int Checker
from Pegasus_Package.Error_Handler import the_int_checker
# The Pegasus Menu & Exit Pegasus functions
import Pegasus_Package.kp_main


# ------------------------------------------------------------
# PDF Kit Function
def pdf_kit_menu():
    print("""
+-+-+-+-+-+-+-+-
| PDF Kit Menu |
+-+-+-+-+-+-+-+-

 [1] Extract Text.
 [2] Password Remover. (You must have the password).
 [3] Back to Pegasus Menu.
 [4] Exit Program.   

    """)

    # User Input : Menu Selection
    main_menu_selection = int(input("Select an option: "))

    # Send to The Checker for Error Handling
    # Re-assign the User's input with the value returned from The Checker
    main_menu_selection = the_int_checker(main_menu_selection)

    if main_menu_selection == 1:
        # Go to Text Extractor
        PDF_Kit.text_extractor.pdf_extractor()
    elif main_menu_selection == 2:
        # Go to Password Remover/Decrypter
        PDF_Kit.password_remover.pdf_decrypt()
    elif main_menu_selection == 3:
        # Go back to Pegasus's Main Menu
        Pegasus_Package.kp_main.pegasus_menu()

        # If User Input is rejected by the Error Handler
    elif main_menu_selection == -1:
        # Go back to the menu
        pdf_kit_menu()
        # If User Input is rejected by the Error Handler
    elif main_menu_selection == -2:
        # Go back to the menu
        pdf_kit_menu()
    else:
        # Exit the program
        Pegasus_Package.kp_main.exit_pegasus()

# End of PDF Kit Menu function.
# ------------------------------------------------------------





# Calling function with Main Guard.
if __name__ == '__main__':
    pdf_kit_menu()
