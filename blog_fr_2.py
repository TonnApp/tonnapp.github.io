# Французька версія, порція 2: хаби «Force» і «À la maison» та їхні 8 статей. Доповнює словники з blog_fr.py.
from blog_fr import HUB_FR, POSTS_FR

HUB_FR["strength"] = {
 "nav": "Force",
 "title": "Musculation : carnet d'entraînement, progression, 1RM, repos | Tonn",
 "desc": "Guides pratiques pour s'entraîner en salle : tenir un carnet d'entraînement, la surcharge progressive, estimer son 1RM et se reposer entre les séries.",
 "h1": "Musculation : tous les guides",
 "intro": ["Une force régulière vient du suivi de ce que vous faites et d'une exigence un peu plus grande envers vos muscles au fil du temps. Ces guides couvrent les bases de l'entraînement en salle : comment tenir un carnet, comment progresser sans stagner, comment estimer votre maximum sur une répétition et combien de temps vous reposer.",
           "La technique passe toujours avant la charge. Si vous avez un doute sur un mouvement, demandez à un coach qualifié et utilisez un pareur ou des barres de sécurité pour les séries lourdes."],
 "groups": ["Bases de la salle et progression"],
 "app_h": "Un carnet de salle dans votre poche",
 "app_p": "TonnPower est en développement. C'est un carnet de salle hors ligne qui enregistre la charge et les répétitions de chaque série, préremplit la charge précédente, dispose d'un minuteur de repos avec compte à rebours vocal et affiche vos records personnels.",
}

HUB_FR["home-workouts"] = {
 "nav": "À la maison",
 "title": "Entraînement à la maison : plans au poids du corps, planche et habitudes quotidiennes | Tonn",
 "desc": "Guides pratiques pour s'entraîner chez soi sans matériel : un plan de 30 jours, pompes et squats, la planche et la création d'une habitude d'exercice quotidienne.",
 "h1": "Entraînement à la maison : tous les guides",
 "intro": ["Vous n'avez pas besoin d'une salle de sport pour être en meilleure forme. Quelques exercices au poids du corps, faits régulièrement, peuvent développer la force et l'endurance. Ces guides vous donnent un plan de 30 jours, des objectifs quotidiens de répétitions, la planche et une façon de transformer l'exercice en habitude.",
           "Commencez petit, gardez une bonne technique et augmentez progressivement. Les jours de repos font partie du plan."],
 "groups": ["Commencer à s'entraîner à la maison", "Gainage et régularité"],
 "app_h": "S'entraîner à la maison avec une appli",
 "app_p": "TonnFit et TonnAIM sont en développement. TonnFit couvre les entraînements au poids du corps et avec matériel, avec des programmes de 30 jours et un suivi ; TonnAIM est conçu pour les exercices quotidiens avec un bouton « +5 », des séries de jours et des planches.",
}

POSTS_FR["workout-diary-why-and-how"] = {
 "title": "Comment tenir un carnet d'entraînement et pourquoi cela vaut la peine",
 "desc": "Pourquoi tenir un carnet d'entraînement, quoi y noter et comment l'utiliser pour progresser régulièrement en salle.",
 "body": """
<p>La mémoire est un mauvais coach. Sans notes, il est facile de répéter les mêmes charges pendant des mois ou d'oublier ce qui a fonctionné. Un carnet d'entraînement transforme la pratique en un processus mesurable.</p>
<h2>Pourquoi en tenir un</h2>
<ul>
<li>Vous voyez des progrès réels, même quand le miroir ne les montre pas encore.</li>
<li>Vous savez quoi soulever aujourd'hui parce que la semaine dernière est écrite.</li>
<li>Il révèle des tendances : quels exercices stagnent et quand vous récupérez le mieux.</li>
<li>Il vous garde régulier, car chaque séance est un petit record à battre.</li>
</ul>
<h2>Quoi noter</h2>
<ul>
<li>La date et les exercices.</li>
<li>La charge et les répétitions de chaque série.</li>
<li>Le temps de repos entre les séries, si vous le suivez.</li>
<li>Une courte note sur votre ressenti : énergie, sommeil, courbatures.</li>
</ul>
[[p_bench.jpg|Développé couché à la barre, un exercice classique à suivre]]
<h2>Comment utiliser les notes</h2>
<ol>
<li>Avant une séance, regardez les chiffres de la dernière fois.</li>
<li>Essayez de les battre d'une répétition ou d'une petite augmentation de charge.</li>
<li>Toutes les quelques semaines, relisez le journal et ajustez le plan.</li>
</ol>
<h2>Papier ou appli ?</h2>
<p>Les deux fonctionnent si vous l'utilisez à chaque fois. Une appli fait gagner du temps, car elle peut préremplir la charge de la séance précédente et afficher des graphiques automatiquement.</p>
<p>Notre appli TonnPower, en développement, est un carnet de salle : elle enregistre la charge et les répétitions de chaque série, préremplit la charge précédente, dispose d'un minuteur de repos avec compte à rebours vocal et affiche vos records personnels.</p>
""",
}

