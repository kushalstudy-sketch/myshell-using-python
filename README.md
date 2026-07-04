# MySH - A Simple Python Shell

MySH is a lightweight command-line shell written in Python that demonstrates the basic concepts of how Unix/Linux shells work. It provides a minimal implementation of common shell commands, command parsing, history tracking, and output redirection.

> **Note:** This is an educational project intended for learning operating system and shell fundamentals. It is not a replacement for Bash or other production shells.

---

## Features

- Execute built-in shell commands
- Change working directory (`cd`)
- Display current directory (`pwd`)
- List directory contents (`ls`)
- View command history (`history`)
- Output redirection
  - Overwrite (`>`)
  - Append (`>>`)
- Interactive shell prompt
- Simple command parsing

---

## Supported Commands

| Command | Description |
|---------|-------------|
| `pwd` | Display the current working directory |
| `cd <directory>` | Change the current directory |
| `ls` | List files in the current directory |
| `ls -l` | Display directory contents (basic implementation) |
| `history` | Show previously executed commands |
| `exit` | Exit the shell |

---

## Output Redirection

MySH supports basic output redirection similar to Unix shells.

### Overwrite Output

```bash
pwd > output.txt
```

Writes the command output to `output.txt`.

### Append Output

```bash
history >> history.txt
```

Appends the command output to an existing file.

---

## Project Structure

```
mysh1.py
```

The project consists of a single Python script that includes:

- Built-in command implementations
- Command parser
- Interactive shell loop
- Command history management
- Output redirection logic

---

## How It Works

1. The shell waits for user input.
2. Input is split into:
   - Command
   - Arguments
3. The command is matched against a dictionary of supported commands.
4. The corresponding function is executed.
5. Output is either:
   - Printed to the console
   - Redirected to a file using `>` or `>>`

---

## Example Session

```text
mysh> pwd
/home/user

mysh> ls
Documents Downloads Music

mysh> cd Documents

mysh> pwd
/home/user/Documents

mysh> history
pwd
ls
cd Documents
pwd

mysh> pwd > location.txt

mysh> exit
```

---

## Requirements

- Python 3.x

No external libraries are required.

---

## Running the Project

Clone the repository:

```bash
git clone https://github.com/your-username/mysh.git
cd mysh
```

Run the shell:

```bash
python mysh1.py
```

---

## Limitations

This project is intentionally minimal and currently does **not** support:

- External program execution
- Pipes (`|`)
- Background processes (`&`)
- Environment variables
- Wildcard expansion
- Multiple command chaining
- Advanced `ls -l` formatting
- Signal handling

---

## Future Improvements

- Execute external commands using `subprocess`
- Support pipes (`|`)
- Implement environment variables
- Add tab completion
- Command aliases
- Improved error handling
- Better parsing of redirection operators
- Wildcard (`*`) expansion
- Colored shell prompt
- Custom shell configuration

---

## Learning Objectives

This project demonstrates:

- Command parsing
- Dictionary-based command dispatch
- File handling
- Directory manipulation
- Interactive CLI programming
- Basic shell architecture in Python

---

## License

This project is open source and available under the MIT License.

---

## Author

Developed as a learning project to explore the fundamentals of shell implementation using Python.
