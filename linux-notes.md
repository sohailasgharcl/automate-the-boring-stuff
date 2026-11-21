# Linux Notes

Notes from Linux Journey (Grasshopper) and OverTheWire Bandit, written as I study.
Practised on Ubuntu (WSL) in my home folder `~`.

## Contents
1. Getting Started
2. Command Line
3. Text-Fu
4. Permissions
5. User Management
6. Processes
7. Packages
8. OverTheWire Bandit (levels 0-5)

---

## 1. Getting Started
- Linux is an open-source operating system kernel, started by Linus Torvalds in 1991.
- A distribution (distro) is Linux plus software and tools, such as Ubuntu or Debian.
- Servers and cloud systems mostly run Linux, which is why backend developers learn it.
- Ubuntu is a common beginner-friendly distro, and is widely used on servers.

## 2. Command Line
The shell (bash) reads what I type and runs it. The prompt looks like `user@host:~$`, and `~` is my home folder.

| Command | What it does | Example |
|---|---|---|
| `pwd` | print the current folder | `pwd` |
| `cd` | change folder. `..` is up, `~` is home, `-` is the previous folder | `cd ..` |
| `ls` | list files. `-l` long, `-a` hidden, `-la` both | `ls -la` |
| `touch` | create an empty file or update its time | `touch notes.txt` |
| `file` | show the type of a file | `file notes.txt` |
| `cat` | print a whole file | `cat notes.txt` |
| `less` | view a long file page by page (Space next, b back, /word search, q quit) | `less log.txt` |
| `history` | list my previous commands. `!42` re-runs number 42 | `history` |
| `cp` | copy a file. `-r` for folders | `cp a.txt b.txt` |
| `mv` | move or rename | `mv old.txt new.txt` |
| `mkdir` | make a folder. `-p` makes nested folders | `mkdir -p a/b/c` |
| `rm` | delete a file (no undo). `-r` for folders | `rm -r olddir` |
| `find` | search for files by name, type or size | `find . -name "*.txt"` |
| `man`, `--help`, `whatis` | built-in help | `man ls` |
| `alias` | make a shortcut | `alias ll='ls -la'` |
| `exit` | leave the shell | `exit` |

Tips: Tab completes names, the Up arrow brings back old commands, Ctrl+C stops a running command.

## 3. Text-Fu
- Every command has three streams: stdin (input), stdout (output) and stderr (errors).
- Redirection: `>` writes output to a file (overwrites), `>>` appends, `<` reads input from a file, `2>` sends errors to a file.
- Pipe: `command1 | command2` sends the output of one command into the next, for example `ls | wc -l`.
- `tee file` writes output to the screen and a file at the same time.

| Command | What it does | Example |
|---|---|---|
| `head` | first lines of a file | `head -n 5 file.txt` |
| `tail` | last lines. `-f` follows a growing file | `tail -n 5 file.txt` |
| `sort` | sort lines. `-r` reverse, `-n` numeric | `sort names.txt` |
| `uniq` | remove repeated neighbouring lines (sort first). `-c` counts | `sort names.txt, then uniq -c` |
| `cut` | take a field. `-d` sets the separator, `-f` the field | `cut -d',' -f2 data.csv` |
| `tr` | swap or delete characters | `tr 'a-z' 'A-Z'` |
| `wc` | count lines, words, bytes. `-l` lines only | `wc -l file.txt` |
| `nl` | number the lines | `nl file.txt` |
| `grep` | find lines containing text. `-i` ignore case, `-n` line numbers, `-r` search folders, `-v` invert, `-c` count | `grep -i "error" log.txt` |
| `env` | show environment variables | `env` |

Skimmed: `paste`, `expand` and `unexpand`, `join`, `split`.

## 4. Permissions
- `ls -l` shows something like `-rw-r--r--`. The first character is the type, then three sets: owner, group, others.
- r = read (4), w = write (2), x = execute (1).

| Command | What it does | Example |
|---|---|---|
| `chmod` | change permissions (numbers or letters) | `chmod 755 script.sh`, `chmod u+x script.sh` |
| `chown` | change owner and group | `sudo chown user:group file` |
| `umask` | default permissions of new files. 022 gives files 644 and folders 755 | `umask` |

Skimmed: setuid, setgid, the sticky bit.

## 5. User Management
- `whoami` shows my user, and `id` shows my user and groups.
- Users belong to groups, and permissions are set per user and group.
- root is the all-powerful admin account.
- `sudo command` runs one command as root. `su user` switches to another user.
- User and group info is in `/etc/passwd` and `/etc/group`. I only read them, never edit them.

## 6. Processes
- A process is a running program, and each one has a PID.

| Command | What it does | Example |
|---|---|---|
| `ps` | list my processes. `ps aux` lists all | `ps aux` |
| `top` | live view of processes (q to quit) | `top` |
| `kill` | ask a process to stop. `-9` forces it | `kill 1234`, `kill -9 1234` |
| `jobs`, `bg`, `fg` | list, resume in background, bring to front | `fg %1` |

- Ctrl+C stops the running program, and Ctrl+Z pauses it.
- `command &` runs it in the background.

## 7. Packages
| Command | What it does |
|---|---|
| `sudo apt update` | refresh the package list |
| `sudo apt install name` | install a package |
| `sudo apt remove name` | remove a package |
| `sudo apt upgrade` | update installed packages |
| `dpkg -i file.deb` | install a .deb file directly |
| `tar -czf out.tar.gz folder` | make a compressed archive |
| `tar -xzf out.tar.gz` | unpack an archive |
| `tar -tf file.tar.gz` | list what is inside |
| `gzip file` and `gunzip file.gz` | compress and expand one file |

## 8. OverTheWire Bandit (levels 0-5)
Login: `ssh bandit<N>@bandit.labs.overthewire.org -p 2220`. Each level's password opens the next level.
(Passwords are not stored in this repo.)

| Level | Task | Commands | What I learned |
|---|---|---|---|
| 0 to 1 | Read a file in the home folder | `ls`, `cat readme` | `ls` lists files, `cat` prints them |
| 1 to 2 | File named `-` | `cat ./-` | A leading `-` looks like an option, so use `./` |
| 2 to 3 | File name with spaces | `cat "spaces in this filename"` | Quote names with spaces, or use Tab |
| 3 to 4 | Hidden file | `ls -a`, `cat` | Names starting with `.` are hidden |
| 4 to 5 | Only the readable file | `file ./*`, `cat` | `file` shows the type, so look for ASCII text |
| 5 to 6 | File by size and permissions | `find . -type f -size 1033c ! -executable` | `find` filters by type, size and permissions |