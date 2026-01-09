import os
def shutdown():
    os.system("shutdown /s /t 1")

i=input("Do you want to shutdown your pc(yes/no):")

if i.lower()==yes:
    input("Enter to shutdown...Sve yr work")
    shutdown()
else:
    print("Shutdown cancelled")
    os.system("shutdown /s /t")