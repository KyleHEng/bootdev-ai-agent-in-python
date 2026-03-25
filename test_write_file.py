from functions.write_file import write_file

lorem = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
more_lorem = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
temp = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
print(lorem, more_lorem, temp, sep="\n")