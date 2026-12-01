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
from tkinter import simpledialog as sd
from tkinter import filedialog as fd
from pathlib import Path as ph
import webbrowser as wb
import tkinter as tk

# Third party imports
import back as bk

# Set up window
wn = tk.Tk()
wn.title("GUIt")
wn.geometry("400x300")

# Font
font = ("Aria", 12)
entryFont = ("Helvetica", 10)

# Home Directory
homeDirectory = ph.home()

####################
# Target Repo Entry
##################
targetRepoLabel = tk.Label(wn, text="Repository Directory Location: ", font=font)
targetRepoLabel.place(x=5, y=2)
targetRepoEntry = tk.Entry(wn, font=entryFont)
targetRepoEntry.place(x=5, y=30)

def browseDirectory():
   selectedFolder = fd.askdirectory(initialdir=homeDirectory, title="Select Git Repository")

   if selectedFolder:
       targetRepoEntry.delete(0, tk.END)
       targetRepoEntry.insert(0, selectedFolder)

findDirectoryButton = tk.Button(wn, text="Search", font=font, command=browseDirectory)
findDirectoryButton.place(x=160, y=28)

def getEntryValue():
    value = targetRepoEntry.get()
    return value

##############################
# Pull - Sends a pull request
############################
def pull():
    print("Pull Request sent through back.py")
    target = getEntryValue()
    bk.pull(target)

pullButton = tk.Button(wn, text="Pull", font=font, command=pull)
pullButton.place(x=340, y=1)

################################
# Clone - Sends a clone request
##############################
def urlPrompt(master):
   url = sd.askstring(parent=master, title="Enter GitHub URL:", prompt="Enter Repository URL", initialvalue="https://github.com/")
   if url:
       return url
   else:
       raise ValueError

def clone():
    targetRepo = targetRepoEntry.get()
    print(f"Finding {targetRepo}")

    print("Clone Request send through back.py")
    target = getEntryValue()
    url = urlPrompt(wn)
    bk.clone(target, url)

cloneButton = tk.Button(wn, text="Clone", font=font, command=clone)
cloneButton.place(x=270, y=1)

##############################
# Push - Sends a push request
############################

commitTitleLabel = tk.Label(wn, text="Commit Title:", font=font)
commitTitleLabel.place(x=10, y=60)
commitTitleEntry = tk.Entry(wn, font=entryFont)
commitTitleEntry.place(x=10, y=90)

commitMessageLabel = tk.Label(wn, text="Commit Message:", font=font)
commitMessageLabel.place(x=10, y=120)
commitMessageText = tk.Text(wn, width=53, height=5, font=entryFont)
commitMessageText.place(x=10, y=150)

def push():
    entryContents = commitTitleEntry.get()
    textContents = commitMessageText.get("1.0", "end-1c")

    target = getEntryValue()
    bk.push(directory=target, commitMessage=f"{entryContents} - {textContents}")

pushButton = tk.Button(wn, text="Push", font=font, command=push)
pushButton.place(x=330, y=250)

################
# Misc. Buttons
##############
# 1. GitHub Button
# 2. Website Button
# 3. Issue Button
def githubRedirect():
    wb.open("https://github.com/BallpointByro/GUIt")
githubButton = tk.Button(wn, text="GitHub", font=font, command=githubRedirect)
githubButton.place(x=110, y=250)

def websiteRedirect():
    wb.open("https://ballpointbyro.github.io/GUIt/")
websiteButton = tk.Button(wn, text="Website", font=font, command=websiteRedirect)
websiteButton.place(x=200, y=250)

def openIssueRedirect():
    wb.open("https://github.com/BallpointByro/GUIt/issues/new")
issueLabel = tk.Label(wn, text="Found a bug? Report it: ", font=font)
issueLabel.place(x=190, y=80)
issueButton = tk.Button(wn, text="Open Issue", font=font, command=openIssueRedirect)
issueButton.place(x=280, y=110)

##############
# Quit Button
############
def quit():
    wn.quit()

quitButton = tk.Button(wn, text="Quit", font=font, command=quit)
quitButton.place(x=5, y=250)

wn.mainloop()
