import os
from flask import  Flask, request, render_template_string

app = Flask(__name__)

PAGE = """
<!DOCTYPE html>
<html lang="fr">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Mercato AI</title>
<style>
body {font-family:Arial;max-width:500px;margin:35px auto;padding:20px;background:#f5f5f5}
main {background:white;padding:22px;border-radius:12px}
input,button {width:100%;padding:13px;margin:9px 0;box-sizing:border-box}
button {background:#111;color:white;border:0;border-radius:6px}
</style>
</head>
<body>
<main>
<h2>Mercato AI</h2>
<p>Préparation des produits pour Jumia</p>
<form method="post">
<input name="titre" placeholder="Nom du produit" required>
<input name="sku" placeholder="SKU" required>
<input name="prix" placeholder="Prix en DH" type="number" required>
<input name="stock" placeholder="Stock" type="number" required>
<input name="marque" placeholder="Marque" required>
<button type="submit">Préparer le produit</button>
</form>
{% if message %}<p>{{ message }}</p>{% endif %}
</main>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    message = ""
    if request.method == "POST":
        message = "Produit reçu : " + request.form["titre"] + \
                  " — SKU : " + request.form["sku"]
    return render_template_string(PAGE, message=message)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 10000)))
