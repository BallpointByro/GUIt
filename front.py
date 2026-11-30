"""
#########################################
# GUIt - A visual representation of Git #
#########################################

Have YOU ever been interested in programming using powerful sources such as
GitHub? Are you limited by your sheer tech illiteracy? FEAR NO LONGER! Using
GUIt, you can code to your hearts content, and push it all to GitHub without
even touching the command line!

Or if you are lazy, like me, this is a much better way to use git.

TO NOTE:
    - Because this version (.py extension) is a Proof Of Concept, not all features will be in this version
        - Watch for the rust version when I finish this POC.
    - Needs `gh auth` to be set up
        - sudo pacman -S gh

###########
# FRONT.PY
#########
# The script where the user actually interacts with Git.
"""

##########
# Modules
########
import tkinter as tk

# Third party imports
import back as bk

# Set up window
wn = tk.Tk()
wn.title("GUIt")
wn.geometry("400x900")

# Font
font = ("Aria", 12)

####################
# Target Repo Entry
##################
targetRepoLabel = tk.Label(wn, text="Repository Directory Location: ", font=font).place(x=5, y=2)
targetRepoEntry = tk.Entry(wn)

##############################
# Pull - Sends a pull request
############################
def pull():
    print("Pull Request sent through back.py")
    bk.pull()

pullButton = tk.Button(wn, text="Pull", font=font, command=pull).place(x=340, y=1)

################################
# Clone - Sends a clone request
##############################
def clone():
    print("Clone Request send through back.py")

cloneButton = tk.Button(wn, text="Clone", font=font, command=clone).place(x=300, y=1)

wn.mainloop()
