create database student_task_manager;

use student_task_manager;

create table students
(
student_id int primary key auto_increment,
first_name varchar(100),
last_name varchar(100),
gender varchar(20),
mobile_number varchar(50),
email varchar(50),
course_name varchar(100),
admission_date date
);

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
VALUES
(
    'Vaishnavi',
    'Patil',
    'Female',
    '987777564',
    'rahul@test.com',
    'Python',
    CURDATE()
);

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
VALUES
(
    'anuja',
    'Patil',
    'Female',
    '1234567864',
    'anuja@test.com',
    'bsccs',
    CURDATE()
);

select * from students;



create table attendance
(
attendance_id int primary key auto_increment,
student_id int,
attendance_date date,
attendance_status varchar(20),
remarks text,
foreign key (student_id)
references students(student_id)

);
show tables;








create table tasks
(
	task_id int auto_increment primary key,
    task_name varchar(100) not null,
    due_date date,
    maximum_marks int not null default 100,
    task_discription text
    
);



CREATE TABLE student_tasks
(
    student_task_id int primary key auto_increment,
    student_id int,
    task_id int,
    marks_obtained int,
    submission_date date,
    submission_status varchar(50),
    remarks text,
    FOREIGN KEY (student_id)
    REFERENCES students(student_id),
    FOREIGN KEY (task_id)
    REFERENCES tasks(task_id)
);

describe student_tasks;



DESC tasks;
CREATE TABLE users
(
    user_id INT PRIMARY KEY AUTO_INCREMENT,
    username VARCHAR(100),
    password VARCHAR(100),
    full_name VARCHAR(200)
);

INSERT INTO users
(
    username,
    password,
    full_name
)
VALUES
(
    'admin',
    'admin123',
    'Administrator'
);

DESC users;
