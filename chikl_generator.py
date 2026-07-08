#-------------------------------------------------------------------------------
# Name:        module1
# Purpose: https://metanit.com/python/tutorial/2.7.php
#
# Author:      USER2017
#
# Created:     16.01.2025
# Copyright:   (c) USER2017 2025
# Licence:     <your licence>
#-------------------------------------------------------------------------------

def main():
    pass

if __name__ == '__main__':
    main()
file_name="sw.txt"

for c in range(1,440):
    with open(file_name, "a+") as myfile:
        print("Работа с файлом myfile")
        result="http://postcrossing.online/SW"+str(c)+"/"+"\n"
        myfile.write(result)
        print('OK')

with open("sw.txt", "r") as file:
    for line in file:
        print(line, end="")