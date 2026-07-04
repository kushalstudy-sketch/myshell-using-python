import os
#This is a very simplified and premature version of the bash, with very basic commands and functionalities. 
cmd_list = []

#Each command gets their own function.
def cmd_cd(args):
    os.chdir(args[0])

def cmd_pwd(args):
    return os.getcwd()

def cmd_history(args):    
    return"\n".join(cmd_list[:-1])

def cmd_ls(args):
    if '-l' in args:
        return "\n".join(os.listdir())
    else:       
        return " ".join(os.listdir())

#Commands have a key value pair with their function. Here all commands don't support any input from elsewhere as such.
cmds = {
     'pwd' : cmd_pwd,
     'ls'  : cmd_ls,
     'history': cmd_history,
     'cd': cmd_cd
     }

#Parsing the input into 2 parts : 'Command' and their 'Arguments' 
def parsing(user_input):
     parts = user_input.split()

     return parts[0], parts[1:]
#The redirectional operators are considered to be the part of the argument only. They can be separated in the further versions.   

#The execution loop...
while True:

    userInput = input('mysh>')
    if userInput == 'exit':
         break

    cmd_list.append(userInput)
    cmd, args = parsing(userInput)    

    if cmd not in cmds:
        print('command not found')
        continue
        
    #Functions are called within the dictionary.
    result = cmds[cmd](args)
    
    if '>' in args:
         with open(args[-1], 'w+') as file:
              file.write(result)
        
    elif '>>' in args:
        with open(args[-1], 'a') as file:
            file.write(result)
    #This is specifically typed for the 'cd' function as it returns the value 'None'
    elif result is not None:
         print(result)
