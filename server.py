from flask import Flask, url_for
from flask import render_template
import random
import datetime
import requests as r

app = Flask(__name__)

def get_estimated_age(name):
    response=r.get(f"https://api.agify.io/?name={name}").json()
    age=response["age"]
    return age

def get_assumed_gender(name):
    response=r.get(f"https://api.genderize.io?name={name}").json()
    assumed_gender=response["gender"]
    return assumed_gender

@app.route("/")
def hello_world():
    random_number = random.randint(1,10)
    year = datetime.date.today().year
    return render_template("index.html", num=random_number, year=year)

@app.route("/<name>")
def namify(name):
    age=get_estimated_age(name)
    assumed_gender=get_assumed_gender(name)
    return render_template("namify.html", age=age, assumed_gender=assumed_gender)

@app.route("/blog/<num>")
def get_blog(num):
    print(num)
    blog_url ="https://api.npoint.io/543997c7373dd227d958"
    response=r.get(blog_url)
    print(response)
    all_posts = response.json()
    print(all_posts)
    return render_template("blog.html", posts=all_posts)


if __name__ == "__main__":
    app.run(debug=True)
    url_for('static', filename='style.css')