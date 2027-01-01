# Linux Fundamentals Part 3

**Date:** 2027-01-01
**Path / module:** 
**Room link:** 
**Difficulty:** Easy / Medium / Hard
**Time spent:** 

## What this room is about
<!-- 1–2 sentences in your own words: what is the topic and why does a security analyst need it? -->

## Key concepts
<!-- One bullet per idea, explained simply. If you can't explain it simply, re-read it. -->
- **Concept:** Serving Files From Your Host - WEB

Ubuntu machines come pre-packaged with python3. Python helpfully provides a lightweight and easy-to-use module called "HTTPServer". This module turns your computer into a quick and easy web server that you can use to serve your own files, where they can then be downloaded by another computing using commands such as curl and wget. 

**Crontab** is one of the processes that is started during boot, which is responsible for facilitating and managing cron jobs.


## Commands and tools
| Command / tool | What it does                                                                                                                                      | Example                                                                          |
| -------------- | ------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------- |
| ssh            | login to other device                                                                                                                             | ssh tryhackme@10.146.137.165                                                     |
| nano           | terminal text editor                                                                                                                              | nano myfile                                                                      |
| cntrl x        | to exit nano                                                                                                                                      |                                                                                  |
| vim            | advance text editor                                                                                                                               |                                                                                  |
| wget           | downloads file from the web                                                                                                                       | wget https://assets.tryhackme.com/additional/linux-fundamentals/part3/myfile.txt |
| scp            | secure copy.this command allows you to transfer files between two computers using the SSH protocol to provide both authentication and encryption. | scp important.txt ubuntu@192.168.1.30:/home/ubuntu/transferred.txt               |
| ps aux         | shows running process                                                                                                                             |                                                                                  |
| top            | top gives you real-time statistics about the processes running on your system instead of a one-time view                                          |                                                                                  |
| kill           | kill any process.TO KILL PID 1123 COMMAN D>>>>                                                                                                    | kill 1123                                                                        |
| SYSTEMD        | FIRST PROCESS TO START                                                                                                                            |                                                                                  |
| SIGTERM        | Kill the process, but allow it to do some cleanup tasks beforehand                                                                                |                                                                                  |
| SIGKILL        | Kill the process - doesn't do any cleanup after the fact                                                                                          |                                                                                  |
| SIGSTOP        | Stop/suspend a process                                                                                                                            |                                                                                  |

## What I did (steps)
<!-- How you solved each task. Describe the method, NEVER paste flags or answers. -->
1. 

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
- [ ] Added new commands to cheatsheet.md
