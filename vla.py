from flask import Flask, render_template_string

app = Flask(__name__)

page = """
<!DOCTYPE html>
<html>
<head>
    <title>Valentine</title>
    <style>
        body {
            text-align: center;
            font-family: Arial;
            background-color: #ffe6e6;
            margin-top: 100px;
            overflow: hidden;
        }

        h1 {
            font-size: 40px;
        }

        button {
            padding: 15px 30px;
            font-size: 20px;
            margin: 10px;
            border: none;
            border-radius: 10px;
            cursor: pointer;
        }

        #yes {
            background-color: green;
            color: white;
        }

        #no {
            background-color: red;
            color: white;
            position: absolute;
        }

        .heart {
            position: absolute;
            color: red;
            font-size: 30px;
            animation: fall 4s linear infinite;
        }

        @keyframes fall {
            0% { transform: translateY(-50px); opacity: 1; }
            100% { transform: translateY(100vh); opacity: 0; }
        }
    </style>
</head>

<body>

    <h1>Will you be my Valentine? ❤️</h1>

    <button id="yes" onclick="yesClick()">Yes 💖</button>
    <button id="no" onmouseover="moveNo()">No 😢</button>

    <script>
        function yesClick() {
            document.body.innerHTML = "<h1>Yayyyy 💕 I love you!</h1>";
            createHearts();
        }

        function moveNo() {
            var x = Math.random() * window.innerWidth;
            var y = Math.random() * window.innerHeight;

            document.getElementById("no").style.left = x + "px";
            document.getElementById("no").style.top = y + "px";
        }

        function createHearts() {
            setInterval(function() {
                var heart = document.createElement("div");
                heart.className = "heart";
                heart.innerHTML = "❤️";

                heart.style.left = Math.random() * window.innerWidth + "px";
                heart.style.fontSize = (20 + Math.random() * 30) + "px";

                document.body.appendChild(heart);

                setTimeout(() => {
                    heart.remove();
                }, 4000);
            }, 200);
        }
    </script>

</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(page)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=10000)