from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file

def main():
    working_directory = "calculator"

    # get file info
    # root_contents = get_files_info(working_directory)
    # print(root_contents)
    # pkg_contents = get_files_info(working_directory, "pkg")
    # print(pkg_contents)
    # bin_contents = get_files_info(working_directory, "/bin")
    # print(bin_contents)
    # other_contents = get_files_info(working_directory, "../")
    # print(other_contents)

    # get file content
    # lorem_txt_content = get_file_content(working_directory, "lorem.txt")
    # print(lorem_txt_content)
    # main_content = get_file_content(working_directory, "main.py")
    # print(main_content)
    # calculator_content = get_file_content(working_directory, "pkg/calculator.py")
    # print(calculator_content)
    # bin_content = get_file_content(working_directory, "/bin/cat")
    # print(bin_content)
    # not_exists_content = get_file_content(working_directory, "pkg/does_not_exist.py")
    # print(not_exists_content)

    # write file
    # write_file(working_directory, "lorem.txt", "Hey there! I am Abhinav")
    write_file(working_directory, "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    write_file(working_directory, "tmp/temp.txt", "this should not be allowed")

main()