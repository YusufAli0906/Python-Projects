import os

tasks = []
commands = ['add [task]', 'view', 'done', 'exit']
file_name = 'todolist.txt'



def print_tasks(tasks):
    # enumerate() adds a counter to each item in a list
    for i, task in enumerate(tasks):
        print(f"{i+1}. {task}\n")
  
def write_file(file, tasks):
    for i, task in enumerate(tasks):
        text = f"{i+1}. {task}\n"
        file.write(text)  
    
def load_tasks_from_file():
    # Check if text file exists
    if os.path.exists(file_name):
        # If file exists, read from it
        file = open(file_name, 'r')
    
        print('Text file detected! Reading contents.')
        
        for task in file.readlines():
            num, text = task.split(".")
            tasks.append(text.strip())     
    else: # File does not exist
        file = open(file_name, 'w') 
        print('No file detected. Creating a text file')


load_tasks_from_file()

while True:
    prompt = "\nCommands:\n" + "\n".join(commands) + "\n>> "
    user_input = input(prompt).lower()
    
    match user_input:
        case 'add':
            task_input = input("\nAdd a task:\n>> ")
            tasks.append(task_input)
        
            file = open(file_name, 'w')
            write_file(file, tasks)
            file.close()
        case 'view':
            if len(tasks) > 0:
                print("\n" + "-" * 15)
                print("\nTo Do Lists Tasks")
                print("\n" + "-" * 15)
        
                print_tasks(tasks)
            else:
                print("Your todo list is empty!")
        case 'done':
            # Make sure there are items in the list
            if len(tasks) > 0:
                print_tasks(tasks)
                print("\n")
                
                while True:
                    try:
                        task_num = int(input("Enter the task number you want to remove:\n>>"))
                    except ValueError:
                        print('\nEnter a valid number...')
                    else:
                        break # Input is valid, exit out of loop
                    
                if task_num > 0 and task_num <= len(tasks):          
                    tasks.pop(task_num-1)
                    print(f"Removed Task #{task_num}")
                
                    file = open(file_name, 'w') 
                    write_file(file, tasks)
                    file.close()
                else:
                    print(f'Number out of bounds. Must be between 1 and {len(tasks)}')
                
            else:
                print("Cannot modify list if there isn't items!")
        case 'exit':
            break
        case _: 
            print('Invalid input... Please try again.')
            

# Exiting out of the loop        
print("Exiting program...")
file.close()