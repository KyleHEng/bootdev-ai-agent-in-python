from functions.run_python_file import run_python_file

calc_main = run_python_file("calculator", "main.py")
calc_main_args = run_python_file("calculator", "main.py", ["3 + 5"])
calc_tests = run_python_file("calculator", "tests.py")
parent_main = run_python_file("calculator", "../main.py")
not_exist = run_python_file("calculator", "nonexistent.py")
lorem = run_python_file("calculator", "lorem.txt")
print(calc_main, 
      calc_main_args, 
      calc_tests, 
      parent_main, 
      not_exist, 
      lorem, 
      sep="\n New test \n")