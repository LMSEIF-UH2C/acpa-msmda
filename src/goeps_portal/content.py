"""Content of the GoEPS portal (go-eps.space), in French, Arabic and English.

Extending the portal: add an application to APPS or open a space by giving it links in SPACES.
A space without links is shown as « À venir » (coming soon): no fictitious feature and no
institutional affiliation is claimed for it.
"""

LANGUAGES = ('fr', 'ar', 'en')
DEFAULT_LANGUAGE = 'fr'
RTL = {'ar'}
LANGUAGE_NAMES = {'fr': 'Français', 'ar': 'العربية', 'en': 'English'}

TEXT = {
    'fr': {
        'title': 'L’EPS pour tous',
        'subtitle': 'Enseigner, apprendre, pratiquer, rechercher et innover.',
        'description': 'Plateforme numérique de l’éducation physique et sportive.',
        'skip': 'Aller au contenu',
        'language': 'Langue',
        'theme': 'Thème',
        'theme_light': 'Clair',
        'theme_dark': 'Sombre',
        'theme_auto': 'Automatique',
        'spaces': 'Espaces',
        'apps': 'Applications disponibles',
        'soon': 'À venir',
        'access': 'Accès',
        'open': 'Ouvrir',
        'footer': 'Les espaces marqués « À venir » ne proposent encore aucun service.',
        'not_found': 'Page introuvable',
        'home': 'Retour à l’accueil',
        'meta': 'GoEPS, plateforme numérique de l’éducation physique et sportive : enseigner, apprendre, pratiquer, rechercher et innover.',
    },
    'ar': {
        'title': 'التربية البدنية للجميع',
        'subtitle': 'التدريس والتعلّم والممارسة والبحث والابتكار.',
        'description': 'منصة رقمية للتربية البدنية والرياضية.',
        'skip': 'الانتقال إلى المحتوى',
        'language': 'اللغة',
        'theme': 'المظهر',
        'theme_light': 'فاتح',
        'theme_dark': 'داكن',
        'theme_auto': 'تلقائي',
        'spaces': 'الفضاءات',
        'apps': 'التطبيقات المتاحة',
        'soon': 'قريبًا',
        'access': 'الولوج',
        'open': 'فتح',
        'footer': 'الفضاءات التي تحمل عبارة « قريبًا » لا تقدّم أي خدمة بعد.',
        'not_found': 'الصفحة غير موجودة',
        'home': 'العودة إلى الصفحة الرئيسية',
        'meta': 'GoEPS، منصة رقمية للتربية البدنية والرياضية: التدريس والتعلّم والممارسة والبحث والابتكار.',
    },
    'en': {
        'title': 'PE for all',
        'subtitle': 'Teach, learn, practise, research and innovate.',
        'description': 'Digital platform for physical education and sport.',
        'skip': 'Skip to content',
        'language': 'Language',
        'theme': 'Theme',
        'theme_light': 'Light',
        'theme_dark': 'Dark',
        'theme_auto': 'Automatic',
        'spaces': 'Spaces',
        'apps': 'Available applications',
        'soon': 'Coming soon',
        'access': 'Access',
        'open': 'Open',
        'footer': 'Spaces marked “Coming soon” do not offer any service yet.',
        'not_found': 'Page not found',
        'home': 'Back to home',
        'meta': 'GoEPS, digital platform for physical education and sport: teach, learn, practise, research and innovate.',
    },
}

# Applications currently online. The order is the display order.
APPS = [
    {
        'id': 'acpa-v3',
        'name': 'ACPA/MSMDA V3',
        'url': 'https://v3.go-eps.space',
        'version': 'v0.3.0',
        'description': {
            'fr': 'Conception de séances d’EPS et catalogue documentaire de technologies.',
            'ar': 'تصميم حصص التربية البدنية وفهرس توثيقي للتكنولوجيات.',
            'en': 'PE lesson design and documentary catalogue of technologies.',
        },
    },
    {
        'id': 'acpa-v2',
        'name': 'ACPA/MSMDA V2',
        'url': 'https://v2.go-eps.space',
        'version': 'v0.2.0',
        'description': {
            'fr': 'Version précédente de l’application ACPA/MSMDA.',
            'ar': 'النسخة السابقة من تطبيق ACPA/MSMDA.',
            'en': 'Previous version of the ACPA/MSMDA application.',
        },
    },
    {
        'id': 'endurance',
        'name': 'EPS Endurance',
        'url': 'https://endurance.go-eps.space',
        'version': None,
        'description': {
            'fr': 'Projet individuel de course d’endurance : évaluation, cinq séances guidées et bilan.',
            'ar': 'مشروع فردي في جري التحمل: تقويم وخمس حصص موجَّهة وحصيلة.',
            'en': 'Individual endurance running project: assessment, five guided sessions and review.',
        },
    },
]

# The six spaces. 'apps' lists the applications already reachable from a space; an empty list
# means the space is not operational yet and is shown as « À venir ».
SPACES = [
    {'id': 'teachers', 'icon': 'teach', 'apps': ['acpa-v3', 'endurance'],
     'name': {'fr': 'Enseignants', 'ar': 'الأساتذة', 'en': 'Teachers'},
     'description': {'fr': 'Préparation, enseignement et évaluation', 'ar': 'الإعداد والتدريس والتقويم', 'en': 'Preparation, teaching and assessment'}},
    {'id': 'pupils', 'icon': 'learn', 'apps': ['endurance'],
     'name': {'fr': 'Élèves', 'ar': 'التلاميذ', 'en': 'Pupils'},
     'description': {'fr': 'Apprentissage, progression et suivi', 'ar': 'التعلّم والتقدّم والتتبّع', 'en': 'Learning, progress and follow-up'}},
    {'id': 'school-sport', 'icon': 'trophy', 'apps': [],
     'name': {'fr': 'Sport scolaire', 'ar': 'الرياضة المدرسية', 'en': 'School sport'},
     'description': {'fr': 'Compétitions et organisation', 'ar': 'المنافسات والتنظيم', 'en': 'Competitions and organisation'}},
    {'id': 'research', 'icon': 'lab', 'apps': [],
     'name': {'fr': 'Recherche', 'ar': 'البحث', 'en': 'Research'},
     'description': {'fr': 'Laboratoire et analyses scientifiques', 'ar': 'المختبر والتحليلات العلمية', 'en': 'Laboratory and scientific analyses'}},
    {'id': 'institutions', 'icon': 'building', 'apps': [],
     'name': {'fr': 'Institutions', 'ar': 'المؤسسات', 'en': 'Institutions'},
     'description': {'fr': 'Ministère, académies et directions', 'ar': 'الوزارة والأكاديميات والمديريات', 'en': 'Ministry, academies and directorates'}},
    {'id': 'inspection', 'icon': 'compass', 'apps': [],
     'name': {'fr': 'Inspection', 'ar': 'التفتيش', 'en': 'Inspection'},
     'description': {'fr': 'Accompagnement et pilotage pédagogique', 'ar': 'المواكبة والقيادة التربوية', 'en': 'Pedagogical support and steering'}},
]
