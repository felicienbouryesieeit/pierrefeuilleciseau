# Image légère officielle Python
FROM python:3.11-slim

# Répertoire de travail
WORKDIR /app

# Copier le fichier
COPY pierrefeuilleciseau.py .

# Installer les dépendances (si besoin)
RUN pip install flask

# Exposer le port
EXPOSE 5000

# Commande d'exécution
CMD ["python", "pierrefeuilleciseau.py"]