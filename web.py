from flask import Flask, request, render_template_string

app = Flask(__name__)

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Web Sederhana</title>
    <style>
        body {
            font-family: Arial;
            background: #f2f2f2;
            text-align: center;
            padding-top: 50px;
        }
        .box {
            background: white;
            width: 350px;
            margin: auto;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }
        input, button {
            width: 100%;
            padding: 10px;
            margin-top: 10px;
        }
        button {
            background: #4CAF50;
            color: white;
            border: none;
            cursor: pointer;
        }
    </style>
</head>
<body>
    <div class="box">
        <h2>Web Sederhana</h2>
        <form method="POST">
            <input type="text" name="nama" placeholder="Masukkan nama" required>
            <button type="submit">Kirim</button>
        </form>

        {% if nama %}
            <h3>Halo Sayang love you, {{ nama }} 👋</h3>
        {% endif %}
    </div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def index():
    nama = None
    if request.method == "POST":
        nama = request.form.get("nama")
    return render_template_string(HTML, nama=nama)

if __name__ == "__main__":
    app.run(debug=True)
