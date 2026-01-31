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

# imports
# Pegasus Package:
# The Mini menu
import Pegasus_Package.kp_main
from time import sleep



# ------------------------------------------------------------
# Credit Title function.
def credit_title():
    print("""
+-+-+-+-+-+
| Credits |
+-+-+-+-+-+
""")
    # Sleep for a couple of seconds.
    sleep(2)

    # The Credits go here.
    print( """
============
Pegasus-pack
============
Author: Lettu Kes dr. Muhammad Sobri Maulana, S.Kom, CEH, OSCP, OSCE
GitHub: github.com/sobri3195
Website: muhammadsobrimaulana.netlify.app
Donation: lynk.id/muhsobrimaulana
Socials: @winlin_exploit (TG) | @dr.sobri (TikTok)
Shop: pegasus-shop.netlify.app
Email: muhammadsobrimaulana31@gmail.com


-------------------------------
I would like to give thanks to:
-------------------------------
-My family, for their love and support.
-Syntax & Luna, for your encouragement and feedback.
-Vernson, for inspiring "The URL Checker".
-Cat, for your support and evangelism, I appreciate you.
-Project Discovery, for being an inspiration for this project.



-------------------------------
I would like to give credit to:
-------------------------------
-Python: For providing the world and I with this superpower.
-All the modules and libraries that made this project possible.
-David Bomble: Who's generous code was the catalyst for the "Port Scanner" feature.



-----------------------------------
A special thank you to my sponsors:
-----------------------------------
Thank you all so very much.   
    """)


    # Call the Mini Menu
    Pegasus_Package.kp_main.mini_menu()

# End of Credit Title function.
# ------------------------------------------------------------




# Main Guard to call the function.
if __name__ == '__main__':
    credit_title()