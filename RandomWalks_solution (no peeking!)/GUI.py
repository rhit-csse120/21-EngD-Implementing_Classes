"""
Gui class for the Random Walks project.

A Gui object is a ttk.Frame that contains a tkinter.Canvas
on which the Ball objects are drawn and move,
along with a ttk.Label labeling the GUI.
The Gui object needs to have the root window.
It should be able to draw a circle given appropriate arguments.

Authors: David Mutchler, his colleagues at Rose-Hulman,
         and PUT_YOUR_NAME_HERE.
"""  # TODO: 6a. PUT YOUR NAME IN THE ABOVE LINE.

"""
Academic Integrity: I got help on this module from:
         PUT_HERE_THE_NAMES_OF_PEOPLE_WHO_HELPED_YOU_ON_THIS_MODULE_(IF_ANY).
"""  # TODO: If you got help from anyone on this module, list their names here."""

# TODO: 6. Implement a Gui class that extends ttk.Frame
#   and has a ttk.Label and a tkinter.Canvas on it.

# TODO: 6b. Import the tkinter and ttk modules.
import tkinter
from tkinter import ttk


# TODO: 6c. Implement the Gui class that extends ttk.Frame
#   and has with an empty  __init__  module (at this point).
#   The  __init__ module should have a parameter that is a
#   tkinter.Tk object that holds the root object.  Note that
#   the root window will show up VERY SMALL when you run the code
#   at this point, because the ttk.Frame has nothing in it yet.
class Gui(ttk.Frame):
    def __init__(self, root: tkinter.Tk):
        super().__init__(root)

        # TODO: 6d. Store the root in an instance variable.
        self.root = root

        # TODO: 6e. Put a ttk.Label on this Gui that indicates
        #   that this is the Random Walks project.
        label = ttk.Label(self.root, text="Random Walks GUI")
        label.grid()

        # TODO: 6f. Put a tkinter.Canvas on this Gui.
        #   Make it 600 x 600 with a gray background.
        #   Store it as an instance variable.
        self.canvas = tkinter.Canvas(
            self.root, height=600, width=600, background="gray"
        )
        self.canvas.grid()

    # TODO: Part of 8f. Create and draw a circle whose center
    #   is at a given (x, y) with a given color and radius.
    def draw_circle(self, x, y, color, radius):
        self.canvas.create_oval(
            x - radius, y - radius, x + radius, y + radius, fill=color
        )
