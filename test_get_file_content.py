from functions.get_file_content import get_file_content

lorem = get_file_content("calculator", "lorem.txt")
print(len(lorem))
print(len("[...File \"lorem.txt\" truncated at 10000 characters]"))
main_py = get_file_content("calculator", "main.py")
print(main_py)
pkg_calc = get_file_content("calculator", "pkg/calculator.py")
print(pkg_calc)
bin_cat = get_file_content("calculator", "/bin/cat")
print(bin_cat)
not_exist = get_file_content("calculator", "pkg/does_not_exist.py")
print(not_exist)