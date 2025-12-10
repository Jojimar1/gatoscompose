from flask import Flask, render_template
import random

app = Flask(__name__)

# list of cat images
images = [
    "https://giphy.com/gifs/blep-tongue-sticking-out-cat-In0Lpu4FVivjISX9HT","https://giphy.com/gifs/cat-sus-suspicious-UtpAcjic1HtFdZFus8","https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExeHN2YzF1dnBzaXJ1dGxua2h1NXRzNnFuaWM1eWhpbDR2MGVzNmdpayZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/3UkqVq3F50bVCi9URl/giphy.gif","https://media2.giphy.com/media/v1.Y2lkPTc5MGI3NjExM2t6ajA1NzU5YWF2b3l3MnprbjdnendjM2lwbzY0Z2sxY29rYWo2bSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/7sI6GmJUj1DRYAGwuH/giphy.gif","https://media4.giphy.com/media/v1.Y2lkPTc5MGI3NjExbWYzc212cWNuMTZpZWF5b3p1ZG43amI1YjVwaGgybDhwa3J5Y3NhMSZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/efHwZH4DeN9ss/giphy.gif","https://media1.giphy.com/media/v1.Y2lkPTc5MGI3NjExYXI3NnF1Y3dnMjBrcHp2dDFiemVxZjhrZGRiZTJsZzQ1bGdkY3hoaCZlcD12MV9pbnRlcm5hbF9naWZfYnlfaWQmY3Q9Zw/q2OyUwyJ7ydiM/giphy.gif"
   
    ]

@app.route('/')
def index():
    url = random.choice(images)
    return render_template('index.html', url=url)

if __name__ == "__main__":
    app.run(host="0.0.0.0")