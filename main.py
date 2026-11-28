from gui import launch_app
# this line imports a function called launch_app from module
# or file named "gui.py"; but in this context "gui.py" is a python file

if __name__ == "__main__":
# this line is a common python idiom used to control the execution of code
# for more background the code only runs when the file is executed directly

    launch_app()  
# this is a function caller that runs the launch_app function
# that was imported from the "gui.py" file