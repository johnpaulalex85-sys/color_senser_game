from breezypythongui import EasyFrame
import random
class ColorSensy(EasyFrame):
    def __init__(self):
        EasyFrame.__init__(self, title="Color Sensy Game", width=400, height=300)
        self.setResizable(False)
        self.colors = ["Red", "Blue", "Green", "Pink", "Black",
                       "Yellow", "Orange", "White", "Purple", "Brown"]
        self.score = 0
        self.timeRemaining = 30
        self.addLabel(text="Type the COLOR of the word (Not the word!)",
                      row=0, column=0, columnspan=2, sticky="NSEW")
        self.scoreLabel = self.addLabel(text="Score: 0",
                                        row=1, column=0, sticky="W")
        self.timeLabel = self.addLabel(text="Time Left: 30",
                                       row=1, column=1, sticky="E")
        self.colorLabel = self.addLabel(text="",
                                        row=2, column=0,
                                        columnspan=2, sticky="NSEW")
        self.colorLabel["font"] = ("Arial", 30)
        self.addLabel(text="Enter Color:",
                      row=3, column=0, sticky="E")
        self.inputField = self.addTextField(text="",
                                            row=3, column=1)
        self.startButton = self.addButton(text="Start Game",
                                          row=4, column=0,
                                          columnspan=2,
                                          command=self.startGame)
    def startGame(self):
        """Starts the game and timer."""
        if self.timeRemaining == 30:
            self.countdown()
        self.nextColor()
    def nextColor(self):
        if self.timeRemaining > 0:
            userInput = self.inputField.getText().strip()
            if userInput.lower() == self.colorLabel["foreground"].lower():
                self.score += 1
            self.inputField.setText("")
            random.shuffle(self.colors)
            self.colorLabel["text"] = self.colors[0]
            self.colorLabel["foreground"] = self.colors[1]

            self.scoreLabel["text"] = "Score: " + str(self.score)
    def countdown(self):
        """Handles 30-second countdown."""
        if self.timeRemaining > 0:
            self.timeRemaining -= 1
            self.timeLabel["text"] = "Time Left: " + str(self.timeRemaining)
            self.after(1000, self.countdown)
        else:
            self.colorLabel["text"] = "Game Over!"
            self.colorLabel["foreground"] = "black"
def main():
    ColorSensy().mainloop()

if __name__ == "__main__":
    main()