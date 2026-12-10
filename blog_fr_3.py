# Французька версія, порція 3: хаби «Étirements», «En plein air», «Respiration» та 5 статей, що лишалися. Доповнює словники з blog_fr.py.
from blog_fr import HUB_FR, POSTS_FR

HUB_FR["stretching"] = {
 "nav": "Étirements",
 "title": "Étirements et souplesse : grand écart, retour au calme, routines | Tonn",
 "desc": "Guides pratiques d'étirements : améliorer sa souplesse en 30 jours, le grand écart, s'étirer après l'entraînement, le retour au calme et le soin du dos.",
 "h1": "Étirements et souplesse : tous les guides",
 "intro": ["La souplesse s'améliore par une pratique régulière et patiente plutôt que par des étirements extrêmes. Ces guides montrent comment s'échauffer, quels étirements comptent le plus et à quelle fréquence pratiquer, d'un plan simple de 30 jours jusqu'au grand écart facial et latéral.",
           "Étirez-vous jusqu'à une légère tension, jamais jusqu'à la douleur, et respirez lentement. Des muscles chauds s'étirent plus loin et avec moins de risque : étirez-vous donc après un court échauffement ou un entraînement."],
 "groups": ["Souplesse et grand écart", "Autour de vos entraînements et pour le dos"],
 "app_h": "Étirez-vous avec une appli",
 "app_p": "TonnYog est une appli de yoga hors ligne pour Android avec des programmes de 30 jours, une pratique guidée par la voix, un guide des postures illustré et un créateur de routines personnelles.",
}

HUB_FR["outdoor"] = {
 "nav": "En plein air",
 "title": "Entraînement en plein air : barre de traction, pas, course pour débutants | Tonn",
 "desc": "Guides pratiques pour s'entraîner dehors : barre de traction et barres parallèles, pas quotidiens, course par intervalles et échauffement avant de courir.",
 "h1": "Entraînement en plein air : tous les guides",
 "intro": ["Les parcs, les cours et les rues sont une salle de sport gratuite. Ces guides vous aident à débuter à la barre de traction et aux barres parallèles, à choisir un objectif de pas quotidien, à progresser en course par intervalles et à bien vous échauffer.",
           "Vérifiez le matériel avant de l'utiliser, portez des chaussures adaptées et augmentez la charge progressivement."],
 "groups": ["Barres et poids du corps", "Marche et course"],
 "app_h": "S'entraîner dehors avec une appli",
 "app_p": "TonnWorkout est en développement. L'appli proposera des programmes à la barre de traction et aux barres parallèles, des échauffements avant la course, des objectifs quotidiens de pas et de distance et un graphique sur 14 jours.",
}

HUB_FR["breathing"] = {
 "nav": "Respiration",
 "title": "Respiration et méditation : techniques pour le calme et le sommeil | Tonn",
 "desc": "Guides pratiques sur les exercices de respiration et la méditation : quatre techniques simples, un cercle de respiration guidée, une pause anti-stress de 3 minutes, respirer avant de dormir et la méditation pour débutants.",
 "h1": "Respiration et méditation : tous les guides",
 "intro": ["Un souffle lent et régulier signale au système nerveux que vous êtes en sécurité, c'est pourquoi les exercices de respiration sont appréciés pour se détendre, avant de dormir et dans les moments stressants. Ces guides vous proposent des techniques simples à essayer en quelques minutes, ainsi qu'une douce introduction à la méditation.",
           "Ne forcez jamais : le souffle doit paraître facile et silencieux. Si un exercice vous donne des vertiges ou une gêne, revenez à une respiration normale. Ces pratiques favorisent la détente et ne sont pas un traitement médical."],
 "groups": ["Techniques de respiration", "Méditation"],
 "app_h": "Respiration et méditation avec une appli",
 "app_p": "TonnYog est une appli de yoga hors ligne pour Android avec des programmes de 30 jours, une pratique guidée par la voix, un guide des postures illustré et un créateur de routines personnelles.",
}