POSTS_FR["progressive-overload-explained"] = {
 "title": "Surcharge progressive : comment devenir plus fort sans stagner",
 "desc": "Ce qu'est la surcharge progressive, cinq façons pratiques de l'appliquer et comment éviter de stagner en musculation.",
 "body": """
<p>Le corps s'adapte aux exigences qu'on lui impose. Si vous soulevez la même charge pour les mêmes répétitions indéfiniment, il n'a aucune raison de changer. La surcharge progressive signifie simplement demander peu à peu un peu plus à vos muscles au fil du temps.</p>
<h2>Cinq façons de progresser</h2>
<ol>
<li><strong>Ajouter de la charge.</strong> Une petite augmentation, par exemple 1 à 2,5 kg pour le haut du corps ou 2,5 à 5 kg pour le bas du corps, quand vous terminez toutes les répétitions prévues avec une bonne technique.</li>
<li><strong>Ajouter des répétitions.</strong> Gardez la même charge et visez une répétition de plus par série.</li>
<li><strong>Ajouter des séries.</strong> Une série supplémentaire augmente le volume.</li>
<li><strong>Améliorer la technique.</strong> Une amplitude plus profonde ou un tempo plus lent est une forme de progrès légitime.</li>
<li><strong>Raccourcir le repos.</strong> Faire le même travail en moins de temps.</li>
</ol>
[[p_deadlift.jpg|Le soulevé de terre, un mouvement de base où les petites hausses s'additionnent]]
<h2>Une règle simple</h2>
<p>Choisissez une fourchette de répétitions, par exemple 3 séries de 8 à 12. Quand vous atteignez 12 répétitions à chaque série avec une bonne technique, augmentez la charge et redescendez vers 8.</p>
<h2>Quand les progrès stagnent</h2>
<ul>
<li>Vérifiez le sommeil, les protéines et l'alimentation globale.</li>
<li>Faites une semaine plus légère (décharge) toutes les 6 à 8 semaines.</li>
<li>Changez une seule variable à la fois.</li>
<li>Assurez-vous de bien noter les chiffres.</li>
</ul>
<h2>Sécurité</h2>
<p>Ne sacrifiez jamais la technique à la charge et demandez à un coach qualifié si vous avez un doute sur un mouvement. L'appli TonnPower, en développement, conservera vos charges et répétitions pour que vous sachiez toujours quoi battre la prochaine fois.</p>
""",
}

POSTS_FR["one-rep-max-1rm-calculate"] = {
 "title": "Qu'est-ce que le 1RM et comment l'estimer en toute sécurité",
 "desc": "Ce qu'est le maximum sur une répétition (1RM), comment l'estimer avec la formule d'Epley et comment l'utiliser pour planifier votre entraînement.",
 "body": """
<p>Le maximum sur une répétition, ou 1RM, est la charge la plus lourde que vous pouvez soulever une fois avec une bonne technique. C'est une référence utile pour planifier les charges d'entraînement, mais la tester directement est éprouvant pour le corps et risqué sans pareur.</p>
<h2>Estimez-le plutôt</h2>
<p>Vous pouvez estimer le 1RM à partir d'une série plus légère faite près de l'échec avec la formule d'Epley :</p>
<p><strong>1RM ≈ charge × (1 + répétitions ÷ 30)</strong></p>
<p>Exemple : vous soulevez 60 kg pour 8 répétitions. 60 × (1 + 8 ÷ 30) ≈ 76 kg. Considérez le résultat comme une estimation approximative, car la formule est moins précise au-delà d'environ 10 répétitions.</p>
[[p_squat.jpg|Le squat à la barre, un mouvement souvent suivi avec un 1RM estimé]]
<h2>Comment l'utiliser</h2>
<ul>
<li><strong>Force :</strong> entraînez-vous à environ 80 à 90 % du 1RM pour peu de répétitions.</li>
<li><strong>Prise de muscle :</strong> environ 65 à 80 % pour des répétitions modérées (6 à 12).</li>
<li><strong>Endurance :</strong> des charges plus légères avec plus de répétitions.</li>
</ul>
<p>Ces fourchettes sont des repères généraux, et la réponse individuelle varie.</p>
<h2>Sécurité</h2>
<ul>
<li>Échauffez-vous à fond.</li>
<li>Utilisez un pareur ou des barres de sécurité pour les squats et développés couchés lourds.</li>
<li>Ne testez pas un vrai maximum quand vous êtes fatigué ou seul.</li>
</ul>
<h2>Suivez-le dans le temps</h2>
<p>Le chiffre compte moins que sa tendance. Si votre 1RM estimé augmente au fil des semaines, votre programme fonctionne. L'appli TonnPower, en développement, affiche un 1RM estimé avec la formule d'Epley à côté de vos records personnels.</p>
""",
}

