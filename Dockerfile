# ============================================================
# Dockerfile — Serveur Rasa (chatbot universitaire)
# Image officielle Rasa avec toutes les dépendances NLU
# ============================================================
FROM rasa/rasa:3.6.20-full

# Répertoire de travail dans le conteneur
WORKDIR /app

# Copie des fichiers du projet (config, domain, data, endpoints...)
USER root
COPY config.yml domain.yml endpoints.yml credentials.yml ./
COPY data ./data

# Entraînement du modèle au moment de la construction de l'image
# => l'image produite est autonome et portable
RUN rasa train --fixed-model-name modele-universitaire

# Retour à l'utilisateur non-root (bonne pratique de sécurité)
USER 1001

# Port exposé par le serveur Rasa
EXPOSE 5005

# Lancement du serveur avec l'API REST activée et CORS ouvert
# pour autoriser l'interface web à communiquer avec le bot
ENTRYPOINT ["rasa"]
CMD ["run", "--enable-api", "--cors", "*", "--port", "5005"]
