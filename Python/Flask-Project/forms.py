from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, EmailField, SubmitField
from wtforms.validators import DataRequired, Email, Length

class RegistrationForm(FlaskForm):
    username = StringField("Username", validators=[
        DataRequired(), Length(min=3, max=30)
    ])

    email = EmailField("Email", validators=[
        DataRequired(), Email()
    ])

    password = PasswordField("Password", validators=[
        DataRequired(), Length(min=8)
    ])

    submit = SubmitField("Register")