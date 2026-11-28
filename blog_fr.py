# Французька версія блогу й хабів (порція 1: хаб «Yoga» і 15 статей). Підключається в build.py (цикл по мовах).
# Додавати порціями у blog_fr_2.py, blog_fr_3.py (з blog_fr import HUB_FR, POSTS_FR). Звертання — на «vous», як на решті сайту.
# Формат тіла статті такий самий, як в posts.py: [[файл.jpg|підпис]] — картинка з img/blog/.
# Назви програм TonnYog — як у французькому застосунку (data/standardPrograms.ts).

BLOG_T_FR = {"blog": "Blog", "title": "Blog Tonn – yoga, étirements et respiration : conseils pratiques",
             "desc": "Conseils pratiques sur le yoga pour débutants, les étirements, la respiration et les habitudes saines, par l'équipe des applis Tonn.",
             "h1": "Blog Tonn", "lead": "Conseils pratiques sur le yoga, les étirements et la respiration.", "min": "min de lecture",
             "related": "Autres articles", "tryh": "Pratiquez avec l'appli", "get": "Télécharger sur Google Play",
             "soon": "est en développement", "tryy": "En attendant, essayez les postures dans TonnYog", "pub": "Publié"}

DISCLAIMER_FR = ("Cet article est donné à titre d'information générale et ne constitue pas un avis médical. Si vous êtes enceinte, blessé(e) "
                 "ou atteint(e) d'une maladie, consultez un médecin avant de commencer. Arrêtez tout exercice qui provoque une douleur vive, "
                 "des vertiges ou un engourdissement.")

HUB_FR = {}

HUB_FR["yoga"] = {
 "nav": "Yoga",
 "title": "Yoga : conseils, postures, étirements et respiration | Tonn",
 "desc": "Un recueil de guides pratiques de yoga : routines pour débutants, yoga du matin et du soir, soin du dos, souplesse, grand écart, respiration et méditation.",
 "h1": "Yoga : tous les guides",
 "intro": ["Le yoga est une pratique de mouvement, de respiration et d'attention. Il peut être aussi doux qu'un étirement de dix minutes le soir ou aussi exigeant qu'un long enchaînement tonique. Cette page rassemble nos guides pratiques pour que vous trouviez le bon point de départ et suiviez un parcours clair.",
           "Vous ne savez pas par où commencer ? Prenez le plan pour débutants, ajoutez une courte routine du matin ou du soir et utilisez les guides de respiration pour vous détendre. Bougez toujours dans une amplitude confortable et arrêtez si quelque chose fait mal."],
 "groups": ["Pour bien démarrer et routines quotidiennes", "Souplesse, étirements et grand écart", "Respiration et méditation"],
 "app_h": "Pratiquez le yoga avec une appli",
 "app_p": "TonnYog est une appli de yoga hors ligne pour Android avec des programmes de 30 jours, une pratique guidée par la voix, un guide des postures illustré et un créateur de routines personnelles.",
}

POSTS_FR = {}

POSTS_FR["yoga-for-beginners-at-home"] = {
 "title": "Yoga pour débutants à la maison : un plan simple sur 30 jours",
 "desc": "Commencez le yoga chez vous avec un plan simple de 30 jours pour débutants : à quelle fréquence pratiquer, quelles postures apprendre d'abord et comment éviter les erreurs courantes.",
 "body": """
<p>Vous n'avez besoin ni d'un studio, ni de matériel spécial, ni de souplesse pour commencer le yoga. Un coin calme, un tapis (ou un tapis ferme) et 10 à 15 minutes suffisent. Ce guide montre ce qu'il faut préparer, quelles postures apprendre d'abord et comment créer une habitude de 30 jours que vous pourrez vraiment tenir.</p>
<h2>Avant de commencer</h2>
<ul>
<li><strong>Espace et temps.</strong> Choisissez un endroit où vous pouvez étendre les bras sur les côtés. Pratiquez à jeun ou deux heures après un repas.</li>
<li><strong>Vêtements.</strong> Tout ce qui permet de bouger librement. Le yoga se pratique pieds nus.</li>
<li><strong>Objectif.</strong> Visez trois à quatre séances par semaine au début. Une pratique courte et régulière vaut mieux qu'une longue séance par mois.</li>
<li><strong>Respiration.</strong> Respirez par le nez, en douceur et sans retenir votre souffle. Si vous ne pouvez pas respirer calmement dans une posture, relâchez un peu.</li>
</ul>
<h2>Six postures à apprendre d'abord</h2>
<p><strong>1. Chien tête en bas.</strong> Étire l'arrière des jambes et les épaules. Fléchissez légèrement les genoux si les ischio-jambiers sont tendus et repoussez le sol avec les mains.</p>
[[dog.jpg|Chien tête en bas]]
<p><strong>2. Chat-vache.</strong> Un échauffement doux de la colonne à quatre pattes : arrondissez le dos à l'expiration, soulevez la poitrine à l'inspiration.</p>
[[catcow.jpg|Posture du chat et de la vache]]
<p><strong>3. Sphinx.</strong> Une cambrure douce qui ouvre la poitrine et renforce le bas du dos sans effort.</p>
[[sphinx.jpg|Posture du sphinx]]
<p><strong>4. Fente basse.</strong> Ouvre les hanches et renforce les jambes. Gardez le genou avant au-dessus de la cheville et les épaules relâchées ; posez le genou arrière au sol si vous avez besoin de plus de soutien.</p>
[[lunge.jpg|Fente basse]]
<p><strong>5. Posture de l'enfant.</strong> Une posture de repos à laquelle revenir dès que vous avez besoin d'une pause. Asseyez-vous sur les talons, étirez les bras vers l'avant et posez le front au sol.</p>
[[child.jpg|Posture de l'enfant, une posture de repos]]
<p><strong>6. Papillon.</strong> Une posture assise pour les hanches. Asseyez-vous bien droit et laissez les genoux descendre naturellement ; ne les poussez pas vers le bas.</p>
<h2>Le plan sur 30 jours</h2>
<ul>
<li><strong>Jours 1–7 : les bases.</strong> 10 à 15 minutes. Apprenez les six postures ci-dessus, tenez chacune 3 à 5 respirations et terminez par un court repos allongé sur le dos.</li>
<li><strong>Jours 8–14 : ajoutez fentes et flexions avant.</strong> 15 minutes. Répétez l'enchaînement des deux côtés et ajoutez une minute de respiration calme à la fin.</li>
<li><strong>Jours 15–21 : force et équilibre.</strong> 15 à 20 minutes. Tenez les postures un peu plus longtemps (5 à 8 respirations).</li>
<li><strong>Jours 22–30 : enchaînement.</strong> 20 minutes. Reliez les postures en une séquence fluide et terminez par cinq minutes de relaxation.</li>
</ul>
<p>Prenez un ou deux jours de repos par semaine. Si vous manquez un jour, reprenez simplement là où vous vous êtes arrêté ; n'essayez pas de rattraper.</p>
<h2>Erreurs courantes des débutants</h2>
<ul>
<li>Forcer une posture pour qu'elle ressemble à la photo. Le but n'est pas la profondeur, mais une respiration confortable.</li>
<li>Retenir son souffle ou respirer par petites saccades.</li>
<li>Sauter l'échauffement et le retour au calme.</li>
<li>Pratiquer malgré une douleur vive. Un étirement doit ressembler à une tension douce, jamais à une douleur.</li>
<li>Vous comparer aux autres. Chaque corps est différent.</li>
</ul>
<h2>Pour faciliter les choses</h2>
<p>Un programme tout prêt supprime la partie la plus difficile : décider quoi faire chaque jour. L'appli TonnYog propose un cours de 30 jours pour débutants, une pratique guidée par la voix, un guide des postures illustré et fonctionne entièrement hors ligne, vous pouvez donc pratiquer n'importe où.</p>
""",
}