POSTS_FR["pull-up-bar-and-parallel-bars-for-beginners"] = {
 "title": "Barre de traction et barres parallèles pour débutants : par où commencer",
 "desc": "Comment débuter à la barre de traction et aux barres parallèles : variantes plus faciles, premier plan et erreurs courantes à éviter.",
 "body": """
<p>Les barres en plein air sont l'une des formes de musculation les plus accessibles. Vous n'avez pas besoin de réussir une traction complète dès le premier jour : il existe des étapes plus faciles qui y mènent.</p>
<h2>Tractions : d'abord les options plus faciles</h2>
<ul>
<li><strong>Suspension à la barre :</strong> suspendez-vous 10 à 30 secondes pour développer la poigne et la force des épaules.</li>
<li><strong>Tractions négatives :</strong> sautez en position haute et descendez lentement en 3 à 5 secondes.</li>
<li><strong>Tractions assistées :</strong> utilisez un élastique ou gardez les pieds sur un appui bas.</li>
<li><strong>Tractions australiennes</strong> sous une barre basse.</li>
</ul>
[[m_pullup.jpg|Tractions à la barre]]
<h2>Barres parallèles</h2>
<ul>
<li><strong>Maintien en appui :</strong> tenez le corps au-dessus des barres, bras tendus, 10 à 20 secondes.</li>
<li><strong>Dips négatifs :</strong> descendez lentement, puis remontez en vous aidant des pieds ou en sautant.</li>
<li><strong>Dips sur banc</strong> comme étape plus facile.</li>
</ul>
[[p_dip.jpg|Dips aux barres parallèles]]
<h2>Un premier plan hebdomadaire</h2>
<ul>
<li>Deux ou trois séances par semaine avec un jour de repos entre elles.</li>
<li>3 séries de 3 à 5 répétitions négatives de chaque exercice, plus un maintien.</li>
<li>Ajoutez une répétition par semaine quand le niveau précédent vous semble facile.</li>
</ul>
<h2>Sécurité</h2>
<ul>
<li>Vérifiez que la barre est stable et la surface sèche.</li>
<li>Échauffez les épaules et les poignets.</li>
<li>Ne donnez pas d'à-coups avec le corps ; contrôlez le mouvement.</li>
</ul>
<p>L'appli TonnWorkout, en développement, comprend des programmes à la barre de traction et aux barres parallèles pour l'entraînement en plein air.</p>
""",
}

POSTS_FR["how-many-steps-per-day"] = {
 "title": "Combien de pas par jour faut-il et comment les compter",
 "desc": "Combien de pas par jour constituent un bon objectif, comment les augmenter progressivement et comment suivre les pas et la distance.",
 "body": """
<p>La marche est l'exercice le plus facile à intégrer dans une journée. On cite souvent l'objectif de 10 000 pas, mais c'est un chiffre rond pratique, pas une règle. Les études suggèrent que les bienfaits pour la santé commencent bien en dessous et que davantage de pas aide en général jusqu'à un certain point.</p>
<h2>Choisir son objectif</h2>
<ul>
<li><strong>Départ sédentaire :</strong> mesurez votre moyenne actuelle sur une semaine et ajoutez 1 000 pas.</li>
<li><strong>Santé générale :</strong> environ 7 000 à 10 000 pas par jour est un objectif raisonnable pour beaucoup d'adultes.</li>
<li><strong>Perte de poids ou forme :</strong> un chiffre plus élevé associé à de l'exercice et à de bonnes habitudes alimentaires.</li>
</ul>
<h2>Des façons d'ajouter des pas</h2>
<ul>
<li>Marchez 10 minutes après chaque repas.</li>
<li>Descendez un arrêt plus tôt ou garez-vous plus loin.</li>
<li>Passez vos appels en marchant.</li>
<li>Prenez les escaliers au lieu de l'ascenseur.</li>
</ul>
[[m_lunge.jpg|Les fentes développent la force des jambes qui aide à marcher davantage]]
<h2>Suivez les pas et la distance</h2>
<p>Un téléphone ou une montre compte les pas ; un total hebdomadaire est plus utile qu'une seule journée. Notez aussi la distance si vous courez ou randonnez, et observez votre tendance sur 14 jours.</p>
<h2>Écoutez votre corps</h2>
<p>Augmentez progressivement, portez des chaussures confortables et reposez-vous en cas de douleur aux articulations ou aux pieds. Si vous avez un problème de santé, demandez à votre médecin quel niveau est sûr.</p>
<p>L'appli TonnWorkout, en développement, propose des objectifs quotidiens de pas et de distance, la saisie manuelle pour n'importe quel jour et un graphique sur 14 jours.</p>
""",
}

