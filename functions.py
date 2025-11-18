FILEPATH = "todos.txt"

def get_todos(FILEPATH = FILEPATH):
    """
    Return a list of all todos.
    """
    with open(FILEPATH, "r") as file:
        todos_local = file.readlines()
    return todos_local

def set_todos(todos_arg, FILEPATH = FILEPATH):
    with open(FILEPATH, "w") as file:
        file.writelines(todos_arg)

if __name__ == "__main__":
    print("Hello")