POSTS_FR["morning-yoga-10-minute-routine"] = {
 "title": "Yoga du matin : une routine de 10 minutes pour bien commencer la journée",
 "desc": "Une routine simple de yoga du matin de 10 minutes : des postures douces pour réveiller le corps, améliorer la concentration et donner un ton calme à la journée.",
 "body": """
<p>Dix minutes de mouvement doux le matin peuvent réveiller les articulations raides, améliorer la circulation et vous offrir un début de journée serein avant que tout s'accélère. Vous n'avez besoin ni de tapis ni d'expérience : les postures ci-dessous sont faciles et peuvent se faire juste à côté du lit.</p>
<h2>Avant de commencer</h2>
<ul>
<li>Buvez un verre d'eau et ouvrez une fenêtre si possible.</li>
<li>Bougez lentement. Le matin, le corps est plus raide que le soir, ne forcez donc jamais un étirement.</li>
<li>Respirez par le nez et associez chaque mouvement à une respiration.</li>
</ul>
<h2>La routine</h2>
<p><strong>1. Étirement debout bras levés (1 minute).</strong> Tenez-vous droit, inspirez en levant les bras au-dessus de la tête, expirez en les abaissant. Répétez lentement cinq ou six fois pour réveiller les épaules et les flancs.</p>
[[reach.jpg|Étirement debout bras levés]]
<p><strong>2. Flexion avant debout (1 minute).</strong> Penchez-vous depuis les hanches, laissez la tête pendre lourdement et pliez les genoux autant qu'il le faut. Respirez profondément et laissez l'arrière des jambes se relâcher.</p>
[[fold.jpg|Flexion avant debout]]
<p><strong>3. Chat-vache (2 minutes).</strong> À quatre pattes, arrondissez le dos à l'expiration et soulevez la poitrine à l'inspiration. Cela réchauffe doucement la colonne.</p>
[[catcow.jpg|Posture du chat et de la vache]]
<p><strong>4. Chien tête en bas (1 à 2 minutes).</strong> Repoussez le sol et « pédalez » avec les pieds en pliant un genou à la fois. Cette posture étire toute la face arrière du corps.</p>
[[dog.jpg|Chien tête en bas]]
<p><strong>5. Fente basse (1 minute de chaque côté).</strong> Ouvre l'avant de la hanche et les cuisses. Gardez le buste droit.</p>
<p><strong>6. Posture de l'enfant (1 minute).</strong> Reposez-vous, respirez et fixez-vous une intention pour la journée.</p>
<h2>Faites-en une habitude</h2>
<p>Faites la routine à la même heure chaque matin, juste après le réveil ou le brossage des dents. Court et régulier vaut mieux que long et occasionnel. Si vous manquez un jour, reprenez simplement le lendemain matin.</p>
<p>L'appli TonnYog propose des programmes rapides comme « Échauffement matinal », avec guidage vocal, pour que vous n'ayez pas à regarder l'écran.</p>
""",
}