POSTS_FR["interval-running-for-beginners"] = {
 "title": "Course par intervalles pour débutants : votre premier mois",
 "desc": "Un plan d'intervalles course-marche pour débutants sur les quatre premières semaines : comment commencer, progresser et éviter les blessures.",
 "body": """
<p>Si vous n'avez jamais couru, ou pas depuis longtemps, alterner course et marche est la façon la plus sûre de commencer. Cela développe l'endurance sans surcharger les articulations ni les tendons.</p>
<h2>Avant de commencer</h2>
<ul>
<li>Portez des chaussures de course bien ajustées.</li>
<li>Choisissez si possible une surface plate et souple.</li>
<li>Marchez d'abord cinq minutes d'un bon pas.</li>
<li>Courez à une allure qui vous permet encore de parler en phrases courtes.</li>
</ul>
<h2>Plan sur quatre semaines (trois séances par semaine)</h2>
<ul>
<li><strong>Semaine 1 :</strong> 1 minute de course, 2 minutes de marche, 8 fois.</li>
<li><strong>Semaine 2 :</strong> 2 minutes de course, 2 minutes de marche, 6 fois.</li>
<li><strong>Semaine 3 :</strong> 3 minutes de course, 2 minutes de marche, 5 fois.</li>
<li><strong>Semaine 4 :</strong> 5 minutes de course, 1 à 2 minutes de marche, 4 fois.</li>
</ul>
<p>Reposez-vous ou marchez les autres jours. Si une semaine vous paraît trop dure, refaites-la avant de passer à la suivante.</p>
[[m_jumpsquat.jpg|Les squats sautés développent la puissance des jambes pour la course]]
<h2>Soutenez votre course</h2>
<ul>
<li>Renforcez les jambes et le tronc deux fois par semaine avec des squats, des fentes et des planches.</li>
<li>Étirez-vous après chaque sortie.</li>
<li>N'augmentez pas la durée totale de plus d'environ 10 % par semaine.</li>
</ul>
<h2>Signes d'alerte</h2>
<p>Une douleur vive, une douleur qui s'aggrave pendant la course ou qui dure plusieurs jours sont des raisons de s'arrêter et de se reposer. Consultez un médecin si elle persiste.</p>
<p>L'appli TonnWorkout, en développement, comprend des programmes rapides de course par intervalles, d'échauffement avant la course et de retour au calme.</p>
""",
}

