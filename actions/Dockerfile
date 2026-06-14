# ============================================================
# Dockerfile — Serveur d'actions personnalisées (rasa-sdk)
# ============================================================
FROM rasa/rasa-sdk:3.6.2

WORKDIR /app

# Copie du code des actions personnalisées
COPY actions.py ./actions/actions.py

USER 1001

# Port du serveur d'actions
EXPOSE 5055

CMD ["start", "--actions", "actions"]