POSTS_FR["bedtime-yoga-for-better-sleep"] = {
 "title": "Yoga avant le coucher : 5 postures pour s'endormir plus vite",
 "desc": "Cinq postures de yoga douces à faire avant de dormir pour relâcher les tensions, ralentir la respiration et préparer le corps à un sommeil réparateur.",
 "body": """
<p>Une routine du soir calme dit à votre corps qu'il est temps de se reposer. Un yoga doux et lent avant le coucher libère les tensions de la journée et ralentit le souffle, ce qui aide beaucoup de personnes à s'endormir. Gardez une lumière tamisée, une pièce chaude et un rythme tranquille.</p>
<h2>Cinq postures pour le soir</h2>
<p><strong>1. Jambes au mur (3 à 5 minutes).</strong> Allongez-vous sur le dos, les jambes posées contre un mur. C'est une posture réparatrice classique pour les jambes fatiguées.</p>
[[legsup.jpg|Jambes au mur]]
<p><strong>2. Posture de l'enfant (1 à 2 minutes).</strong> Asseyez-vous sur les talons et posez le front au sol. Respirez vers le dos.</p>
[[child.jpg|Posture de l'enfant]]
<p><strong>3. Bébé heureux (1 minute).</strong> Sur le dos, saisissez les pieds ou les tibias et balancez-vous doucement d'un côté à l'autre pour relâcher le bas du dos et les hanches.</p>
[[happy.jpg|Posture du bébé heureux]]
<p><strong>4. Torsion allongée (1 minute de chaque côté).</strong> Laissez tomber les genoux d'un côté pendant que les épaules restent au sol. Une torsion douce détend la colonne.</p>
[[recltwist.jpg|Torsion allongée]]
<p><strong>5. Papillon allongé (2 à 3 minutes).</strong> Joignez la plante des pieds et laissez les genoux s'ouvrir. Soutenez-les avec des coussins si besoin.</p>
<h2>Terminez par la respiration</h2>
<p>Allongez-vous sur le dos et respirez de façon que l'expiration soit un peu plus longue que l'inspiration, par exemple inspirez sur quatre temps et expirez sur six. Après cinq minutes, vous vous sentirez probablement plus lourd et plus calme.</p>
<h2>Conseils</h2>
<ul>
<li>Évitez les étirements profonds ou intenses avant le coucher ; ils peuvent être trop stimulants.</li>
<li>Éteignez les écrans au moins 30 minutes avant la fin.</li>
<li>Faites la routine chaque jour pour qu'elle devienne un signal de sommeil.</li>
</ul>
<p>L'appli TonnYog comprend le programme « Calmante pour la nuit », conçu exactement pour cela.</p>
""",
}

POSTS_FR["yoga-for-back-pain-office-workers"] = {
 "title": "Yoga pour le dos : exercices doux pour les personnes assises toute la journée",
 "desc": "Exercices de yoga doux pour le dos après de longues heures assis : comment soulager les raideurs, quelles postures choisir et que faut-il éviter.",
 "body": """
<p>De longues heures au bureau tendent les hanches, arrondissent les épaules et raidissent le bas du dos. Un yoga doux peut redonner de la mobilité et soulager les tensions du quotidien. Cet article traite des raideurs courantes, pas des blessures ni des douleurs importantes : si vous avez une douleur aiguë au dos, un engourdissement ou une affection diagnostiquée, parlez-en à un médecin avant de faire de l'exercice.</p>
<h2>Postures douces à essayer</h2>
<p><strong>Chat-vache.</strong> Mobilise toute la colonne. Faites 8 à 10 cycles lents au rythme de la respiration.</p>
[[catcow.jpg|Posture du chat et de la vache]]
<p><strong>Posture de l'enfant.</strong> Allonge le dos et repose les muscles. Restez 5 à 8 respirations.</p>
[[child.jpg|Posture de l'enfant]]
<p><strong>Cobra bas.</strong> Une petite cambrure douce qui réveille les muscles du dos. Gardez les coudes près du corps et la nuque longue.</p>
[[cobra.jpg|Posture du cobra bas]]
<p><strong>Genoux vers la poitrine.</strong> Allongé sur le dos, serrez les genoux dans vos bras et balancez-vous doucement pour détendre le bas du dos.</p>
[[kneeschest.jpg|Genoux vers la poitrine]]
<p><strong>Torsion allongée.</strong> Une rotation douce pour la colonne et les flancs.</p>
<h2>Comment pratiquer</h2>
<ul>
<li>Faites un court enchaînement chaque jour, idéalement le soir ou pendant une pause.</li>
<li>Bougez lentement et restez dans une amplitude confortable.</li>
<li>Levez-vous et bougez toutes les 45 à 60 minutes assis ; aucune posture ne rattrape une journée entière sans mouvement.</li>
</ul>
<h2>Ce qu'il faut éviter</h2>
<ul>
<li>Les flexions avant profondes jambes tendues si le bas du dos est sensible ; pliez plutôt les genoux.</li>
<li>Forcer les torsions ou les cambrures profondes.</li>
<li>Tout mouvement qui provoque une douleur vive, des fourmillements ou un engourdissement dans les jambes.</li>
</ul>
<p>L'appli TonnYog propose un programme rapide « Dos sain » et un guide des postures avec des descriptions pas à pas.</p>
""",
}

