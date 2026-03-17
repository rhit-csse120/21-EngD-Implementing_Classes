"""
Main file for the Random Walks project.
This activity gives you practice at Implementing Classes, especially:
  -- How to divide your project into classes
  -- Form (notation) for implementing a class
  -- The  __init__  constructor method
  -- Defining and using instance variables in a class (using SELF)
  -- Defining and using methods in a class (using SELF)
  -- Inheritance and calling the superclass' __init__

Authors: David Mutchler, his colleagues at Rose-Hulman,
         and PUT_YOUR_NAME_HERE.
"""  # TODO: 1. PUT YOUR NAME IN THE ABOVE LINE.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # TODO: If you got help from anyone on this module, list their names here."""

# TODO: 2. Import the tkinter, GUI and Ball modules.
#   We already made empty modules (Python files)
#   for the GUI and Ball modules.
import tkinter
import GUI
import Ball
import random


def main():
    # TODO: 3. Make the root (main) window with a title.
    #          (Then see the bottom of this file for _TODO_ 4.)
    root = tkinter.Tk()
    root.title("Random Walks")

    # TODO: 5. Make and grid the one and only Gui object from
    #   the Gui class in the GUI module. In this project,
    #   the Gui object is a ttk.Frame that contains a tkinter.Canvas
    #   on which the Ball objects are drawn and move,
    #   along with a ttk.Label labelling the GUI.
    #   The Gui object needs to have the root window.
    gui = GUI.Gui(root)  # The ttk.Frame that covers the root
    gui.grid()

    # TODO: 6. Implement a Gui class ** in the GUI module **
    #   per _TODO_ 5 above.  (Go to the GUI module to do this.)

    # TODO: 7. Make three Ball objects from the Ball class
    #   ** in the Ball module. **
    #   A Ball object needs to have:
    #     -- the GUI object onto whose Canvas it will draw
    #     -- its initial x and y position
    #     -- its color
    #     -- its radius, and
    #     -- its maximum speed (in both the x and y directions).
    #   A Ball object can:
    #     -- draw itself at its current position
    #     -- move itself to a new position, using its speed
    #     -- loop (that is, repeatedly do the above inside
    #          its own thread)
    #     -- start its loop after a given delay
    #          (to give time for the  mainloop  to start
    #          and make the window appear).
    #   You might choose to make the Ball objects as follows:
    #     -- ball1 is at (100, 150), red, with radius 20 and max_speed 2
    #     -- ball2 is at (300, 300), blue, with radius 30 and max_speed 5
    #     -- ball3 uses default characteristics but has color "green"
    #          and max_speed 30
    #   _
    #   Note: CONSTRUCT (make) the Ball objects in this _TODO_.
    #         DEFINE the Ball class in the next _TODO_.
    ball1 = Ball.Ball(gui, 100, 150, "red", 20, 2)
    ball2 = Ball.Ball(gui)
    ball3 = Ball.Ball(gui, color="green", max_speed=30)

    # TODO: 8. Implement a Ball class in the Ball module
    #   per _TODO_ 7 above.  (Go to the Ball module to do this.)
    #   _
    #   In defining the Ball class, use the ball2 values above
    #   as defaults for the characteristics of a Ball.
    #   _
    #   As you implement the Ball class, TEST it step by step
    #   first by DRAWING the balls, then by MOVING them
    #   in its own LOOP, using START_LOOP to get the loop
    #   started after 1 second.
    for ball in (ball1, ball2, ball3):
        ball.draw()
        ball.start_loop(1000)

    # TODO: 9. Make and loop 100 (!) Ball objects with appropriate
    #   random values for their position, color, radius and maximum speed.
    #   Consider 100 to 500 for x and y; random rgb; 10 to 50 for radius;
    #   0 to 100 for max_speed.
    for _ in range(100):
        x = random.randint(100, 500)
        y = random.randint(100, 500)
        color = rgb_to_hex(
            random.randint(0, 255), random.randint(0, 255), random.randint(0, 255)
        )
        radius = random.randint(10, 50)
        max_speed = random.random() * 100
        ball = Ball.Ball(gui, x, y, color, radius, max_speed)
        ball.start_loop(10000)

    # TODO: 4. Stay in the event loop for the rest of the program's run.
    root.mainloop()


def rgb_to_hex(red, green, blue):
    """Converts RGB values (0-255) to a Tkinter-compatible hex string."""
    return f"#{red:02x}{green:02x}{blue:02x}"


# -----------------------------------------------------------------------------
# Calls  main  to start the ball rolling.
# -----------------------------------------------------------------------------
main()
