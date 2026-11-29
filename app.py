
from flask import Flask, render_template, request, redirect , session

from db_config import get_database_connection

#create class application

app = Flask(__name__)

app.secret_key = 'student_task_manager'

#login page

@app.route('/login', methods=['GET' ,'POST' ])
def login():

    if request.method =='POST':

        username= request.form['username']
        password= request.form['password']

        #create database connection
        connection=get_database_connection()

        #create cursor object
        cursor=connection.cursor(dictionary=True)

        query="""
            SELECT * FROM users
            WHERE username= %s AND password = %s
        """

        cursor.execute(query, (username,password))

        user= cursor.fetchone()

        cursor.close()
        connection.close()

        #check if user is authentication
        if user:

            session['user_id'] = user['user_id']
            session['full_name'] = user['full_name']

            #if user present in session redirect to the dasboard
            return redirect('/')
        else:

            return render_template(
                'login.html',
                error='Invalid Username or Password'
            )
    return render_template(
                'login.html',
                error='None')
    

#logout page
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/login')


   
# dashboard page

@app.route('/')
def home():

    #check user login
    if 'user_id' not in session:
    
        return redirect('/login')
    

    connection = get_database_connection()
    cursor = connection.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM students"
    )

    total_students = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM tasks"
    )

    total_tasks = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM attendance"
    )

    total_attendance = cursor.fetchone()[0]

    cursor.execute(
        "SELECT COUNT(*) FROM student_tasks"
    )

    total_assignment = cursor.fetchone()[0]

    cursor.close()
    connection.close()


    return render_template(
        'index.html',
        total_students=total_students,
        total_tasks=total_tasks,
        total_attendance=total_attendance,
        total_assignment=total_assignment

    )


# ADD STUDENT
@app.route('/add_student/', methods=['GET', 'POST'])
def add_student():

    #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    if request.method == 'POST':

        connection = get_database_connection()
        cursor = connection.cursor()

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        query = """
            INSERT INTO students
            (
                first_name,
                last_name,
                gender,
                mobile_number,
                email,
                course_name,
                admission_date
            )
            VALUES (%s, %s, %s, %s, %s, %s, CURDATE())
        """

        cursor.execute(query, (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name
        ))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect('/students')

    return render_template('add_student.html')


# STUDENT LIST
@app.route('/students')
def students():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    query = """
        SELECT * FROM students
        ORDER BY student_id DESC
    """

    cursor.execute(query)

    student_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'students.html',
        students=student_list
    )


# EDIT STUDENT
@app.route('/edit_student/<int:student_id>', methods=['GET', 'POST'])
def edit_student(student_id):

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    if request.method == 'POST':

        first_name = request.form['first_name']
        last_name = request.form['last_name']
        gender = request.form['gender']
        mobile_number = request.form['mobile_number']
        email = request.form['email']
        course_name = request.form['course_name']

        query = """
            UPDATE students
            SET
                first_name = %s,
                last_name = %s,
                gender = %s,
                mobile_number = %s,
                email = %s,
                course_name = %s
            WHERE student_id = %s
        """

        cursor.execute(query, (
            first_name,
            last_name,
            gender,
            mobile_number,
            email,
            course_name,
            student_id
        ))

        connection.commit()

        cursor.close()
        connection.close()

        return redirect('/students')

    # FETCH EXISTING STUDENT
    query = """
        SELECT * FROM students
        WHERE student_id = %s
    """

    cursor.execute(query, (student_id,))

    student = cursor.fetchone()

    cursor.close()
    connection.close()

    return render_template(
        'edit_student.html',
        student=student
    )


# DELETE STUDENT
@app.route('/delete_student/<int:student_id>')
def delete_student(student_id):

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor()

    #DELETE STUDENT ATTENDANCE  
    cursor.execute(
        "DELETE FROM attendance WHERE student_id = %s",
        (student_id,)
    )

    # DELETE STUDENT TASKS
    cursor.execute(
        "DELETE FROM student_tasks WHERE student_id = %s",
        (student_id,)
    )

    query = """
        DELETE FROM students
        WHERE student_id = %s
    """

    cursor.execute(query, (student_id,))

    connection.commit()

    cursor.close()
    connection.close()

    return redirect('/students')