POSTS_FR["yoga-for-men-myths-and-benefits"] = {
 "title": "Yoga pour les hommes : mythes, bienfaits et par où commencer",
 "desc": "Le yoga pour les hommes : mythes courants sur la souplesse, bienfaits pour la force et la récupération, et un plan simple pour démarrer.",
 "body": """
<p>Beaucoup d'hommes évitent le yoga à cause de quelques mythes tenaces. En réalité, le yoga est un complément pratique à la musculation, à la course et au travail de bureau. Voici ce qui est vrai et comment commencer.</p>
<h2>Mythes courants</h2>
<ul>
<li><strong>« Je ne suis pas assez souple. »</strong> Le yoga, c'est justement comment on devient souple. Personne n'a besoin de commencer souple.</li>
<li><strong>« Ce n'est pas assez dur. »</strong> Tenir une fente ou une planche pendant une minute avec une respiration régulière est exigeant.</li>
<li><strong>« C'est réservé aux femmes. »</strong> Le yoga a été pratiqué surtout par des hommes pendant des siècles et de nombreux sportifs l'utilisent.</li>
</ul>
<h2>Ce que cela vous apporte</h2>
<ul>
<li>Une meilleure amplitude de mouvement dans les hanches et les épaules, qui limitent souvent les squats et les développés.</li>
<li>Un tronc plus solide et un meilleur équilibre.</li>
<li>Une respiration plus calme et une récupération mentale plus rapide après des journées stressantes.</li>
</ul>
<h2>Par où commencer</h2>
<p><strong>Le chien tête en bas</strong> étire l'arrière des jambes et les épaules.</p>
[[dog.jpg|Chien tête en bas]]
<p><strong>La fente basse</strong> ouvre les fléchisseurs de la hanche qui se raccourcissent à force d'être assis.</p>
[[lunge.jpg|Fente basse]]
<p><strong>Le pigeon</strong> est une ouverture profonde des hanches ; entrez-y progressivement et utilisez des coussins pour vous soutenir.</p>
[[pigeon.jpg|Posture du pigeon]]
<p>Commencez par deux ou trois séances par semaine de 15 à 20 minutes, les jours de repos ou après l'entraînement. Ajoutez une séance plus longue quand vous vous sentez à l'aise.</p>
<p>TonnYog propose des programmes pour débutants et pour pratiquants avancés ; vous pouvez choisir une courte routine pour après la salle de sport.</p>
""",
}

POSTS_FR["how-long-to-hold-yoga-poses"] = {
 "title": "Combien de temps tenir chaque posture de yoga ?",
 "desc": "Combien de temps tenir les postures de yoga : repères simples pour débutants selon le type de posture, signes qu'il faut en sortir et comment allonger la durée en toute sécurité.",
 "body": """
<p>Une des questions les plus fréquentes des débutants est de savoir combien de temps rester dans chaque posture. Il n'y a pas de chiffre magique, mais il existe des repères raisonnables. La meilleure mesure est votre souffle : si vous respirez calmement et fluidement, vous pouvez rester ; si le souffle devient haché, il est temps d'en sortir.</p>
<h2>Guide rapide</h2>
<ul>
<li><strong>Débutants, la plupart des postures :</strong> 15 à 30 secondes, environ 3 à 5 respirations lentes.</li>
<li><strong>Postures debout</strong> (comme Guerrier II) : 30 à 60 secondes de chaque côté.</li>
<li><strong>Postures d'équilibre</strong> (comme l'Arbre) : 15 à 30 secondes de chaque côté. L'équilibre fatigue, donc plus court convient.</li>
<li><strong>Postures assises et flexions avant :</strong> 30 à 60 secondes, jusqu'à 1 à 2 minutes avec l'expérience.</li>
<li><strong>Postures réparatrices :</strong> 3 à 5 minutes avec un soutien complet.</li>
<li><strong>Relaxation finale (Savasana) :</strong> 5 à 10 minutes.</li>
<li><strong>Enchaînements fluides :</strong> généralement une respiration par mouvement.</li>
</ul>
[[triangle.jpg|Posture du triangle : une posture debout, 30 à 60 secondes de chaque côté]]
<h2>Pourquoi la durée compte</h2>
<p>Les maintiens courts développent la conscience et le contrôle du corps. Les plus longs permettent aux muscles de se relâcher et de s'allonger, et entraînent la patience et la régularité du souffle. Une bonne séance mélange postures actives plus courtes, étirements passifs plus longs et un repos final.</p>
<h2>Signes qu'il est temps d'en sortir</h2>
<ul>
<li>Douleur vive, pincement ou brûlure, surtout dans les articulations.</li>
<li>Engourdissement ou fourmillements.</li>
<li>Vertiges ou essoufflement.</li>
<li>Tremblements qui s'aggravent et vous font perdre le contrôle de la posture.</li>
</ul>
<p>Une légère tension musculaire ou un doux tremblement dans les jambes est normal. Une douleur vive, non.</p>
[[child.jpg|Posture de l'enfant : une posture de repos dans laquelle vous pouvez rester une minute ou plus]]
<h2>Comment tenir plus longtemps en sécurité</h2>
<ul>
<li>Ajoutez seulement 5 secondes à la fois. Progressez lentement sur des semaines, pas des jours.</li>
<li>Comptez les respirations plutôt que les secondes si regarder l'horloge vous crispe.</li>
<li>Utilisez des accessoires, comme des briques ou un mur, pour rendre la posture tenable.</li>
<li>Tenez toujours les deux côtés aussi longtemps.</li>
<li>Sortez de la posture aussi lentement que vous y êtes entré.</li>
</ul>
<h2>Réglez la durée dans l'appli</h2>
<p>Dans TonnYog, chaque exercice a une durée recommandée que vous pouvez raccourcir ou allonger de 5 secondes selon votre niveau, avec des instructions parlées et un compte à rebours qui indiquent quand changer. L'appli fonctionne hors ligne, vous pouvez donc pratiquer n'importe où.</p>
""",
}

