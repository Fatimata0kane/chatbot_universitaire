# -*- coding: utf-8 -*-
"""
Actions personnalisées du chatbot universitaire.
Ce serveur d'actions tourne dans un conteneur Docker séparé
et communique avec le serveur Rasa via HTTP (port 5055).
"""

from typing import Any, Dict, List, Text

from rasa_sdk import Action, Tracker
from rasa_sdk.executor import CollectingDispatcher

# Base de connaissances simple des filières
FILIERES: Dict[Text, Text] = {
    "informatique": (
        "💻 Filière Informatique : licence en 3 ans (algorithmique, bases de "
        "données, développement web, réseaux). Débouchés : développeur, "
        "administrateur systèmes, poursuite en Master Génie Logiciel ou Data Science."
    ),
    "mathématiques": (
        "📐 Filière Mathématiques : licence en 3 ans (analyse, algèbre, "
        "probabilités, statistiques). Débouchés : enseignement, actuariat, "
        "Master en mathématiques appliquées."
    ),
    "physique": (
        "⚛️ Filière Physique : licence en 3 ans (mécanique, électromagnétisme, "
        "physique quantique). Débouchés : recherche, énergie, instrumentation."
    ),
    "économie": (
        "📊 Filière Économie et Gestion : licence en 3 ans (micro/macroéconomie, "
        "comptabilité, management). Débouchés : banque, finance, audit, "
        "Master Finance."
    ),
    "droit": (
        "⚖️ Filière Droit : licence en 3 ans (droit public, droit privé, droit "
        "des affaires). Débouchés : avocat, notaire, juriste d'entreprise, "
        "concours administratifs."
    ),
    "biologie": (
        "🧬 Filière Biologie : licence en 3 ans (biologie cellulaire, génétique, "
        "écologie). Débouchés : laboratoires, agroalimentaire, santé, recherche."
    ),
}


class ActionInfoFiliere(Action):
    """Renvoie les informations détaillées d'une filière demandée."""

    def name(self) -> Text:
        return "action_info_filiere"

    def run(
        self,
        dispatcher: CollectingDispatcher,
        tracker: Tracker,
        domain: Dict[Text, Any],
    ) -> List[Dict[Text, Any]]:

        filiere = tracker.get_slot("filiere")

        if filiere and filiere.lower() in FILIERES:
            dispatcher.utter_message(text=FILIERES[filiere.lower()])
        else:
            # Aucune filière précisée : on affiche la liste générale
            dispatcher.utter_message(response="utter_filieres")

        return []
