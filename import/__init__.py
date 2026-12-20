import builtins
import sys
import types
import time

def owner_betacheck():
    try:
        if beta in (1, "1"):
            print("Beta mode is ON. Now things will run as beta.")
            beta = "1"
        elif beta in (0, "0"):
            print()
        beta = "0"
        else:
            print(f"Error: You need to set variable 'beta' to 1 or 0, Don't make it {beta}.")
    except NameError:
        print("Hey! Please set a variable named 'beta' and 1 for yes and 0 for no, variable beta is needed to complete importing.")
        time.sleep(100)
    except KeyboardInterrupt:
        if beta in (1, "1"):
            print("KeyboardInterrupt TRIGGERED")
            time.sleep(5)
        elif beta in (0, "0"):
            print()
        else:
            print("Error")
    except Exception as e:
        print(e)

class _BuilderModule(types.ModuleType):
    def __setattr__(self, name, value):
        super().__setattr__(name, value)
        if name == "beta":
            builtins.beta = value  # Makes 'beta' available everywhere with no imports
            owner_betacheck()

sys.modules[__name__].__class__ = _BuilderModule