# ATTENDANCE PAGE
@app.route('/attendance', methods=['GET', 'POST'])
def attendance():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    # CREATE DATABASE CONNECTION
    connection = get_database_connection()

    # CREATE CURSOR OBJECT
    cursor = connection.cursor(dictionary=True)

    # SAVE ATTENDANCE DETAILS
    if request.method == 'POST':

        # GET FORM DATA
        student_id = request.form['student_id']
        attendance_date = request.form['attendance_date']
        attendance_status = request.form['attendance_status']
        remarks = request.form['remarks']

        # SQL INSERT QUERY
        query = """
            INSERT INTO attendance
            (
                student_id,
                attendance_date,
                attendance_status,
                remarks
            )
            VALUES (%s, %s, %s, %s)
        """

        # EXECUTE QUERY
        cursor.execute(query, (
            student_id,
            attendance_date,
            attendance_status,
            remarks
        ))

        # SAVE CHANGES
        connection.commit()

        cursor.close()
        connection.close()

        # REDIRECT TO STUDENTS PAGE
        return redirect('/students')

    # FETCH ALL STUDENTS
    query = """
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """

    cursor.execute(query)

    # FETCH STUDENT RECORDS
    student_list = cursor.fetchall()

    # CLOSE CONNECTION
    cursor.close()
    connection.close()

    # LOAD ATTENDANCE PAGE
    return render_template(
        'attendance.html',
        students=student_list
    )


# ATTENDANCE REPORT PAGE
@app.route('/attendance_report')
def attendance_report():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    # CREATE DATABASE CONNECTION
    connection = get_database_connection()

    # CREATE CURSOR OBJECT
    cursor = connection.cursor(dictionary=True)

    # SQL QUERY WITH INNER JOIN
    query = """
        SELECT
            attendance.attendance_id,
            attendance.attendance_date,
            attendance.attendance_status,
            attendance.remarks,
            students.first_name,
            students.last_name,
            students.course_name

        FROM attendance

        INNER JOIN students
            ON attendance.student_id = students.student_id

        ORDER BY attendance.attendance_id DESC
    """

    cursor.execute(query)

    # FETCH ATTENDANCE RECORDS
    attendance_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'attendance_report.html',
        attendance_records=attendance_list
    )
# add task 
@app.route('/add_task', methods=['GET','POST'])
def add_task():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')
     #save tasks

    if request.method == "POST":
         #grt from data
        task_name = request.form['task_name']
        task_description = request.form['task_description']
        due_date = request.form['due_date']
        maximum_marks = request.form['maximum_marks']

        connection =  get_database_connection()

        cursor= connection.cursor()
        query="""
            INSERT INTO tasks
            (
                task_name,
                task_discription,
                due_date,
                maximum_marks
            )
            VALUES
            (%s ,%s ,%s, %s )

        """

        #
        cursor.execute(
            query,
            (
                task_name,
                task_description,
                due_date,
                maximum_marks


            )
        )

        #save changes
        connection.commit()
        cursor.close()
        connection.close()

        return redirect('/task')
    return render_template('add_task.html')

        


@app.route('/task')
def task():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    connection =  get_database_connection()

    cursor= connection.cursor(dictionary=True)

    query="""
        SELECT * FROM tasks
        ORDER BY task_id DESC
    """

    cursor.execute(query)

    task_list = cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'task.html',
        tasks=task_list
    )

# assign task to student


