import pyscreenshot
#capture the full screen
image = pyscreenshot.grab()
#display the screenshot
image.show()
#save the screenshot to a file
image.save("GeeksforGeeks.png")