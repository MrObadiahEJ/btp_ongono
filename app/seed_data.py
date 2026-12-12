"""Contenus initiaux du site.

Les catégories de services et le slogan proviennent du cahier des charges
fourni par le client. Les coordonnées sont des valeurs de travail à remplacer
dans l'administration. Les réalisations sont explicitement marquées comme
illustrations de démonstration (`is_demo = 1`).
"""

SEED_SETTINGS = {
    "company_name": "Cameroun BTP Ongono",
    "slogan": "Construire durable, livrer fiable.",
    "phone": "+237651642908",
    "phone_display": "+237 6 51 64 29 08",
    "whatsapp": "237651642908",
    "whatsapp_message": (
        "Bonjour Cameroun BTP Ongono, je souhaite obtenir des informations "
        "sur vos services."
    ),
    "email": "contact@btp-ongono.cm",
    "address": "Yaoundé, Cameroun — adresse exacte à confirmer",
    "hours": "Lundi – Vendredi : 8h – 17h · Samedi : 8h – 12h",
    "map_url": "https://www.google.com/maps/search/?api=1&query=Yaound%C3%A9%2C+Cameroun",
    "map_label": "Ouvrir la localisation dans Maps",
    "notify_email": "contact@btp-ongono.cm",
    "about_history": (
        "Cameroun BTP Ongono est une entreprise camerounaise intervenant dans "
        "le bâtiment et les travaux publics. De la fondation aux finitions, "
        "l'entreprise accompagne particuliers, entreprises et institutions "
        "dans la réalisation de leurs projets de construction, de rénovation "
        "et d'aménagement.\n\n"
        "Cette présentation est un contenu de travail : l'historique exact, "
        "les dates et les références administratives seront complétés avec les "
        "informations validées par le client."
    ),
    "about_mission": (
        "Construire des ouvrages fiables, lisibles et durables, en tenant les "
        "engagements de délai et de budget, et en gardant une communication "
        "claire à chaque étape du chantier."
    ),
    "about_values": (
        "Rigueur technique\n"
        "Transparence sur les coûts et les délais\n"
        "Respect des normes de construction\n"
        "Sécurité des équipes et des usagers\n"
        "Proximité avec le maître d'ouvrage"
    ),
    "about_team": (
        "Une équipe de professionnels du bâtiment et des travaux publics "
        "réunit conducteurs de travaux, maçons, électriciens, plombiers et "
        "finisseurs. Les noms, fonctions et photographies publiables seront "
        "ajoutés après validation par le client."
    ),
    "intervention_areas": "Yaoundé et environs · autres régions sur étude",
    "seo_description": (
        "Cameroun BTP Ongono : construction, gros œuvre, second œuvre, travaux "
        "publics, rénovation et études. Demandez un devis ou une visite de "
        "chantier à Yaoundé et au Cameroun."
    ),
    "legal_updated": "Décembre 2026",
    "facebook": "",
    "linkedin": "",
}

