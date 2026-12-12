"""Constantes métier partagées par l'application."""

QUOTE_STATUSES = {
    "nouveau": "Nouveau",
    "en_cours": "En cours",
    "traite": "Traité",
    "clos": "Clos",
}

VISIT_STATUSES = {
    "en_attente": "En attente",
    "confirmee": "Confirmée",
    "refusee": "Refusée",
    "a_reprogrammer": "À reprogrammer",
}

PROJECT_STATUSES = {
    "termine": "Terminé",
    "en_cours": "En cours",
}

SERVICE_CATEGORIES = [
    "Gros œuvre",
    "Second œuvre",
    "Travaux publics et VRD",
    "Rénovation et finitions",
    "Études, plans et devis",
]

PROJECT_CATEGORIES = [
    "Bâtiment",
    "Travaux publics",
    "Rénovation",
    "Études",
]

TIME_SLOTS = [
    "Matin (8h–12h)",
    "Après-midi (12h–17h)",
    "Journée entière",
    "À convenir",
]

BUDGETS = [
    "À définir",
    "Moins de 1 000 000 FCFA",
    "1 000 000 – 5 000 000 FCFA",
    "5 000 000 – 20 000 000 FCFA",
    "Plus de 20 000 000 FCFA",
]

ROLES = {
    "admin": "Administrateur",
    "gestionnaire": "Gestionnaire contenu / commercial",
}