# ASSIGN TASK TO STUDENT
@app.route('/assign_task', methods=['GET', 'POST'])
def assign_task():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    connection = get_database_connection()
    cursor = connection.cursor(dictionary=True)

    # SAVE TASK ASSIGNMENT
    if request.method == "POST":

        # GET FORM DATA
        student_id = request.form['student_id']
        task_id = request.form['task_id']
        submission_status = request.form['submission_status']
        marks_obtained = request.form['marks_obtained']
        remarks = request.form['remarks']

        # INSERT QUERY
        query = """
            INSERT INTO student_tasks
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks,
                submission_date
            )
            VALUES (%s, %s, %s, %s, %s, CURDATE())
        """

        cursor.execute(
            query,
            (
                student_id,
                task_id,
                submission_status,
                marks_obtained,
                remarks
            )
        )

        # SAVE CHANGES
        connection.commit()

        cursor.close()
        connection.close()

        return redirect('/students_tasks')

    # FETCH STUDENTS
    cursor.execute("""
        SELECT *
        FROM students
        ORDER BY first_name ASC
    """)

    student_list = cursor.fetchall()

    # FETCH TASKS
    cursor.execute("""
        SELECT *
        FROM tasks
        ORDER BY task_name ASC
    """)

    task_list = cursor.fetchall()

    cursor.close()
    connection.close()

    return render_template(
        'assign_task.html',
        students=student_list,
        tasks=task_list
    )

# student task report

@app.route('/students_tasks')
def students_tasks():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    #create database connection
    connection= get_database_connection()

    cursor=connection.cursor(dictionary=True)

    #sql query with multiple jpoins

    query="""
        SELECT 

            student_tasks.student_task_id,
            student_tasks.submission_status,
            student_tasks.marks_obtained,
            student_tasks.submission_date,
            student_tasks.remarks,

            students.first_name,
            students.last_name,

            tasks.task_name,
            tasks.maximum_marks

        FROM student_tasks

        INNER JOIN students
            ON student_tasks.student_id= students.student_id

        INNER JOIN tasks
            ON student_tasks.task_id= tasks.task_id

        ORDER BY student_tasks.student_task_id DESC
    """
    cursor.execute(query)

    task_records= cursor.fetchall()

    cursor.close()

    connection.close()

    return render_template(
        'students_tasks.html',
        task_records=task_records
    )

# attendance summary

@app.route('/attendance_summary')
def attendance_summary():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    #create database connection
    connection = get_database_connection()

    # create cursor object
    cursor =connection.cursor(dictionary=True)

    query ="""
        SELECT 
            attendance_date,

            COUNT(attendance_id) AS total_records,

            SUM(
                CASE
                    WHEN attendance_status = 'Present'
                    THEN 1
                    ELSE 0
                END

            ) AS total_present,

            SUM(
                CASE
                    WHEN attendance_status = 'Absent'
                    THEN 1
                    ELSE 0
                END
        
            ) AS total_absent,

            SUM(
                CASE
                    WHEN attendance_status = 'Leave'
                    THEN 1
                    ELSE 0
                END
        
            ) AS total_leave

            FROM attendance
            GROUP BY attendance_date

            ORDER BY attendance_date DESC
    
    """
    cursor.execute(query)

    attendance_summary_records=cursor.fetchall()

    cursor.close()

    connection.close()
    
    return render_template(
        'attendance_summary.html',
        attendance_summary_records=attendance_summary_records

    )

# performance report page

@app.route('/performance_report')
def performance_report():

     #check user login
    if 'user_id' not in session:
    
        return redirect('/login')

    # create database tconnection
    connection=get_database_connection()

    #create cursor object
    cursor = connection.cursor(dictionary=True)

    # SQL query with group by aggregate function

    query="""
        SELECT 

            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name,

            COUNT(student_tasks.student_task_id) AS total_tasks,

            SUM(student_tasks.marks_obtained) AS total_marks,

            AVG(student_tasks.marks_obtained) AS average_marks,

            SUM(
                CASE
                    WHEN student_tasks.submission_status='Submitted'
                    THEN 1
                    ELSE 0

                END

            ) AS submitted_tasks

        FROM students

        LEFT JOIN student_tasks
            ON students.student_id = student_tasks.student_id

        GROUP BY
            students.student_id,
            students.first_name,
            students.last_name,
            students.course_name

        ORDER BY total_marks DESC 



    """

    cursor.execute(query)

    #fetch report data

    performance_records= cursor.fetchall()

    cursor.close()

    connection.close()

    # load report page

    return render_template(
        'performance_report.html',
        performance_records=performance_records
    )

if __name__ == '__main__':
    app.run(debug=True)