POSTS_FR["warm-up-before-running-and-cool-down"] = {
 "title": "Échauffement avant la course et retour au calme après : une routine simple",
 "desc": "Un échauffement de 5 minutes avant de courir et un retour au calme de 5 minutes après : les exercices, l'ordre et leur utilité.",
 "body": """
<p>Un bon échauffement prépare les muscles, les articulations et le cœur à l'effort, tandis que le retour au calme ramène le corps au repos et favorise la souplesse. Ensemble, ils prennent une dizaine de minutes et peuvent réduire le risque d'inconfort.</p>
<h2>Échauffement (5 minutes)</h2>
<ol>
<li><strong>Marche rapide (2 minutes)</strong> pour augmenter progressivement la fréquence cardiaque.</li>
<li><strong>Balancements de jambes (10 de chaque côté)</strong> vers l'avant et sur les côtés.</li>
<li><strong>Fentes marchées (10 à 12)</strong> pour ouvrir les hanches.</li>
<li><strong>Cercles des chevilles et des hanches</strong> pour la mobilité des articulations.</li>
<li><strong>Petit footing</strong> pendant la dernière minute.</li>
</ol>
[[lunge.jpg|Fente basse, une ouverture douce des hanches]]
<p>Gardez les longs étirements statiques pour après la course. Avant, choisissez des mouvements dynamiques.</p>
<h2>Retour au calme (5 minutes)</h2>
<ol>
<li><strong>Marche lente (2 à 3 minutes)</strong> jusqu'à ce que la respiration s'apaise.</li>
<li><strong>Étirement des mollets</strong> 30 secondes de chaque côté.</li>
<li><strong>Étirement des quadriceps</strong> 30 secondes de chaque côté.</li>
<li><strong>Étirements des ischio-jambiers et des hanches</strong> 30 secondes chacun.</li>
</ol>
[[quadwall.jpg|Étirement du quadriceps debout au mur]]
[[calfwall.jpg|Étirement du mollet au mur]]
<h2>Erreurs courantes</h2>
<ul>
<li>Partir à pleine vitesse avec des muscles froids.</li>
<li>S'arrêter net après une course difficile et s'asseoir aussitôt.</li>
<li>Sauter la routine pour les sorties courtes ; c'est justement là qu'elle est le plus facile à faire.</li>
</ul>
<p>L'appli TonnWorkout, en développement, propose des programmes tout prêts d'échauffement et de retour au calme pour la course.</p>
""",
}

POSTS_FR["why-offline-fitness-apps-are-better"] = {
 "title": "Pourquoi les applis de fitness hors ligne sont plus pratiques",
 "desc": "Les avantages des applis de fitness hors ligne : pas besoin d'internet, meilleure confidentialité, aucune interruption et moins de données et de batterie consommées.",
 "body": """
<p>Beaucoup d'applis de fitness exigent une connexion permanente, un compte et un abonnement. Les applis hors ligne adoptent une autre approche : tout ce qu'il vous faut est sur votre appareil. Voici pourquoi c'est pratique.</p>
<h2>Avantages des applis hors ligne</h2>
<ul>
<li><strong>Fonctionnent partout.</strong> À la maison, au parc, dans l'avion ou là où le réseau est faible.</li>
<li><strong>Aucune interruption.</strong> Pas de vidéos qui chargent sans fin, pas d'échec de chargement et, dans une appli bien conçue, pas de publicités entre les exercices.</li>
<li><strong>Confidentialité.</strong> Vos entraînements et votre poids peuvent rester sur votre téléphone, pas sur le serveur d'une entreprise.</li>
<li><strong>Économie de données et de batterie.</strong> Pas de streaming, pas de synchronisation permanente en arrière-plan.</li>
<li><strong>Pas de barrière du compte.</strong> Vous pouvez commencer immédiatement.</li>
</ul>
[[m_squat.jpg|Des instructions d'exercices enregistrées sur l'appareil]]
<h2>Ce qu'il faut rechercher</h2>
<ul>
<li>Tous les exercices et images inclus dans l'appli, et non diffusés en ligne.</li>
<li>Des instructions vocales ou écrites qui fonctionnent sans internet.</li>
<li>Un suivi local de la progression avec historique et graphiques.</li>
<li>La possibilité de partager ou de sauvegarder des programmes dans un fichier.</li>
</ul>
<h2>Les compromis</h2>
<p>Les applis hors ligne n'offrent généralement ni synchronisation dans le cloud ni fil social. Si vous changez de téléphone, vérifiez comment fonctionne la sauvegarde.</p>
<h2>L'approche Tonn</h2>
<p>Toutes les applis Tonn sont conçues pour fonctionner hors ligne : TonnYog et TonnAIM sont disponibles dès maintenant sur Google Play, et TonnProSport, TonnPower, TonnFit, TonnWorkout et TonnCalis sont en développement.</p>
""",
}
