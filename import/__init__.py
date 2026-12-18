import time
def owner_betacheck():
    try:
        if beta == "1":
            print("Beta mode is ON. Now things will run as beta. [this doesn't effect the use of attributes]")
        elif beta == "0":
            print()
        else:
            print(f"Error: You need to set variable 'beta' to 1 or 0, Don't make it {beta}.")
    except NameError:
        print("Hey! Please set a variable named 'beta' and 1 for yes and 0 for no, variable beta is needed to complete importing.")
        time.sleep(100)
    except KeyboardInterrupt:
        if beta == "1":A
            print("KeyboardInterrupt TRIGGERED")
            time.sleep(5)
        elif beta == "0":
            print()
        else:
            print("Error")
    except Exception as e:
        print(e)
owner_betacheck()