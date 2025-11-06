#Ver 1.0 Hien thi danh sach tinh

from flask import Flask, render_template

#render template de hien thi giao dien

app = Flask(__name__)

@app.route("/")
def index():
    tasks = ["Hoc lap trinh can ban A", "Tap the duc", "Tham gia hop co van hoc tap"]
    return render_template("index.html", tasks = tasks )

if __name__ == "__main__":
    app.run(debug=True)