POSTS_FR["how-long-rest-between-sets"] = {
 "title": "Combien de temps se reposer entre les séries ?",
 "desc": "Combien de temps se reposer entre les séries selon votre objectif : force, prise de muscle ou endurance, avec des conseils pratiques.",
 "body": """
<p>Le repos entre les séries influence ce que vous pourrez soulever à la série suivante. Si vous vous reposez trop peu, vos performances baissent ; trop longtemps, la séance traîne. La bonne durée dépend de votre objectif et de l'exercice.</p>
<h2>Repères généraux</h2>
<ul>
<li><strong>Force (lourd, 1 à 5 répétitions) :</strong> 2 à 5 minutes, pour pouvoir soulever lourd à nouveau.</li>
<li><strong>Prise de muscle (6 à 12 répétitions) :</strong> 1 à 3 minutes. Plus long pour les grands mouvements polyarticulaires comme les squats, plus court pour les exercices d'isolation comme les curls.</li>
<li><strong>Endurance (15+ répétitions) :</strong> 30 à 90 secondes.</li>
</ul>
[[p_row.jpg|Rowing penché à la barre, un mouvement polyarticulaire qui demande souvent plus de repos]]
<h2>Facteurs qui changent la réponse</h2>
<ul>
<li><strong>Taille de l'exercice :</strong> les mouvements polyarticulaires fatiguent plus que les mouvements monoarticulaires.</li>
<li><strong>Niveau de forme :</strong> les débutants récupèrent souvent plus vite car ils soulèvent moins lourd.</li>
<li><strong>Temps disponible :</strong> vous pouvez utiliser des supersets pour gagner du temps.</li>
</ul>
<h2>Utilisez un minuteur</h2>
<p>Il est facile de faire défiler son téléphone et de laisser une minute de repos se transformer en cinq. Un minuteur garde le repos constant pour que vous puissiez comparer les séances. Quand il sonne, commencez la série suivante.</p>
<h2>Signes que vous avez besoin de plus de repos</h2>
<ul>
<li>Les répétitions chutent fortement d'une série à l'autre.</li>
<li>Votre technique se dégrade.</li>
<li>Vous respirez encore fort quand la série suivante commence.</li>
</ul>
<p>L'appli TonnPower, en développement, dispose d'un minuteur de repos avec compte à rebours vocal, pour que vous n'ayez pas à regarder le téléphone.</p>
""",
}

