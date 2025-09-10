password for PGAdmin: PGAdmin4
 IDE + extensions used we use github extensions, python extensions, we installed alembic but we didn't use it.

 The Database was set up using pgadmin by install postgres but you need to set a password you can remember so you can use the password to make the database for the workshop. postgres outside of that was only used as a test to see if you can connect to it.

 my first issue connecting to the database was that i was doing it remotely of which python does not allow because it needs to be locally, the second issue i ran into while i was connecting using the python file was that the database name was not properly capitalized because it was Course_Project but in the .py file it was course_project
  