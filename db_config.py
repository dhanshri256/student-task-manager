import mysql.connector

#Function for Database connection

def get_database_connection():

    # database connection details
    connection = mysql.connector.connect(

        host = "gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
        user = "3WcRfhMV9fsahR2.root",
        password = "BpMYAFAJ7GWonaWJ",
        database = "student_task_manager",
        port=4000
    )

    return connection