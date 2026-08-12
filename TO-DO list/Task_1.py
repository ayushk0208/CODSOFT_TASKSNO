def task():
    tasks=[]
    print("----Welcome to the TO-DO list management app----")
    total_task=int(input("Enter how many task you want to add="))
    for i in range (1,total_task+1):
        task_name=input(f"Enter task{i}=")
        tasks.append(task_name)

    print(f"Today's task are\n {tasks}")

    while True:
        operation=int(input("Enter 1-Add\n2-Updated\n3-Delete\n4-view\n5-Exit/stop:-"))

        if (operation==1):
            add=input("Enter the task you want to add=")
            tasks.append(add)
            print(f"task{add} has been succesfully added....")

        elif (operation==2):
            Updated_value=input("Enter the task name you want update=")
            if(Updated_value in tasks):
                up=input("Enter new task=")
                ind=tasks.index(Updated_value)
                tasks[ind]=up
                print(f"Updated task {up}")

        elif(operation==3):
                del_val=input("Which task you want to delete=")
                if del_val in tasks:
                    ind=tasks.index(del_val)
                    del tasks[ind]
                    print(f"task {del_val} has been deleted.....")

        elif(operation==4):
             print(f"Total task ={tasks}")

        elif (operation==5):
             print("Closing the programmm......")
             break

        else:
             print("Invalid Input")


task()