POSTS_FR["home-workout-no-equipment-30-days"] = {
 "title": "Entraînement à la maison sans matériel : un plan de 30 jours",
 "desc": "Un plan simple de 30 jours au poids du corps à faire chez soi sans matériel : exercices, structure de la semaine et conseils pour rester régulier.",
 "body": """
<p>Vous n'avez pas besoin d'une salle de sport pour être en meilleure forme. Une poignée d'exercices au poids du corps, faits régulièrement, peut développer la force et l'endurance. Voici un plan simple sur 30 jours.</p>
<h2>Exercices de base</h2>
<p><strong>Squats</strong> pour les jambes et les fessiers.</p>
[[m_squat.jpg|Squats]]
<p><strong>Pompes</strong> pour la poitrine, les épaules et les bras. Faites-les sur les genoux si nécessaire.</p>
[[m_pushup.jpg|Pompes]]
<p><strong>Fentes</strong> pour l'équilibre et la force des jambes.</p>
[[m_lunge.jpg|Fentes alternées]]
<p><strong>Pont fessier</strong> pour l'arrière des hanches et le gainage.</p>
[[m_glute.jpg|Pont fessier]]
<h2>La structure de la semaine</h2>
<ul>
<li><strong>Jours 1, 3, 5 :</strong> entraînement (20 à 30 minutes). Circuit des quatre exercices plus une planche.</li>
<li><strong>Jours 2, 4 :</strong> marche ou étirements.</li>
<li><strong>Jours 6–7 :</strong> repos, ou une activité douce qui vous plaît.</li>
</ul>
<h2>Progression sur 30 jours</h2>
<ul>
<li><strong>Semaine 1 :</strong> 2 tours de 8 à 10 répétitions de chaque exercice.</li>
<li><strong>Semaine 2 :</strong> 3 tours des mêmes.</li>
<li><strong>Semaine 3 :</strong> ajoutez 2 à 3 répétitions ou ralentissez le tempo.</li>
<li><strong>Semaine 4 :</strong> utilisez des variantes plus difficiles, comme un squat plus profond ou des pompes complètes.</li>
</ul>
<h2>Conseils</h2>
<ul>
<li>Échauffez-vous 3 à 5 minutes et terminez par un étirement.</li>
<li>Privilégiez la bonne technique à la vitesse.</li>
<li>Utilisez un minuteur ou une appli qui suit vos entraînements.</li>
</ul>
<p>Notre appli TonnFit, en développement, couvre les entraînements au poids du corps et avec matériel, avec des programmes de 30 jours et un suivi.</p>
""",
}

POSTS_FR["how-many-push-ups-and-squats-per-day"] = {
 "title": "Combien de pompes et de squats un débutant doit-il faire par jour ?",
 "desc": "Combien de pompes et de squats un débutant doit faire chaque jour, comment commencer, progresser en sécurité et quand se reposer.",
 "body": """
<p>Il n'existe pas de nombre universel, car la bonne quantité dépend de votre forme et de votre récupération. Ce qui compte, c'est de commencer à un niveau que vous pouvez répéter avec une bonne technique et de l'augmenter progressivement.</p>
<h2>Trouvez votre point de départ</h2>
<p>Faites une série de chaque exercice jusqu'à presque la fatigue avec une bonne technique. Prenez environ la moitié de ce nombre comme total quotidien, réparti en plusieurs courtes séries.</p>
<ul>
<li>Si vous pouvez faire 10 pompes, commencez par 5 par série, plusieurs fois par jour.</li>
<li>Si vous pouvez faire 20 squats, commencez par 10 par série.</li>
</ul>
[[m_pushup.jpg|Pompes]]
<h2>Un plan pour débutant</h2>
<ul>
<li><strong>Semaines 1–2 :</strong> 20 à 30 répétitions au total de chaque exercice par jour.</li>
<li><strong>Semaines 3–4 :</strong> 40 à 60 répétitions au total.</li>
<li><strong>Ensuite :</strong> augmentez d'environ 10 % par semaine tant que la technique reste propre.</li>
</ul>
[[m_squat.jpg|Squats]]
<h2>Pour faciliter ou durcir</h2>
<ul>
<li><strong>Plus facile :</strong> pompes sur les genoux, pompes mains sur un banc, squats jusqu'à une chaise.</li>
<li><strong>Plus difficile :</strong> tempo plus lent, pompes prise large ou serrée, squats sautés.</li>
</ul>
<h2>Repos et récupération</h2>
<p>La pratique quotidienne est possible si le volume est faible. Si vous avez des courbatures ou êtes fatigué, prenez un jour de repos ou faites une journée plus légère. Une douleur articulaire est un signal d'arrêt.</p>
<p>L'appli TonnAIM, en développement, vous permet d'ajouter des répétitions d'une seule touche et de voir votre objectif quotidien passer du rouge à l'orange puis au vert.</p>
""",
}