POSTS_FR["improve-flexibility-in-30-days"] = {
 "title": "Comment améliorer sa souplesse en 30 jours : un plan réaliste",
 "desc": "Un plan réaliste de 30 jours pour améliorer la souplesse : à quelle fréquence s'étirer, quels étirements fonctionnent le mieux et comment suivre vos progrès.",
 "body": """
<p>Trente jours ne feront pas de vous un contorsionniste, mais c'est assez pour vous sentir nettement plus souple et créer une habitude durable. La souplesse s'améliore par une pratique régulière et patiente plutôt que par des étirements extrêmes.</p>
<h2>Les principes</h2>
<ul>
<li><strong>La fréquence l'emporte sur l'intensité.</strong> Dix à quinze minutes cinq jours par semaine valent mieux qu'une longue séance.</li>
<li><strong>Échauffez-vous.</strong> Quelques minutes de mouvement léger avant de vous étirer.</li>
<li><strong>Tenez, ne rebondissez pas.</strong> Restez 30 à 60 secondes dans chaque étirement et respirez lentement.</li>
<li><strong>Étirez-vous jusqu'à la tension, pas jusqu'à la douleur.</strong> Visez une traction légère à modérée.</li>
</ul>
<h2>Étirements de base</h2>
<p><strong>Flexion avant assise</strong> pour l'arrière des jambes et la colonne.</p>
[[seatedfold.jpg|Flexion avant assise]]
<p><strong>Posture de la pyramide</strong> pour les ischio-jambiers.</p>
[[pyramid.jpg|Posture de la pyramide]]
<p><strong>Papillon</strong> pour l'intérieur des cuisses et les hanches.</p>
[[butterfly.jpg|Posture du papillon]]
<p>Ajoutez une fente basse pour les fléchisseurs de la hanche et un étirement des épaules si vous êtes beaucoup assis.</p>
<h2>Les 30 jours</h2>
<ul>
<li><strong>Semaine 1 :</strong> 10 minutes, cinq jours. Apprenez les étirements et repérez où vous êtes tendu.</li>
<li><strong>Semaine 2 :</strong> 12 à 15 minutes. Ajoutez un deuxième tour de l'étirement le plus difficile.</li>
<li><strong>Semaine 3 :</strong> 15 minutes. Tenez chaque étirement un peu plus longtemps.</li>
<li><strong>Semaine 4 :</strong> 15 à 20 minutes. Répétez le test de la première semaine.</li>
</ul>
<h2>Suivez vos progrès</h2>
<p>Le premier jour, notez jusqu'où vous descendez dans une flexion avant assise, puis refaites le test au 30e jour. Des progrès visibles entretiennent la motivation.</p>
""",
}

POSTS_FR["how-to-do-the-splits"] = {
 "title": "Comment faire le grand écart : un plan sûr, étape par étape",
 "desc": "Un plan sûr pour progresser vers le grand écart : échauffement, meilleurs étirements, durée de maintien, fréquence de pratique et erreurs à éviter.",
 "body": """
<p>Le grand écart paraît impressionnant, mais ce n'est pas un don réservé à quelques chanceux. Avec une routine sûre et de la patience, la plupart des personnes en bonne santé peuvent s'en rapprocher. Soyez toutefois réaliste : cela prend des semaines ou des mois, et le délai dépend de votre souplesse de départ, de votre âge et de votre régularité.</p>
<h2>Deux types de grand écart</h2>
<p>Le <strong>grand écart facial</strong> (une jambe devant, une derrière) demande des ischio-jambiers et des fléchisseurs de la hanche souples. Le <strong>grand écart latéral</strong> (jambes sur les côtés) demande l'intérieur des cuisses ouvert. Choisissez-en un et travaillez-le d'abord ; les étirements se recoupent un peu.</p>
[[straddle.jpg|Le grand écart latéral]]
<h2>Échauffez-vous d'abord</h2>
<p>N'étirez jamais des muscles froids. Consacrez 5 à 10 minutes à la marche rapide sur place, aux balancements de jambes, aux squats légers et aux fentes jusqu'à sentir la chaleur. Un muscle chaud s'étire plus loin et avec moins de risque.</p>
<h2>Les meilleurs étirements</h2>
<ul>
<li><strong>Fente basse.</strong> Ouvre les fléchisseurs de la hanche de la jambe arrière. Gardez les hanches alignées.</li>
<li><strong>Posture de la pyramide.</strong> Une flexion avant jambe avant tendue pour les ischio-jambiers.</li>
<li><strong>Demi-grand écart.</strong> Hanches en arrière au-dessus du genou arrière, jambe avant tendue, en vous penchant doucement vers l'avant.</li>
<li><strong>Papillon.</strong> Ouvre l'intérieur des cuisses, utile pour le grand écart latéral.</li>
</ul>
[[lunge.jpg|Fente basse pour les fléchisseurs de la hanche]]
[[pyramid.jpg|Posture de la pyramide pour les ischio-jambiers]]
<h2>Comment pratiquer</h2>
<ul>
<li>Entraînez-vous trois à quatre fois par semaine ; laissez un jour de repos aux muscles entre les séances difficiles.</li>
<li>Tenez chaque étirement 30 à 60 secondes en respirant lentement. À chaque expiration, vous pouvez descendre un peu plus.</li>
<li>Ne rebondissez jamais. Le rebond déclenche un réflexe protecteur et augmente le risque de claquage.</li>
<li>Utilisez des appuis : briques, coussins ou couverture pliée sous les mains ou les hanches. Le soutien permet de se relâcher, et des muscles relâchés s'allongent.</li>
<li>Travaillez les deux côtés, même si l'un est plus souple.</li>
</ul>
<h2>Erreurs courantes</h2>
<ul>
<li><strong>Forcer.</strong> La douleur signifie stop. Visez une tension forte mais tolérable.</li>
<li><strong>Tordre les hanches.</strong> Dans le grand écart facial, gardez les hanches alignées et les orteils du pied arrière vers le bas ou bien tournés, pas roulés vers l'extérieur.</li>
<li><strong>Négliger les fléchisseurs de la hanche.</strong> Beaucoup n'étirent que les ischio-jambiers puis s'étonnent que les progrès stagnent.</li>
<li><strong>Sauter le repos.</strong> La souplesse progresse pendant la récupération. Trop étirer irrite les muscles et ralentit les progrès.</li>
</ul>
<h2>Un modèle de semaine</h2>
<p>Jour 1 : fente et pyramide. Jour 2 : repos ou marche. Jour 3 : demi-grand écart et papillon. Jour 4 : repos. Jour 5 : tous les étirements, un peu plus longtemps. Week-end : mobilité douce. Notez la distance entre vos hanches et le sol pour voir vos progrès.</p>
<h2>Laissez une appli planifier</h2>
<p>Vous pouvez pratiquer bon nombre des postures ci-dessus dans TonnYog.</p>
""",
}

