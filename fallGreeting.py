# Name: Bailey Samonte
# fallGreeting.py
#
# Problem/Purpose:
# Shows fall greeting card using graphics library
#
# Input(s): user's clicks
#
# Output(s): visual graphic changes on greeting card through monitor
#
# Certification of Authenticity:
# I certify that this lab is entirely my own work
#
# import statements
from graphics import*
from time import*

def fallGreeting():
    # Creates graphics window
    winWidth = 600
    winLength = 600
    win = GraphWin("Fall Greeting Card", winWidth, winLength)
    win.setBackground("black")    
    
    # Write instructions/greeting
    instructPt = Point(winWidth/2, 30)
    instruct = Text(instructPt, "It's Spooky Season!")
    instruct.setSize(25)
    instruct.setTextColor("red")
    instruct.setStyle("bold")
    instruct.draw(win)

    moreInstructPt = Point(winWidth/2, 70)
    moreInstruct = Text(moreInstructPt, "Click to change costumes!")
    moreInstruct.setSize(15)
    moreInstruct.setTextColor("red3")
    moreInstruct.setStyle("bold")
    moreInstruct.draw(win)

    
    # Draws Jack-O-Lantern
    #stem
    stemPtOne = Point(winWidth/2 - 50, winLength/2 - 125)
    stemPtTwo = Point(winWidth/2 + 50, winLength/2 - 90)
    stem = Rectangle(stemPtOne,stemPtTwo)
    stem.setFill("green4")
    stem.draw(win)
    #pumpkin
    jackPtOne = Point(50, 550)
    jackPtTwo = Point(550, 200)
    jack = Oval(jackPtOne, jackPtTwo)
    jack.setFill("orange")
    jack.draw(win)
    
    #eyes
    ptA = 200
    ptB = 250
    eyePtOne = Point(ptA,ptB)
    eyePtTwo = Point(ptA - 50, ptB + 50)
    eyePtThree = Point(ptA + 50, ptB + 50)
    eyeOne = Polygon(eyePtOne, eyePtTwo, eyePtThree)
    eyeOne.setFill("black")
    eyeOne.draw(win)

    eyeTwo = eyeOne.clone()
    eyeTwo.move(200, 0)
    eyeTwo.draw(win)

    #nose
    nose = Circle(Point(winWidth/2, winLength/2 + 50), 35)
    nose.setFill("black")
    nose.draw(win)

    #mouth
    mouthPtOne = Point(200,400)
    mouthPtTwo = Point(400,425)
    mouth = Rectangle(mouthPtOne, mouthPtTwo)
    mouth.setFill("black")
    mouth.draw(win)

    # pumpkin's angel costume for change
    #halo
    haloPtOne = Point(100,100)
    haloPtTwo = Point(500,160)
    halo = Oval(haloPtOne,haloPtTwo)
    halo.setFill("yellow2")

    shadowPtOne = Point(150,110)
    shadowPtTwo = Point(450,150)
    shadow = Oval(shadowPtOne,shadowPtTwo)
    shadow.setFill("white")

    # pumpkin's devil constume for change
    #fangs
    fangPtOne = Point(ptA + 50, ptB + 225)
    fangPtTwo = Point(fangPtOne.getX() - 25, fangPtOne.getY() - 50)
    fangPtThree = Point(fangPtOne.getX() + 25, fangPtOne.getY() - 50)
    fangOne = Polygon(fangPtOne, fangPtTwo, fangPtThree)
    fangOne.setFill("black")
    fangOne.setFill("red4")

    fangTwo = fangOne.clone()
    fangTwo.move(100,0)

    # user clicks for costume change
    clicks = 10
    for i in range(clicks // 2):
        win.getMouse()
        clicks -= 1
        moreInstruct.setText(f"Costume changes left: {clicks}")
        #win.getMouse()
        fangOne.undraw()
        fangTwo.undraw()
        eyeOne.setFill("white")
        eyeTwo.setFill("white")
        halo.draw(win)
        shadow.draw(win)
        win.getMouse()
        clicks -= 1
        moreInstruct.setText(f"Costume changes left: {clicks}")
        #win.getMouse()
        halo.undraw()
        shadow.undraw()
        eyeOne.setFill("red4")
        eyeTwo.setFill("red4")
        fangOne.draw(win)
        fangTwo.draw(win)

    # fake click to close
    instruct.setText("")
    instruct.setTextColor("white")
    moreInstruct.setText("Click to close")
    win.getMouse()
    fangOne.undraw()
    fangTwo.undraw()
    mouth.undraw()
    eyeOne.undraw()
    eyeTwo.undraw()
    nose.undraw()
    stem.undraw()
    jack.undraw()

    # Ghost
    ghostPtOne = Point(100, 900)
    ghostPtTwo = Point(500, 150)
    ghost = Oval(ghostPtOne, ghostPtTwo)
    ghost.setFill("white")

    ghostEyePtA = Point(200, 250)
    ghostEyePtB = Point(ghostEyePtA.getX() + 50, ghostEyePtA.getY() + 75)
    ghostEyeOne = Oval(ghostEyePtA, ghostEyePtB)
    ghostEyeOne.setFill("black")

    ghostEyeTwo = ghostEyeOne.clone()
    ghostEyeTwo.move(140,0)

    ghostMouth = Circle(Point(winWidth/2, winLength/2 + 100), 20)
    ghostMouth.setFill("black")

    # Surprise! The program has a ghost 
    instruct.setStyle("bold italic")
    instruct.setSize(36)
    instruct.setText("Boo!")
    moreInstruct.setText("")
    moreInstruct.move(0,20)
    ghost.draw(win)
    ghostEyeOne.draw(win)
    ghostEyeTwo.draw(win)
    ghostMouth.draw(win)

    #flickering effect of ghost
    for i in range(5):
        ghost.undraw()
        ghostEyeOne.undraw()
        ghostEyeTwo.undraw()
        ghostMouth.undraw()
        sleep(0.2)
        ghost.draw(win)
        ghostEyeOne.draw(win)
        ghostEyeTwo.draw(win)
        ghostMouth.draw(win)
        sleep(0.2)

    #Closing Instructions
    closing = Text(Point(winWidth/2, 575), "Click to Close")
    closing.setStyle("bold")
    closing.setFill("red3")
    closing.draw(win)
    moreInstruct.setSize(20)
    moreInstruct.setStyle("bold italic")
    moreInstruct.setText("Watch Out...")
    instruct.setTextColor("orange")
    instruct.setText("Happy Halloween!")
    win.getMouse()
    win.close()
    
    
fallGreeting()
