# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     profile = db.relationship(
#         "Profile",
#         back_populates="user",
#         uselist=False
#     )


# class Profile(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     user_id = db.Column(
#         db.Integer,
#         db.ForeignKey("user.id"),
#         unique=True
#     )

#     user = db.relationship(
#         "User",
#         back_populates="profile"
#     )

# class User(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     tasks = db.relationship(
#         "Task",
#         back_populates="user",
#         cascade="all, delete-orphan"
#     )


# class Task(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     title = db.Column(db.String(150), nullable=False)

#     user_id = db.Column(
#         db.Integer,
#         db.ForeignKey("user.id"),
#         nullable=False
#     )

#     user = db.relationship(
#         "User",
#         back_populates="tasks"
#     )



# student_course = db.Table(
#     "student_course",

#     db.Column(
#         "student_id",
#         db.Integer,
#         db.ForeignKey("student.id"),
#         primary_key=True
#     ),

#     db.Column(
#         "course_id",
#         db.Integer,
#         db.ForeignKey("course.id"),
#         primary_key=True
#     )
# )

# class Student(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     name = db.Column(db.String(100))

#     courses = db.relationship(
#         "Course",
#         secondary=student_course,
#         back_populates="students"
#     )

# class Course(db.Model):
#     id = db.Column(db.Integer, primary_key=True)

#     title = db.Column(db.String(100))

#     students = db.relationship(
#         "Student",
#         secondary=student_course,
#         back_populates="courses"
#     )

