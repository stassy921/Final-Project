from ext import app
from flask import render_template, redirect, url_for, session

from forms import RegisterForm

products = [
    {"name": "რბილი დივანი", "price": "2500 ₾", "image":"https://chillout.ge/wp-content/uploads/2024/08/%E1%83%93%E1%83%98%E1%83%95%E1%83%90%E1%83%9C%E1%83%98-cloud-1.2.webp"},
    {"name": "სავარძელი", "price": "1100 ₾", "image":"https://chillout.ge/wp-content/webp-express/webp-images/uploads/2023/03/Chillout-furniture-10.jpeg.webp"},
    {"name": "დესაუ", "price": "7000 ₾", "image":"https://belux.ge/_next/image?url=https%3A%2F%2Fapi.belux.ge%2Fuploads%2Fgeneric%2Foptimized%2F55f12628-cbdd-4377-9874-2376771e967d.webp&w=1080&q=85"},
    {"name": "დივანი", "price": "7525 ₾", "image":"https://romclassic.ge/wp-content/uploads/2026/04/IMG_2058.jpeg"},
    {"name": "სასადილო ავეჯი", "price": "8900 ₾", "image":"https://romclassic.ge/wp-content/uploads/2026/04/IMG_2055.jpeg"},
    {"name": "საწოლი", "price": "33,450 ₾", "image":"https://romclassic.ge/wp-content/uploads/2025/09/imgi_4_cecede_f0df6246a75e447dad72e985be91dbc3mv2.jpg"},
    {"name": "კუთხის დივანი", "price": "6,900.00 ₾", "image": "https://chillout.ge/wp-content/uploads/2024/08/%E1%83%97%E1%83%90%E1%83%9C%E1%83%90%E1%83%9B%E1%83%94%E1%83%93%E1%83%A0%E1%83%9D%E1%83%95%E1%83%94-%E1%83%93%E1%83%98%E1%83%95%E1%83%90%E1%83%9C%E1%83%98-1.webp"},
    {"name": "სექციური კუთხის დივანი", "price": "6,200.00 ₾", "image": "https://chillout.ge/wp-content/uploads/2024/08/%E1%83%99%E1%83%A3%E1%83%97%E1%83%AE%E1%83%98%E1%83%A1-%E1%83%93%E1%83%98%E1%83%95%E1%83%90%E1%83%9C%E1%83%98-1.1.webp"},
]


profiles = []

@app.route("/")
def main():
    return render_template("mainpage.html", products=products)

@app.route("/profile/<int:product_id>")
def home(product_id):
    return render_template("home.html", product=products[product_id])

@app.route("/home")
def homepage():
    return render_template("home.html", products=products)

@app.route("/login")
def login():
        return render_template("login.html")

@app.route("/register" , methods=["GET" ,"POST"])
def register():
    form = RegisterForm()
    if form.validate_on_submit():
        new_id = len(profiles)
        user = {
            "id": new_id,
            "username": form.username.data,
            "password": form.password.data,
            "repeat_password": form.repeat_password.data,
            "gender": form.gender.data,
            "birthday": form.birthday.data,
            "country": form.country.data
        }
        profiles.append(user)
        return redirect(url_for('profile', profile_id=new_id))
    return render_template("register.html", form=form)


@app.route("/aboutus")
def aboutus():
        return render_template("aboutus.html")

@app.route("/footer")
def footer():
        return render_template("footer.html")

@app.route("/card/<int:product_index>")
def card(product_index):
        return render_template("card.html", product=products[product_index])

@app.route("/profile/<int:profile_id>")
def profile(profile_id):
    user_data = next((p for p in profiles if p["id"] == profile_id), None)
    if user_data:
        return render_template("profile.html", user=user_data, profile_id=profile_id)
    return "პროფილი ვერ მოიძებნა", 404