POSTS_FR["middle-splits-step-by-step"] = {
 "title": "Grand écart latéral : un plan étape par étape",
 "desc": "Comment progresser en sécurité vers le grand écart latéral : échauffement, étirements clés, fréquence de pratique et erreurs courantes.",
 "body": """
<p>Le grand écart latéral demande l'intérieur des cuisses ouvert et les hanches relâchées. Les progrès prennent de quelques semaines à quelques mois et dépendent du point de départ. Un travail patient et régulier avec la respiration fonctionne ; forcer ne provoque que des claquages.</p>
<h2>Échauffement</h2>
<p>Consacrez 5 à 10 minutes à la marche rapide, aux balancements de jambes et aux fentes latérales jusqu'à sentir la chaleur. Ne vous étirez jamais à froid.</p>
<h2>Étirements clés</h2>
<p><strong>Flexion avant jambes écartées.</strong> Pieds écartés, penchez-vous vers l'avant depuis les hanches avec la colonne longue.</p>
[[widefold.jpg|Flexion avant jambes écartées]]
<p><strong>Fente latérale.</strong> Enfoncez-vous d'un côté, l'autre jambe tendue, en alternant les côtés.</p>
[[sidelunge.jpg|Fente latérale]]
<p><strong>Posture de la grenouille.</strong> Une ouverture profonde de l'intérieur des cuisses ; placez un coussin sous les genoux.</p>
[[frog.jpg|Posture de la grenouille]]
<p>Pratiquez aussi le papillon et la flexion avant assise jambes écartées.</p>
<h2>Comment pratiquer</h2>
<ul>
<li>Entraînez-vous 3 à 4 fois par semaine ; reposez-vous entre les séances.</li>
<li>Tenez chaque étirement 30 à 60 secondes.</li>
<li>Relâchez les hanches et laissez la gravité faire le travail.</li>
<li>Ne rebondissez pas et arrêtez en cas de douleur vive, surtout au genou.</li>
</ul>
<h2>Erreurs courantes</h2>
<ul>
<li>Placer les orteils de façon à tordre les genoux ; gardez les genoux dans l'axe des orteils.</li>
<li>Arrondir le dos au lieu de se pencher depuis les hanches.</li>
<li>Se précipiter : quelques centimètres de progrès par mois sont normaux.</li>
</ul>
""",
}

POSTS_FR["stretching-after-workout"] = {
 "title": "S'étirer après l'entraînement : quoi, combien de temps et pourquoi",
 "desc": "Comment s'étirer après l'effort : quels muscles cibler, combien de temps tenir chaque étirement et quelles erreurs éviter.",
 "body": """
<p>Un court étirement après l'entraînement aide le corps à se calmer et garde les articulations mobiles. Il n'éliminera pas toutes les courbatures, mais c'est un agréable retour au calme et une bonne habitude pour la souplesse. Étirez-vous quand les muscles sont chauds, juste après votre séance.</p>
<h2>Les règles de base</h2>
<ul>
<li>Consacrez 5 à 10 minutes, en vous concentrant sur les muscles que vous venez de solliciter.</li>
<li>Tenez chaque étirement 20 à 40 secondes sans rebondir.</li>
<li>Respirez lentement et relâchez-vous davantage dans l'étirement à chaque expiration.</li>
<li>Étirez-vous jusqu'à une légère tension, jamais jusqu'à la douleur.</li>
</ul>
<h2>Un retour au calme simple</h2>
<p><strong>Étirement du quadriceps.</strong> Debout, attrapez le pied derrière vous et gardez les genoux joints. Appuyez-vous au mur pour l'équilibre.</p>
[[quadwall.jpg|Étirement du quadriceps debout au mur]]
<p><strong>Étirement du mollet.</strong> Poussez le talon vers le sol, jambe tendue derrière, mains contre un mur.</p>
[[calfwall.jpg|Étirement du mollet au mur]]
<p><strong>Étirement de la poitrine.</strong> Ouvrez les bras derrière le dos pour détendre la poitrine après les exercices de poussée.</p>
[[chest.jpg|Étirement de la poitrine]]
<p><strong>Ischio-jambiers et hanches.</strong> Une flexion avant debout ou assise et un étirement en « quatre ».</p>
<h2>Erreurs courantes</h2>
<ul>
<li>Sauter le retour au calme parce que vous êtes pressé. Même trois minutes aident.</li>
<li>Retenir son souffle.</li>
<li>De longs étirements statiques avant un entraînement intense ou explosif ; faites plutôt des mouvements dynamiques.</li>
</ul>
""",
}

