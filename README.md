password for PGAdmin: PGAdmin4
Week 1:
 IDE + extensions used we use github extensions, python extensions, we installed alembic but we didn't use it.

 The Database was set up using pgadmin by install postgres but you need to set a password you can remember so you can use the password to make the database for the workshop. postgres outside of that was only used as a test to see if you can connect to it.

 my first issue connecting to the database was that i was doing it remotely of which python does not allow because it needs to be locally, the second issue i ran into while i was connecting using the python file was that the database name was not properly capitalized because it was Course_Project but in the .py file it was course_project

Week 2:

1. Why is it important to close database connections, especially in long-running apps?
resource management, connection limits, network sockets, security, etc
2. What risks does SQL injection pose to real-world systems?
data thief, manipulation, authentication bypass, privilege escalation.
3. How do parameterized queries demonstrate professionalism in coding?
commmitment to security, robust, readability, maintainability.
4. Which of today’s scripts (open/close, parameterized, or read query) do you think is most important for building reliable applications, and why?
simple read it will allow you to easily read the information of students.

 Week 3:
    i ran them and confirmed they worked by checking in pgadmin using SELECT * FROM students;

  Deleted student with ID 2, Ypdated Student 1's age to 30 and [Student(id=1, name='Alice', age=21), Student(id=2, name='Bob', age=25), Student(id=3, name='Charlie', age=22), Student(id=4, name='Alice', age=21), Student(id=5, name='Bob', age=25), Student(id=6, name='Charlie', age=22), Student(id=7, name='Diana', age=20)]

  1. Which CRUD operation did you find most intuitive? Which was hardest?
  read students was the most intuitive and the hardest was none of them.
2. How does mapping rows into objects (like the `Student` class) improve maintainability?
    readability, encapsulation of data, refactoring safety, reduced duplication and easier testing.
3. Why is `conn.commit()` necessary for **INSERT/UPDATE/DELETE** but not for **SELECT**?
 Insert, update and delete modifies the database thus DML conn.commit() is needed to make modifications permanent and visble while Select is DQL of which only reads data.
4. How would these scripts change if you were handling **user input** instead of hardcoded values?
inpit collection, validation and parameterized queries