SEED_SERVICES = [
    {
        "slug": "gros-oeuvre",
        "title": "Gros œuvre",
        "category": "Gros œuvre",
        "short_description": (
            "Fondations, terrassement, élévation, dallage et maçonnerie : la "
            "structure de votre ouvrage, réalisée avec rigueur."
        ),
        "long_description": (
            "Le gros œuvre constitue la base de tout bâtiment durable. Nous "
            "intervenons depuis la préparation du terrain jusqu'à la pose des "
            "éléments structurels, en respectant les plans, les règles de "
            "l'art et les contraintes du site.\n\n"
            "Chaque étape est contrôlée avant de passer à la suivante : "
            "implantation, fouilles, ferraillage, coulage et élévation. Le "
            "conducteur de travaux vous tient informé de l'avancement et des "
            "éventuels ajustements."
        ),
        "features": (
            "Terrassement et préparation du terrain\n"
            "Fondations et semelles\n"
            "Élévation des murs et poteaux\n"
            "Dallage et planchers\n"
            "Maçonnerie générale"
        ),
        "image": "/static/img/service-gros-oeuvre.svg",
        "sort_order": 1,
    },
    {
        "slug": "second-oeuvre",
        "title": "Second œuvre",
        "category": "Second œuvre",
        "short_description": (
            "Électricité, plomberie, carrelage, peinture et menuiserie : les "
            "finitions techniques qui rendent un bâtiment habitable."
        ),
        "long_description": (
            "Le second œuvre regroupe les installations et finitions qui "
            "transforment une structure en espace de vie ou de travail. Nous "
            "coordonnons les corps d'état pour éviter les reprises et les "
            "retards.\n\n"
            "Les réseaux électriques et sanitaires sont posés selon les "
            "besoins réels de l'usage, puis contrôlés avant les travaux de "
            "fermeture et de finition."
        ),
        "features": (
            "Installations électriques\n"
            "Plomberie et sanitaires\n"
            "Carrelage et revêtements\n"
            "Peinture et enduits\n"
            "Menuiserie bois et aluminium"
        ),
        "image": "/static/img/service-second-oeuvre.svg",
        "sort_order": 2,
    },
    {
        "slug": "travaux-publics-vrd",
        "title": "Travaux publics et VRD",
        "category": "Travaux publics et VRD",
        "short_description": (
            "Voirie, aménagement extérieur, réseaux et assainissement : des "
            "infrastructures pensées pour durer."
        ),
        "long_description": (
            "Nous réalisons des travaux de voirie et de raccordement pour des "
            "projets publics ou privés : accès, plateformes, réseaux divers et "
            "ouvrages d'assainissement.\n\n"
            "La phase d'étude prend en compte le terrain, l'écoulement des "
            "eaux et les usages prévus afin de limiter l'entretien futur."
        ),
        "features": (
            "Voirie et accès\n"
            "Aménagement extérieur\n"
            "Réseaux d'eau et d'électricité\n"
            "Assainissement et drainage\n"
            "Ouvrages en béton"
        ),
        "image": "/static/img/service-vrd.svg",
        "sort_order": 3,
    },
    {
        "slug": "renovation-finitions",
        "title": "Rénovation et finitions",
        "category": "Rénovation et finitions",
        "short_description": (
            "Réhabilitation, modernisation, réparation et finitions soignées "
            "pour donner une nouvelle vie à vos espaces."
        ),
        "long_description": (
            "Rénover demande de comprendre l'existant avant de transformer. "
            "Nous évaluons l'état du bâtiment, proposons les interventions "
            "nécessaires et réalisons les travaux par phases pour limiter la "
            "gêne.\n\n"
            "Réhabilitation lourde ou simple rafraîchissement, l'objectif reste "
            "le même : un résultat propre, fonctionnel et conforme."
        ),
        "features": (
            "Réhabilitation de bâtiments\n"
            "Modernisation des espaces\n"
            "Réparations et reprises\n"
            "Finitions intérieures et extérieures\n"
            "Aménagements sur mesure"
        ),
        "image": "/static/img/service-renovation.svg",
        "sort_order": 4,
    },
    {
        "slug": "etudes-plans-devis",
        "title": "Études, plans et devis",
        "category": "Études, plans et devis",
        "short_description": (
            "Études techniques, plans et estimation des coûts pour préparer "
            "votre projet avant les travaux."
        ),
        "long_description": (
            "Un projet bien préparé coûte moins cher et se déroule mieux. Nous "
            "vous aidons à clarifier le programme, à produire les plans "
            "nécessaires et à estimer les coûts par lot.\n\n"
            "Le devis détaille les prestations prévues et les hypothèses "
            "retenues. Il sert de base de discussion avant l'engagement des "
            "travaux."
        ),
        "features": (
            "Études techniques préliminaires\n"
            "Plans de construction\n"
            "Estimation des coûts\n"
            "Préparation du devis\n"
            "Conseil sur les choix de matériaux"
        ),
        "image": "/static/img/service-etudes.svg",
        "sort_order": 5,
    },
]

SEED_PROJECTS = [
    {
        "slug": "exemple-immeuble-residentiel",
        "title": "Exemple — Immeuble résidentiel R+2",
        "category": "Bâtiment",
        "location": "Yaoundé (exemple)",
        "period": "2025",
        "status": "termine",
        "description": (
            "Fiche de démonstration. Cette réalisation illustre le type de "
            "projet présenté dans le portfolio : un immeuble résidentiel de "
            "trois niveaux, du terrassement aux finitions.\n\n"
            "Elle sera remplacée par une réalisation authentique avec "
            "photographies, lieu, période et autorisation de publication "
            "fournies par le client."
        ),
        "image": "/static/img/project-1.svg",
        "is_demo": 1,
    },
    {
        "slug": "exemple-voirie-assainissement",
        "title": "Exemple — Voirie et assainissement",
        "category": "Travaux publics",
        "location": "Région du Centre (exemple)",
        "period": "2025",
        "status": "en_cours",
        "description": (
            "Fiche de démonstration. Ce projet illustre des travaux de voirie, "
            "de drainage et d'aménagement extérieur.\n\n"
            "Contenu à remplacer par un chantier réel dûment autorisé à la "
            "publication."
        ),
        "image": "/static/img/project-2.svg",
        "is_demo": 1,
    },
    {
        "slug": "exemple-rehabilitation-local",
        "title": "Exemple — Réhabilitation d'un local commercial",
        "category": "Rénovation",
        "location": "Douala (exemple)",
        "period": "2024",
        "status": "termine",
        "description": (
            "Fiche de démonstration. Réhabilitation d'un local commercial : "
            "reprise des sols, réseaux, peinture et aménagement intérieur.\n\n"
            "Contenu à remplacer par une réalisation réelle et ses photos."
        ),
        "image": "/static/img/project-3.svg",
        "is_demo": 1,
    },
]