POSTS_FR["breathing-techniques-for-calm"] = {
 "title": "Techniques de respiration pour se calmer : 4 exercices simples",
 "desc": "Quatre exercices de respiration faciles pour se calmer en quelques minutes : respiration abdominale, respiration carrée, expiration prolongée et 4-7-8, avec des conseils pour débutants.",
 "body": """
<p>La respiration est la seule fonction du corps qui s'exécute automatiquement mais que nous pouvons aussi contrôler. Un souffle lent et régulier signale au système nerveux que vous êtes en sécurité, c'est pourquoi on utilise les exercices de respiration pour se détendre, avant de dormir et dans les moments stressants. Voici quatre techniques simples à essayer dès aujourd'hui.</p>
<h2>Les bases</h2>
<ul>
<li>Asseyez-vous confortablement le dos droit ou allongez-vous.</li>
<li>Respirez par le nez sauf si la technique indique autre chose.</li>
<li>Ne forcez jamais. Le souffle doit paraître facile et silencieux.</li>
<li>Cinq minutes suffisent. De courtes séances régulières fonctionnent mieux qu'une longue.</li>
</ul>
[[butterfly.jpg|Une position assise confortable pour pratiquer la respiration]]
<h2>1. Respiration abdominale (diaphragmatique)</h2>
<p>Placez une main sur la poitrine et l'autre sur le ventre. Inspirez lentement par le nez de façon que le ventre se soulève plus que la poitrine ; expirez lentement et laissez le ventre s'abaisser. Continuez trois à cinq minutes. C'est la base de toutes les autres techniques.</p>
<h2>2. Respiration carrée</h2>
<p>Inspirez sur 4 temps, retenez 4, expirez sur 4, retenez 4, puis recommencez. Le rythme régulier concentre l'attention et est apprécié pour rester calme sous pression. Si quatre temps vous semblent longs, commencez par trois.</p>
<h2>3. Expiration prolongée</h2>
<p>Inspirez sur 4 temps et expirez sur 6 ou 8. Une expiration plus longue tend à relaxer, cette technique convient donc bien quand vous êtes tendu ou avez du mal à vous endormir.</p>
<h2>4. La respiration 4-7-8</h2>
<p>Inspirez silencieusement par le nez sur 4 temps, retenez 7, puis expirez lentement par la bouche sur 8. Commencez par quatre cycles seulement. Les rétentions peuvent sembler intenses, ne forcez donc pas.</p>
<h2>Conseils pour débutants</h2>
<ul>
<li>Pratiquez à la même heure chaque jour, par exemple au réveil ou avant de dormir.</li>
<li>Si vous avez des vertiges ou un malaise, revenez à une respiration normale.</li>
<li>Gardez les épaules et la mâchoire relâchées.</li>
<li>Si compter vous distrait, utilisez un guide visuel ou sonore.</li>
</ul>
[[relax.jpg|Être allongé est une autre position confortable pour pratiquer la respiration]]
<h2>Respiration guidée dans les applis</h2>
<p>TonnYog comprend un cercle de respiration guidée à rythme régulier (4 secondes d'inspiration, 4 secondes d'expiration) que vous pouvez activer pendant la pratique.</p>
""",
}

POSTS_FR["guided-breathing-circle-explained"] = {
 "title": "Qu'est-ce qu'un cercle de respiration guidée et pourquoi il fonctionne",
 "desc": "Un cercle de respiration guidée est un guide visuel pour respirer lentement. Découvrez comment il fonctionne, comment l'utiliser et à qui il profite.",
 "body": """
<p>Un cercle de respiration guidée est un outil simple : un cercle grandit pendant que vous inspirez et rétrécit pendant que vous expirez. En le suivant, vous respirez à un rythme régulier et lent sans avoir à compter ni à surveiller l'horloge.</p>
<h2>Pourquoi un guide visuel aide</h2>
<ul>
<li>Il retire le comptage de l'esprit, ce qui est plus facile pour les débutants.</li>
<li>Il maintient un rythme stable quand vous êtes distrait ou fatigué.</li>
<li>Il rend la pratique de la respiration moins abstraite et plus agréable.</li>
</ul>
<h2>Comment l'utiliser</h2>
<ol>
<li>Asseyez-vous ou allongez-vous confortablement et relâchez les épaules.</li>
<li>Inspirez par le nez pendant que le cercle s'agrandit.</li>
<li>Expirez lentement pendant qu'il rétrécit.</li>
<li>Continuez trois à cinq minutes et observez ce que ressent le corps.</li>
</ol>
[[twist.jpg|Une position assise calme pour pratiquer la respiration]]
<h2>Pour qui</h2>
<p>Pour toute personne qui veut respirer plus calmement : débutants, personnes que le comptage distrait et celles qui veulent se détendre pendant ou après l'exercice. Si le rythme vous semble trop rapide ou trop lent, vous pouvez le raccourcir ou l'allonger.</p>
<h2>Essayez-le dans une appli</h2>
<p>Dans TonnYog, vous pouvez activer un guide de respiration pendant la pratique : un rythme régulier de quatre secondes d'inspiration et quatre secondes d'expiration, accompagné de sons.</p>
""",
}

