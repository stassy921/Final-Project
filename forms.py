from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, RadioField, DateField, SelectField, SubmitField
from wtforms.fields.simple import EmailField
from wtforms.validators import DataRequired, equal_to, length

from choices import countries

# <input type="text">
class RegisterForm(FlaskForm):
    username = StringField("შეიყვანე იუზერნეიმი", validators=[DataRequired()])
    password = PasswordField("მოიფიქრე პაროლი", validators=[DataRequired(), length(min=8, max=64, message="პაროლის სიგრძე უნდა იყოს 8 სიმბოლოზე მეტი და 64_ზე ნაკლები")])
    repeat_password = PasswordField("გაიმეორე პაროლი", validators=[DataRequired(), equal_to("password", message="პაროლები ერთმანეთს უნდა ემთხვევოდეს!")])
    gender = RadioField("აირჩიე სქესი" , choices=["ქალი", "კაცი"])
    birthday = DateField("დაბადების თარიღი")
    country = SelectField("აირჩიე ქვეყანა", choices=countries)

    submit = SubmitField("რეგისტრაცია")