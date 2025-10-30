# main.py

# import mypackage
# import mypackage.module1
# import mypackage.module2

# mypackage.module1.greet("Pythonista")
# mypackage.module2.depart("Pythonista")

from mypackage.module1 import greet

from mypackage.mysubpackage.module3 import people
for person in people:
    print(person)