POSTS_FR["reduce-stress-in-3-minutes-breathing"] = {
 "title": "Comment réduire le stress en 3 minutes : respirer au travail",
 "desc": "Une pause respiration de 3 minutes à votre bureau pour réduire le stress : que faire, comment cela fonctionne et quand le répéter.",
 "body": """
<p>Quand le stress monte en pleine journée de travail, vous n'avez besoin ni d'une pièce calme ni d'un tapis. Une pause respiration de trois minutes à votre bureau peut vous aider à vous recentrer. Voici une routine simple.</p>
<h2>La remise à zéro en 3 minutes</h2>
<ol>
<li><strong>Asseyez-vous bien droit (30 secondes).</strong> Pieds au sol, épaules relâchées, mains sur les cuisses.</li>
<li><strong>Ralentissez le souffle (2 minutes).</strong> Inspirez par le nez sur quatre temps, expirez par le nez ou les lèvres pincées sur six. Gardez cela facile et silencieux.</li>
<li><strong>Scannez et relâchez (30 secondes).</strong> Repérez la mâchoire, les épaules et les mains et laissez-les s'assouplir.</li>
</ol>
<p>Une expiration plus longue tend à calmer le corps, c'est pourquoi elle est au cœur de cette routine.</p>
<h2>Ajoutez un étirement</h2>
<p>Si vous pouvez vous lever, faites une flexion avant douce pendant dix respirations, genoux souples. Elle détend la nuque et le dos après la position assise.</p>
[[fold.jpg|Une flexion avant debout pour une remise à zéro rapide]]
<p>Une torsion assise aide aussi à ouvrir la poitrine et le dos.</p>
[[twist.jpg|Une torsion assise]]
<h2>Quand le répéter</h2>
<ul>
<li>Avant une réunion ou une conversation difficile.</li>
<li>Après un e-mail ou un appel stressant.</li>
<li>Toutes les deux heures environ, comme habitude.</li>
</ul>
<p>Si les exercices de respiration vous donnent des vertiges ou de l'anxiété, revenez à une respiration normale. Cette approche est une pratique apaisante, pas un traitement médical.</p>
""",
}

POSTS_FR["breathing-exercises-before-sleep"] = {
 "title": "Respirer avant de dormir : des techniques pour se détendre",
 "desc": "Des techniques de respiration simples pour le soir : comment ralentir, détendre le corps et se préparer au sommeil, avec une courte routine à suivre.",
 "body": """
<p>Si votre esprit n'arrête pas de tourner la nuit, une respiration lente peut aider le corps à passer du mode alerte au mode repos. Ces techniques ne prennent que quelques minutes et ne demandent rien d'autre qu'un lit.</p>
<h2>Préparez-vous</h2>
<ul>
<li>Allongez-vous sur le dos avec un oreiller sous la tête, ou sur le côté si c'est plus confortable.</li>
<li>Tamisez la lumière et posez le téléphone.</li>
<li>Laissez les épaules, la mâchoire et les mains s'assouplir.</li>
</ul>
[[relax.jpg|Allongé dans une position détendue]]
<h2>Trois techniques</h2>
<p><strong>Expiration prolongée.</strong> Inspirez sur quatre temps, expirez sur six à huit. Répétez pendant trois à cinq minutes.</p>
<p><strong>Respiration abdominale.</strong> Posez une main sur le ventre et respirez de façon que la main monte à l'inspiration et descende à l'expiration.</p>
<p><strong>Respiration 4-7-8.</strong> Inspirez sur quatre temps, retenez sept, expirez sur huit. Commencez par quatre cycles et ne forcez pas.</p>
<h2>Une routine du soir facile</h2>
<ol>
<li>Mettez les pieds en l'air contre le mur ou sur des oreillers pendant deux minutes.</li>
<li>Faites cinq minutes d'expiration prolongée.</li>
<li>Arrêtez de compter et sentez simplement votre corps devenir plus lourd.</li>
</ol>
[[legsup.jpg|Jambes au mur, une posture de repos avant le sommeil]]
<h2>Si le sommeil ne vient pas</h2>
<p>Ne luttez pas. Gardez un souffle lent et détendu ; le repos lui-même est utile. Si les problèmes de sommeil durent des semaines, parlez-en à un médecin.</p>
""",
}

POSTS_FR["meditation-for-beginners-5-minutes"] = {
 "title": "Méditation pour débutants : comment commencer en 5 minutes",
 "desc": "Un guide simple pour débuter la méditation : comment s'asseoir, sur quoi se concentrer, combien de temps pratiquer et que faire quand l'esprit vagabonde.",
 "body": """
<p>Méditer, c'est simplement entraîner son attention. Vous n'avez pas à vider votre esprit ni à rester assis une heure. Cinq minutes par jour sont un bon début, et la compétence grandit avec une pratique régulière.</p>
<h2>Comment commencer</h2>
<ol>
<li><strong>Trouvez un endroit calme</strong> et asseyez-vous confortablement sur une chaise ou un coussin, le dos droit.</li>
<li><strong>Réglez un minuteur</strong> sur cinq minutes pour ne pas regarder l'horloge.</li>
<li><strong>Fermez les yeux</strong> ou adoucissez votre regard.</li>
<li><strong>Suivez le souffle.</strong> Remarquez l'air qui entre et qui sort, ou le soulèvement et l'abaissement du ventre.</li>
<li><strong>Quand l'esprit vagabonde,</strong> et il le fera, revenez calmement au souffle. Ce retour est la pratique, pas un échec.</li>
</ol>
[[halflotus.jpg|Une position assise pour la méditation]]
<h2>Questions courantes</h2>
<ul>
<li><strong>Dois-je croiser les jambes ?</strong> Non. Une chaise convient très bien.</li>
<li><strong>Et si je m'endors ?</strong> Essayez un autre moment de la journée ou asseyez-vous plus droit.</li>
<li><strong>Quand sentirai-je quelque chose ?</strong> Certaines personnes se sentent plus calmes tout de suite ; pour d'autres, l'effet apparaît après des semaines. Pratiquez sans attentes.</li>
</ul>
<h2>Créez l'habitude</h2>
<ul>
<li>Choisissez une heure fixe, par exemple après le réveil.</li>
<li>Commencez par cinq minutes et ajoutez une minute par semaine.</li>
<li>Utilisez un guide avec une cloche douce si le silence est difficile.</li>
</ul>
""",
}
