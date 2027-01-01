# Linux Fundamentals

**Date:** 2027-01-01
**Path / module:** 
**Room link:** https://tryhackme.com/room/linuxfundamentalspart2vm?taskNo=2&shareCode=d1e0a0399fd5
**Difficulty:** Easy 
**Time spent:** 

## What this room is about
fundamentuls of linux

## Key concepts
<!-- One bullet per idea, explained simply. If you can't explain it simply, re-read it. -->
- **Concept:** explanation

## Commands and tools
| Command / tool | What it does                                                                                                                                                                                                                                                                                                     | Example                                                                                                                                                                                                                                               |
| -------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| touch          | create file                                                                                                                                                                                                                                                                                                      |                                                                                                                                                                                                                                                       |
| mkdir          | create folder                                                                                                                                                                                                                                                                                                    |                                                                                                                                                                                                                                                       |
| cp             | cp copies the entire contents of the existing file into a new file. In the screenshot below, we are copying "recipe" to "recipe2".                                                                                                                                                                               |                                                                                                                                                                                                                                                       |
| mv             | move a file or folder.Moving a file uses the mv command, which also takes two arguments like cp. The difference is that mv doesn't copy the file, it moves or renames the original. You can use it to move a file into a different folder, or to rename a file or folder in place.                               | For example, running mv recipe recipe2 renames "recipe" to "recipe2", and "recipe" keeps all of the original contents.                                                                                                                                |
| rm             | remove a folder                                                                                                                                                                                                                                                                                                  | rm -R mydirectory                                                                                                                                                                                                                                     |
| /              | Confusingly, this is also known as the root. When discussing directories, we generally use the term "root" to mean the top.                                                                                                                                                                                      | For example, / is the root of the filesystem, but root can also refer to the top of a directory, such as, if you're working on a project that has many directories, "root" would also be the main directory that contains all of the project's files. |
| /etc           | This root directory is one of the most important root directories on your system. The etc folder (short for etcetera) is a commonplace location where system and program files are stored. that are used by Linux.                                                                                               |                                                                                                                                                                                                                                                       |
| /var           | The "/var" (short for variable data) directory is another main root folder on Linux. It stores data that services and applications write to or read often, like log files (kept in /var/log), and other data not tied to a specific user, such as databases.                                                     |                                                                                                                                                                                                                                                       |
| /root          | Unlike the /home directory, the /root folder is actually the home for the "root" system user. There isn't anything more to this folder other than just understanding that this is the home directory for the "root" user.                                                                                        |                                                                                                                                                                                                                                                       |
| /tmp           | This is a unique root directory found on a Linux install. Short for "temporary", the /tmp directory is temporay and is used to store data that is only needed to be accessed once or twice. Similar to the memory on your computer, once the computer is restarted, the contents of this folder are cleared out. |                                                                                                                                                                                                                                                       |
| ls -l          | Adding the -l argument shows ten columns of detail, like in the terminal below. For now, we only care about the first three of those columns.                                                                                                                                                                    |                                                                                                                                                                                                                                                       |
| su             | switch user                                                                                                                                                                                                                                                                                                      | su -l user2                                                                                                                                                                                                                                           |
| cat            | read file                                                                                                                                                                                                                                                                                                        | cat filename                                                                                                                                                                                                                                          |
|                |                                                                                                                                                                                                                                                                                                                  |                                                                                                                                                                                                                                                       |

## What I did (steps)
<!-- How you solved each task. Describe the method, NEVER paste flags or answers. -->
learn basic command of linux.how to switch user move and copy file

## Screenshots
<!-- Paste only important steps (Cmd + V). Blur anything personal. -->

## Mistakes and what surprised me
- 

## Links to other notes
<!-- Type [[ to link related notes, e.g. [[Networking basics]] -->
- 

## Interview answer (2–3 sentences)
<!-- How would you explain this topic to an interviewer? This is the most important section. -->


## Add to cheatsheet?
- [x] Added new commands to cheatsheet.md
