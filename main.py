from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField
from wtforms import DecimalField, RadioField, SelectField,TextAreaField, FileField
from wtforms.validators import InputRequired
from werkzeug.security import generate_password_hash

app=Flask(__name__)
app.config["SECRET_KEY"]="MySecretKey"

class MyForm(FlaskForm):
    name = StringField("Name", validators=[InputRequired()])
    email = StringField("Email", validators=[InputRequired()])
    password = PasswordField("Password", validators=[InputRequired()])
    gender = RadioField("Gender", choices=[("Male","Male"),("Female","Female")])
@app.route("/", methods=["GET","POST"])
def index():
    form=MyForm()
    if form.validate_on_submit():
        name=form.name.data
        email=form.email.data
        password=form.password.data
        gender=form.gender.data
        return render_template("index.html",name=name,email=email,password=password,gender=gender)
if __name__=="__main__":
    app.run(debug=True)
