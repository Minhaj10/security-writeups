# Cheat Sheet

Commands I have used, grouped by purpose. Each has a one-line explanation in my own words.

## Linux basics

## Networking and scanning

## Web enumeration

## Privilege escalation

<!-- AUTO-COMMANDS:START -->
## Commands from my room notes (auto-updated)

### From [[Linux Fundamentals Part 3]]

| Command / tool | What it does | Example |
|---|---|---|
| `ssh` | login to other device | `ssh tryhackme@10.146.137.165` |
| `nano` | terminal text editor | `nano myfile` |
| `cntrl x` | to exit nano |  |
| `vim` | advance text editor |  |
| `wget` | downloads file from the web | `wget https://assets.tryhackme.com/additional/linux-fundamentals/part3/myfile.txt` |
| `scp` | secure copy.this command allows you to transfer files between two computers using the SSH protocol to provide both authentication and encryption. | `scp important.txt ubuntu@192.168.1.30:/home/ubuntu/transferred.txt` |
| `ps aux` | shows running process |  |
| `top` | top gives you real-time statistics about the processes running on your system instead of a one-time view |  |
| `kill` | kill any process.TO KILL PID 1123 COMMAN D>>>> | `kill 1123` |
| `SYSTEMD` | FIRST PROCESS TO START |  |
| `SIGTERM` | Kill the process, but allow it to do some cleanup tasks beforehand |  |
| `SIGKILL` | Kill the process - doesn't do any cleanup after the fact |  |
| `SIGSTOP` | Stop/suspend a process |  |

### From [[Linux Fundamentals]]

| Command / tool | What it does | Example |
|---|---|---|
| `touch` | create file |  |
| `mkdir` | create folder |  |
| `cp` | cp copies the entire contents of the existing file into a new file. In the screenshot below, we are copying "recipe" to "recipe2". |  |
| `mv` | move a file or folder.Moving a file uses the mv command, which also takes two arguments like cp. The difference is that mv doesn't copy the file, it moves or renames the original. You can use it to move a file into a different folder, or to rename a file or folder in place. | `For example, running mv recipe recipe2 renames "recipe" to "recipe2", and "recipe" keeps all of the original contents.` |
| `rm` | remove a folder | `rm -R mydirectory` |
| `/` | Confusingly, this is also known as the root. When discussing directories, we generally use the term "root" to mean the top. | `For example, / is the root of the filesystem, but root can also refer to the top of a directory, such as, if you're working on a project that has many directories, "root" would also be the main directory that contains all of the project's files.` |
| `/etc` | This root directory is one of the most important root directories on your system. The etc folder (short for etcetera) is a commonplace location where system and program files are stored. that are used by Linux. |  |
| `/var` | The "/var" (short for variable data) directory is another main root folder on Linux. It stores data that services and applications write to or read often, like log files (kept in /var/log), and other data not tied to a specific user, such as databases. |  |
| `/root` | Unlike the /home directory, the /root folder is actually the home for the "root" system user. There isn't anything more to this folder other than just understanding that this is the home directory for the "root" user. |  |
| `/tmp` | This is a unique root directory found on a Linux install. Short for "temporary", the /tmp directory is temporay and is used to store data that is only needed to be accessed once or twice. Similar to the memory on your computer, once the computer is restarted, the contents of this folder are cleared out. |  |
| `ls -l` | Adding the -l argument shows ten columns of detail, like in the terminal below. For now, we only care about the first three of those columns. |  |
| `su` | switch user | `su -l user2` |
| `cat` | read file | `cat filename` |
<!-- AUTO-COMMANDS:END -->
