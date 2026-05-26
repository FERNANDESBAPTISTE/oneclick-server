from flask import Flask, render_template_string, jsonify

app = Flask(__name__)

# On commence avec nos comptes fictifs pour la démo
SOLDE_UTILISATEUR = 10.0
SOLDE_CREATEUR = 0.0
NOS_COMMISSIONS = 0.0

# Le code de notre page web avec le bouton, directement intégré dans Python
PAGE_WEB = """
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>OneClick Live Demo</title>
    <style>
        body { font-family: sans-serif; max-width: 600px; margin: 40px auto; padding: 20px; color: #333; }
        .box { border: 2px solid #E2E8F0; border-radius: 12px; padding: 30px; text-align: center; background: #F8FAFC; }
        .btn { background: #000; color: #fff; border: none; padding: 14px 28px; font-size: 16px; font-weight: bold; border-radius: 8px; cursor: pointer; display: inline-flex; align-items: center; gap: 10px; }
        .btn:hover { background: #1E293B; }
        .blur { color: transparent; text-shadow: 0 0 12px rgba(0,0,0,0.5); user-select: none; }
        .dashboard { margin-top: 30px; padding: 15px; background: #EDF2F7; border-radius: 8px; font-family: monospace; text-align: left; }
    </style>
</head>
<body>

    <h2>Guide Premium Production Drill</h2>
    <p>La Drill US demande une structure rythmique très lourde et des basses glissantes...</p>

    <div id="paywall" class="box">
        <h3>🛑 Article Verrouillé</h3>
        <p>Débloquez ce contenu proprement pour seulement 1$.</p>
        <button class="btn" onclick="clicBouton()">⚡ Débloquer avec OneClick</button>
    </div>

    <p id="texte-secret" class="blur">
        <strong>LE SECRET DU MIXAGE :</strong> Pour que les basses 808 ne saturent pas la voix, appliquez un sidechain léger entre la piste de la voix principale et la fréquence de la basse à 90Hz.
    </p>

    <div class="dashboard">
        <h3>📊 NOTRE SERVEUR EN DIRECT :</h3>
        <p>• Solde Utilisateur : <span id="solde-user">{{ solde_user }}</span>$</p>
        <p>• Solde Créateur : <span id="solde-creator">{{ solde_creator }}</span>$</p>
        <p>• 💰 NOS REVENUS (10%) : <span id="nos-revenus">{{ nos_revenus }}</span>$</p>
    </div>

    <script>
        function clicBouton() {
            // On envoie un signal secret à notre serveur Python
            fetch('/api/clic')
                .then(response => response.json())
                .then(data => {
                    if(data.success) {
                        // Si Python dit OK, on met à jour l'écran en direct
                        document.getElementById('paywall').style.display = 'none';
                        document.getElementById('texte-secret').className = '';
                        
                        // On met à jour les chiffres du business en direct
                        document.getElementById('solde-user').innerText = data.solde_user;
                        document.getElementById('solde-creator').innerText = data.solde_creator;
                        document.getElementById('nos-revenus').innerText = data.nos_revenus;
                    } else {
                        alert(data.message);
                    }
                });
        }
    </script>
</body>
</html>
"""

@app.route('/')
def home():
    # Quand on ouvre la page, on y injecte les montants actuels
    return render_template_string(PAGE_WEB, solde_user=f"{SOLDE_UTILISATEUR:.2f}", solde_creator=f"{SOLDE_CREATEUR:.2f}", nos_revenus=f"{NOS_COMMISSIONS:.2f}")

@app.route('/api/clic')
def encaisser_clic():
    global SOLDE_UTILISATEUR, SOLDE_CREATEUR, NOS_COMMISSIONS
    
    if SOLDE_UTILISATEUR >= 1.0:
        SOLDE_UTILISATEUR -= 1.0
        NOS_COMMISSIONS += 0.10
        SOLDE_CREATEUR += 0.90
        
        return jsonify({
            "success": True,
            "solde_user": f"{SOLDE_UTILISATEUR:.2f}",
            "solde_creator": f"{SOLDE_CREATEUR:.2f}",
            "nos_revenus": f"{NOS_COMMISSIONS:.2f}"
        })
    else:
        return jsonify({"success": False, "message": "Solde insuffisant ! Rechargez 10$."})

if __name__ == '__main__':
    app.run(debug=True)