POSTS_FR["plank-technique-and-progression"] = {
 "title": "La planche : bonne technique et plan de 20 secondes à 2 minutes",
 "desc": "Comment faire correctement une planche, erreurs courantes et plan de progression sur 4 semaines de 20 secondes à 2 minutes.",
 "body": """
<p>La planche travaille en même temps le tronc, les épaules et les fessiers. Bien exécutée, elle est sûre et efficace ; mal exécutée, elle ne fait que solliciter le bas du dos. La qualité compte plus que la durée.</p>
<h2>Bonne technique</h2>
<ol>
<li>Posez les avant-bras au sol, coudes sous les épaules.</li>
<li>Étendez les jambes vers l'arrière, en appui sur la pointe des pieds.</li>
<li>Gardez une ligne droite de la tête aux talons.</li>
<li>Serrez les fessiers et rentrez doucement le ventre.</li>
<li>Regardez le sol et respirez régulièrement.</li>
</ol>
[[m_plank.jpg|La planche sur les avant-bras]]
<h2>Erreurs courantes</h2>
<ul>
<li><strong>Hanches qui s'affaissent,</strong> ce qui sollicite le bas du dos.</li>
<li><strong>Hanches trop hautes,</strong> ce qui transforme la planche en étirement.</li>
<li><strong>Retenir sa respiration.</strong></li>
<li><strong>Courir après la durée avec une mauvaise forme.</strong> Terminez la série quand votre forme se dégrade.</li>
</ul>
<h2>Un plan sur 4 semaines</h2>
<ul>
<li><strong>Semaine 1 :</strong> 3 × 20 à 30 secondes, 4 jours par semaine.</li>
<li><strong>Semaine 2 :</strong> 3 × 30 à 45 secondes.</li>
<li><strong>Semaine 3 :</strong> 3 × 45 à 60 secondes.</li>
<li><strong>Semaine 4 :</strong> 2 à 3 × 60 à 90 secondes ; tenir 2 minutes est un bon objectif.</li>
</ul>
<p>Si c'est trop difficile, commencez sur les genoux.</p>
<h2>Variantes</h2>
<p>La planche latérale travaille les obliques et les muscles stabilisateurs.</p>
[[m_sideplank.jpg|Planche latérale avec un bras levé]]
<p>L'appli TonnAIM, en développement, propose un mode planche avec chronomètre et records ou compte à rebours à durée fixe.</p>
""",
}

POSTS_FR["build-a-daily-exercise-habit"] = {
 "title": "Comment créer une habitude d'exercice quotidienne qui dure",
 "desc": "Étapes pratiques pour créer une habitude d'exercice quotidienne : commencer petit, utiliser des repères, suivre les séries et planifier des jours de repos sans perdre la motivation.",
 "body": """
<p>La plupart des gens n'échouent pas en exercice par manque de volonté, mais parce que le plan est trop ambitieux. Une habitude s'ancre quand elle est petite, précise et facile à répéter.</p>
<h2>Cinq principes</h2>
<ol>
<li><strong>Commencer minuscule.</strong> Cinq minutes par jour valent mieux qu'une heure que vous abandonnez au bout d'une semaine.</li>
<li><strong>L'associer à un repère.</strong> Faites-le juste après quelque chose que vous faites déjà chaque jour, comme vous brosser les dents.</li>
<li><strong>Le rendre évident.</strong> Laissez vos chaussures ou votre tapis là où vous les voyez.</li>
<li><strong>Le suivre.</strong> Une série visible motive, alors cochez chaque jour accompli.</li>
<li><strong>Ne jamais manquer deux fois.</strong> Un jour sauté, ce n'est pas grave ; deux de suite lancent une nouvelle habitude : celle de sauter.</li>
</ol>
[[m_burpee.jpg|Burpees, un exercice court de haute intensité]]
<h2>Exemple : un enchaînement quotidien de 10 minutes</h2>
<ul>
<li>10 squats</li>
<li>10 pompes (ou pompes sur les genoux)</li>
<li>20 secondes de planche</li>
</ul>
<p>Répétez deux ou trois tours.</p>
<h2>Planifiez les jours de repos</h2>
<p>Le repos fait partie de l'entraînement. Décidez à l'avance quels jours sont des jours de repos et traitez-les comme une partie du plan pour qu'ils ne brisent pas votre série.</p>
<h2>Quand la motivation baisse</h2>
<ul>
<li>Faites la plus petite version, même une minute.</li>
<li>Rappelez-vous pourquoi vous avez commencé.</li>
<li>Variez les exercices pour garder de l'intérêt.</li>
</ul>
<p>L'appli TonnAIM, en développement, repose exactement sur cette idée : des exercices quotidiens avec un bouton « +5 », des séries de jours, des rangs et jusqu'à deux jours de repos par semaine qui ne brisent pas la série.</p>
""",
}
