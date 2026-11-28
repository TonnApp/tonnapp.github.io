# Німецька версія блогу й хабів (порція 1: хаб «Yoga» і 15 статей). Підключається в build.py (цикл по мовах pl, de).
# Додавати можна порціями у blog_de_2.py, blog_de_3.py (з blog_de import HUB_DE, POSTS_DE).
# Формат тіла статті такий самий, як в posts.py: [[файл.jpg|підпис]] — картинка з img/blog/. Звертання — на «du», як на решті сайту.
# Назви програм TonnYog — як у німецькому застосунку (data/standardPrograms.ts).

BLOG_T_DE = {"blog": "Blog", "title": "Tonn-Blog – Yoga, Dehnen und Atmung: praktische Tipps",
             "desc": "Praktische Ratgeber zu Yoga für Einsteiger, Dehnen, Atmung und gesunden Gewohnheiten vom Team der Tonn-Apps.",
             "h1": "Tonn-Blog", "lead": "Praktische Ratgeber zu Yoga, Dehnen und Atmung.", "min": "Min. Lesezeit",
             "related": "Weitere Artikel", "tryh": "Übe mit der App", "get": "Bei Google Play laden",
             "soon": "ist in Entwicklung", "tryy": "Probiere in der Zwischenzeit die Übungen in TonnYog aus", "pub": "Veröffentlicht"}

DISCLAIMER_DE = ("Dieser Artikel dient nur der allgemeinen Information und ist keine medizinische Beratung. Wenn du schwanger oder verletzt bist "
                 "oder eine Erkrankung hast, sprich vor dem Start mit einem Arzt. Beende jede Übung, die stechende Schmerzen, Schwindel "
                 "oder Taubheit verursacht.")

HUB_DE = {}

HUB_DE["yoga"] = {
 "nav": "Yoga",
 "title": "Yoga: Tipps, Übungen, Dehnen und Atmung | Tonn",
 "desc": "Eine Sammlung praktischer Yoga-Ratgeber: Programme für Einsteiger, Yoga am Morgen und am Abend, Rückenpflege, Beweglichkeit, Spagat, Atmung und Meditation.",
 "h1": "Yoga: alle Ratgeber",
 "intro": ["Yoga ist eine Praxis aus Bewegung, Atmung und Aufmerksamkeit. Sie kann so sanft sein wie eine zehnminütige Dehnung am Abend oder so fordernd wie ein langer, kraftvoller Flow. Auf dieser Seite haben wir unsere praktischen Ratgeber gesammelt, damit du den passenden Einstieg findest und einem klaren Weg folgen kannst.",
           "Du weißt nicht, wo du anfangen sollst? Beginne mit dem Plan für Einsteiger, ergänze eine kurze Routine am Morgen oder Abend und nutze die Atem-Ratgeber zur Entspannung. Bewege dich stets in einem angenehmen Bereich und höre auf, wenn etwas wehtut."],
 "groups": ["Einstieg und tägliche Routinen", "Beweglichkeit, Dehnen und Spagat", "Atmung und Meditation"],
 "app_h": "Übe Yoga mit einer App",
 "app_p": "TonnYog ist eine Offline-Yoga-App für Android mit 30-Tage-Programmen, Übungen mit Sprachanleitung, einem Übungskatalog mit Bildern und einem Baukasten für eigene Programme.",
}

POSTS_DE = {}

POSTS_DE["yoga-for-beginners-at-home"] = {
 "title": "Yoga für Einsteiger zu Hause: ein einfacher 30-Tage-Plan",
 "desc": "Starte zu Hause mit Yoga: ein einfacher 30-Tage-Plan für Einsteiger – wie oft du üben solltest, welche Übungen du zuerst lernst und wie du typische Fehler vermeidest.",
 "body": """
<p>Du brauchst weder ein Studio noch besondere Ausrüstung noch Beweglichkeit, um mit Yoga zu beginnen. Eine ruhige Ecke, eine Matte (oder ein fester Teppich) und 10–15 Minuten genügen. Dieser Ratgeber zeigt, was du vorbereiten solltest, welche Übungen du zuerst lernst und wie du eine 30-Tage-Gewohnheit aufbaust, die du wirklich durchhalten kannst.</p>
<h2>Bevor du anfängst</h2>
<ul>
<li><strong>Platz und Zeit.</strong> Wähle einen Ort, an dem du die Arme seitlich ausstrecken kannst. Übe auf nüchternen Magen oder zwei Stunden nach einer Mahlzeit.</li>
<li><strong>Kleidung.</strong> Alles, was dich frei bewegen lässt. Yoga übt man barfuß.</li>
<li><strong>Ziel.</strong> Plane am Anfang drei bis vier Einheiten pro Woche ein. Kurze, regelmäßige Praxis ist besser als eine lange Einheit im Monat.</li>
<li><strong>Atmung.</strong> Atme durch die Nase, gleichmäßig und ohne den Atem anzuhalten. Wenn du in einer Übung nicht ruhig atmen kannst, gehe etwas zurück.</li>
</ul>
<h2>Sechs Übungen für den Anfang</h2>
<p><strong>1. Herabschauender Hund.</strong> Dehnt die Rückseite der Beine und die Schultern. Beuge die Knie leicht, wenn die Oberschenkelrückseiten verspannt sind, und drücke den Boden mit den Händen weg.</p>
[[dog.jpg|Herabschauender Hund]]
<p><strong>2. Katze-Kuh.</strong> Ein sanftes Aufwärmen der Wirbelsäule im Vierfüßlerstand: Beim Ausatmen rundest du den Rücken, beim Einatmen hebst du die Brust.</p>
[[catcow.jpg|Katze-Kuh-Haltung]]
<p><strong>3. Sphinx.</strong> Eine sanfte Rückbeuge, die die Brust öffnet und den unteren Rücken ohne Anstrengung kräftigt.</p>
[[sphinx.jpg|Sphinx-Haltung]]
<p><strong>4. Tiefer Ausfallschritt.</strong> Öffnet die Hüften und kräftigt die Beine. Halte das vordere Knie über dem Knöchel und die Schultern entspannt; setze das hintere Knie auf den Boden, wenn du mehr Halt brauchst.</p>
[[lunge.jpg|Tiefer Ausfallschritt]]
<p><strong>5. Kindhaltung.</strong> Eine Ruheposition, zu der du jederzeit zurückkehren kannst. Setze dich auf die Fersen, strecke die Arme nach vorn und lege die Stirn auf dem Boden ab.</p>
[[child.jpg|Kindhaltung, eine Ruheposition]]
<p><strong>6. Schmetterling.</strong> Eine Sitzübung für die Hüften. Sitze aufrecht und lass die Knie von selbst sinken; drücke sie nicht nach unten.</p>
<h2>Der 30-Tage-Plan</h2>
<ul>
<li><strong>Tag 1–7: Grundlagen.</strong> 10–15 Minuten. Lerne die sechs Übungen oben, halte jede 3–5 Atemzüge lang und beende die Einheit mit einer kurzen Ruhe auf dem Rücken.</li>
<li><strong>Tag 8–14: Ausfallschritte und Vorbeugen ergänzen.</strong> 15 Minuten. Wiederhole die Abfolge auf beiden Seiten und füge am Ende eine Minute ruhige Atmung hinzu.</li>
<li><strong>Tag 15–21: Kraft und Balance.</strong> 15–20 Minuten. Halte die Übungen etwas länger (5–8 Atemzüge).</li>
<li><strong>Tag 22–30: Flow.</strong> 20 Minuten. Verbinde die Übungen zu einer fließenden Abfolge und beende sie mit fünf Minuten Entspannung.</li>
</ul>
<p>Plane ein bis zwei Ruhetage pro Woche ein. Wenn du einen Tag auslässt, mach einfach dort weiter, wo du aufgehört hast; versuche nicht, es nachzuholen.</p>
<h2>Typische Anfängerfehler</h2>
<ul>
<li>Eine Übung erzwingen, damit sie wie auf dem Foto aussieht. Es geht nicht um Tiefe, sondern um bequeme Atmung.</li>
<li>Den Atem anhalten oder in kurzen Stößen atmen.</li>
<li>Aufwärmen und Abkühlen überspringen.</li>
<li>Trotz stechenden Schmerzes weiterüben. Eine Dehnung soll sich wie sanfte Spannung anfühlen, nie wie Schmerz.</li>
<li>Dich mit anderen vergleichen. Jeder Körper ist anders.</li>
</ul>
<h2>So wird es leichter</h2>
<p>Ein fertiges Programm nimmt dir den schwierigsten Teil ab: zu entscheiden, was du jeden Tag machst. Die TonnYog-App hat einen 30-Tage-Kurs für Einsteiger, Übungen mit Sprachanleitung, einen Übungskatalog mit Bildern und funktioniert komplett offline, sodass du überall üben kannst.</p>
""",
}

POSTS_DE["morning-yoga-10-minute-routine"] = {
 "title": "Yoga am Morgen: eine 10-Minuten-Routine für einen guten Start in den Tag",
 "desc": "Eine einfache 10-Minuten-Routine für Yoga am Morgen: sanfte Übungen, die den Körper wecken, die Konzentration verbessern und dem Tag einen ruhigen Auftakt geben.",
 "body": """
<p>Zehn Minuten sanfte Bewegung am Morgen können steife Gelenke wecken, den Kreislauf anregen und dir einen ruhigen Start geben, bevor der Tag hektisch wird. Du brauchst weder eine Matte noch Erfahrung: Die folgenden Übungen sind einfach und lassen sich direkt neben dem Bett ausführen.</p>
<h2>Bevor du beginnst</h2>
<ul>
<li>Trinke ein Glas Wasser und öffne, wenn möglich, ein Fenster.</li>
<li>Bewege dich langsam. Morgens ist der Körper steifer als abends, also erzwinge nie eine Dehnung.</li>
<li>Atme durch die Nase und verbinde jede Bewegung mit einem Atemzug.</li>
</ul>
<h2>Die Routine</h2>
<p><strong>1. Stehendes Strecken nach oben (1 Minute).</strong> Stelle dich aufrecht hin, hebe beim Einatmen die Arme über den Kopf und senke sie beim Ausatmen. Wiederhole fünf- bis sechsmal langsam, um Schultern und Körperseiten zu wecken.</p>
[[reach.jpg|Stehendes Strecken nach oben]]
<p><strong>2. Stehende Vorbeuge (1 Minute).</strong> Beuge dich aus der Hüfte, lass den Kopf schwer hängen und beuge die Knie so weit, wie du es brauchst. Atme tief und lass die Beinrückseiten locker werden.</p>
[[fold.jpg|Stehende Vorbeuge]]
<p><strong>3. Katze-Kuh (2 Minuten).</strong> Runde im Vierfüßlerstand beim Ausatmen den Rücken und hebe beim Einatmen die Brust. Das wärmt die Wirbelsäule sanft auf.</p>
[[catcow.jpg|Katze-Kuh-Haltung]]
<p><strong>4. Herabschauender Hund (1–2 Minuten).</strong> Drücke den Boden weg und „radle“ mit den Füßen, indem du abwechselnd ein Knie beugst. Diese Übung dehnt die gesamte Körperrückseite.</p>
[[dog.jpg|Herabschauender Hund]]
<p><strong>5. Tiefer Ausfallschritt (1 Minute pro Seite).</strong> Öffnet die Hüftvorderseite und die Oberschenkel. Halte den Oberkörper aufrecht.</p>
<p><strong>6. Kindhaltung (1 Minute).</strong> Ruhe, atme und setze dir eine Absicht für den Tag.</p>
<h2>Mach daraus eine Gewohnheit</h2>
<p>Führe die Routine jeden Morgen zur gleichen Zeit aus, direkt nach dem Aufwachen oder Zähneputzen. Kurz und regelmäßig ist besser als lang und selten. Wenn du einen Tag verpasst, mach am nächsten Morgen einfach weiter.</p>
<p>Die TonnYog-App hat Schnellprogramme wie „Morgendliches Aufwärmen“ mit Sprachanleitung, sodass du nicht auf den Bildschirm schauen musst.</p>
""",
}

POSTS_DE["bedtime-yoga-for-better-sleep"] = {
 "title": "Yoga vor dem Schlafen: 5 Übungen für schnelleres Einschlafen",
 "desc": "Fünf sanfte Yoga-Übungen vor dem Schlafengehen, die Verspannungen lösen, den Atem verlangsamen und den Körper auf erholsamen Schlaf vorbereiten.",
 "body": """
<p>Eine ruhige Abendroutine sagt deinem Körper, dass es Zeit zum Ausruhen ist. Sanftes, langsames Yoga vor dem Schlafen löst die Anspannung des Tages und verlangsamt den Atem, was vielen beim Einschlafen hilft. Halte das Licht gedimmt, den Raum warm und das Tempo ruhig.</p>
<h2>Fünf Übungen für den Abend</h2>
<p><strong>1. Beine an der Wand (3–5 Minuten).</strong> Lege dich auf den Rücken und lege die Beine an einer Wand hoch. Eine klassische entspannende Übung für müde Beine.</p>
[[legsup.jpg|Beine an der Wand]]
<p><strong>2. Kindhaltung (1–2 Minuten).</strong> Setze dich auf die Fersen und lege die Stirn auf dem Boden ab. Atme in den Rücken.</p>
[[child.jpg|Kindhaltung]]
<p><strong>3. Glückliches Baby (1 Minute).</strong> Fasse auf dem Rücken liegend die Füße oder Schienbeine und wiege dich sanft von Seite zu Seite, um unteren Rücken und Hüften zu lösen.</p>
[[happy.jpg|Glückliches Baby]]
<p><strong>4. Liegende Drehung (1 Minute pro Seite).</strong> Lege die Knie zu einer Seite ab, während die Schultern am Boden bleiben. Eine weiche Drehung entspannt die Wirbelsäule.</p>
[[recltwist.jpg|Liegende Drehung]]
<p><strong>5. Liegender Schmetterling (2–3 Minuten).</strong> Bringe die Fußsohlen zusammen und lass die Knie nach außen sinken. Stütze sie bei Bedarf mit Kissen.</p>
<h2>Zum Abschluss: Atmung</h2>
<p>Lege dich auf den Rücken und atme so, dass das Ausatmen etwas länger ist als das Einatmen, zum Beispiel vier Zähler ein und sechs aus. Nach fünf Minuten fühlst du dich wahrscheinlich schwerer und ruhiger.</p>
<h2>Tipps</h2>
<ul>
<li>Vermeide tiefe oder kräftige Dehnungen vor dem Schlafen; sie können zu anregend sein.</li>
<li>Schalte Bildschirme mindestens 30 Minuten vor Ende der Routine aus.</li>
<li>Mache die Routine täglich, damit sie zum Signal fürs Einschlafen wird.</li>
</ul>
<p>Die TonnYog-App enthält das Programm „Beruhigungsmittel für die Nacht“, das genau dafür gemacht ist.</p>
""",
}

POSTS_DE["yoga-for-back-pain-office-workers"] = {
 "title": "Yoga für den Rücken: sanfte Übungen für Schreibtischarbeiter",
 "desc": "Sanfte Yoga-Übungen für den Rücken nach langem Sitzen: wie du Steifheit löst, welche Übungen sich eignen und was du vermeiden solltest.",
 "body": """
<p>Lange Stunden am Schreibtisch verspannen die Hüften, runden die Schultern und machen den unteren Rücken steif. Sanftes Yoga kann die Beweglichkeit zurückbringen und den alltäglichen Druck lindern. Dieser Artikel behandelt gewöhnliche Steifheit, keine Verletzungen oder starken Schmerzen: Wenn du akute Rückenschmerzen, Taubheitsgefühle oder eine diagnostizierte Erkrankung hast, sprich vor dem Üben mit einem Arzt.</p>
<h2>Sanfte Übungen zum Ausprobieren</h2>
<p><strong>Katze-Kuh.</strong> Bewegt die ganze Wirbelsäule. Mache 8–10 langsame Runden im Rhythmus deines Atems.</p>
[[catcow.jpg|Katze-Kuh-Haltung]]
<p><strong>Kindhaltung.</strong> Verlängert den Rücken und entspannt die Muskeln. Bleibe 5–8 Atemzüge lang.</p>
[[child.jpg|Kindhaltung]]
<p><strong>Tiefe Kobra.</strong> Eine kleine, sanfte Rückbeuge, die die Rückenmuskeln weckt. Halte die Ellbogen nah am Körper und den Nacken lang.</p>
[[cobra.jpg|Tiefe Kobra]]
<p><strong>Knie zur Brust.</strong> Umfasse auf dem Rücken liegend die Knie und wiege dich sanft, um den unteren Rücken zu lösen.</p>
[[kneeschest.jpg|Knie zur Brust]]
<p><strong>Liegende Drehung.</strong> Eine weiche Rotation für die Wirbelsäule und die Körperseiten.</p>
<h2>So übst du</h2>
<ul>
<li>Mache jeden Tag eine kurze Abfolge, am besten abends oder in einer Pause.</li>
<li>Bewege dich langsam und bleibe in einem angenehmen Bereich.</li>
<li>Stehe nach 45–60 Minuten Sitzen auf und bewege dich; keine Übung gleicht einen ganzen Tag ohne Bewegung aus.</li>
</ul>
<h2>Was du vermeiden solltest</h2>
<ul>
<li>Tiefe Vorbeugen mit gestreckten Beinen, wenn der untere Rücken empfindlich ist; beuge stattdessen die Knie.</li>
<li>Drehungen oder tiefe Rückbeugen erzwingen.</li>
<li>Jede Bewegung, die stechenden Schmerz, Kribbeln oder Taubheit in den Beinen verursacht.</li>
</ul>
<p>Die TonnYog-App hat das Schnellprogramm „Gesundes Rückgrat“ und einen Übungskatalog mit Schritt-für-Schritt-Beschreibungen.</p>
""",
}

POSTS_DE["yoga-for-men-myths-and-benefits"] = {
 "title": "Yoga für Männer: Mythen, Vorteile und der Einstieg",
 "desc": "Yoga für Männer: verbreitete Mythen über Beweglichkeit, die Vorteile für Kraft und Regeneration und ein einfacher Einstiegsplan.",
 "body": """
<p>Viele Männer meiden Yoga wegen einiger hartnäckiger Mythen. Tatsächlich ist Yoga eine praktische Ergänzung zu Krafttraining, Laufen und Schreibtischarbeit. Hier siehst du, was stimmt und wie du anfängst.</p>
<h2>Verbreitete Mythen</h2>
<ul>
<li><strong>„Ich bin nicht beweglich genug.“</strong> Durch Yoga wirst du beweglich. Niemand muss beweglich anfangen.</li>
<li><strong>„Es ist nicht anstrengend genug.“</strong> Einen Ausfallschritt oder einen Unterarmstütz eine Minute lang bei ruhiger Atmung zu halten, ist fordernd.</li>
<li><strong>„Das ist nur etwas für Frauen.“</strong> Yoga wurde jahrhundertelang überwiegend von Männern praktiziert und wird von vielen Sportlern genutzt.</li>
</ul>
<h2>Was es dir bringt</h2>
<ul>
<li>Mehr Bewegungsumfang in Hüften und Schultern, die Kniebeugen und Drücken oft begrenzen.</li>
<li>Eine stärkere Körpermitte und besseres Gleichgewicht.</li>
<li>Ruhigere Atmung und schnellere mentale Erholung nach stressigen Tagen.</li>
</ul>
<h2>Wo du anfangen kannst</h2>
<p><strong>Der Herabschauende Hund</strong> dehnt die Beinrückseiten und die Schultern.</p>
[[dog.jpg|Herabschauender Hund]]
<p><strong>Der tiefe Ausfallschritt</strong> öffnet die Hüftbeuger, die vom Sitzen verkürzen.</p>
[[lunge.jpg|Tiefer Ausfallschritt]]
<p><strong>Die Taube</strong> ist eine tiefe Hüftöffnung; gehe langsam hinein und nutze Kissen als Stütze.</p>
[[pigeon.jpg|Taube]]
<p>Beginne mit zwei bis drei Einheiten pro Woche zu je 15–20 Minuten, an Ruhetagen oder nach dem Training. Füge eine längere Einheit hinzu, wenn du dich sicher fühlst.</p>
<p>TonnYog hat Programme für Einsteiger und Fortgeschrittene; du kannst eine kurze Routine für nach dem Fitnessstudio wählen.</p>
""",
}

POSTS_DE["how-long-to-hold-yoga-poses"] = {
 "title": "Wie lange solltest du jede Yoga-Übung halten?",
 "desc": "Wie lange du Yoga-Übungen halten solltest: einfache Richtwerte für Einsteiger je nach Übungstyp, Zeichen, dass du aus der Haltung gehen solltest, und wie du die Zeit sicher steigerst.",
 "body": """
<p>Eine der häufigsten Fragen von Einsteigern lautet, wie lange man in jeder Haltung bleiben soll. Es gibt keine magische Zahl, aber sinnvolle Richtwerte. Das beste Maß ist dein Atem: Kannst du ruhig und gleichmäßig atmen, kannst du bleiben; wird der Atem unruhig, ist es Zeit, die Haltung zu verlassen.</p>
<h2>Kurzer Überblick</h2>
<ul>
<li><strong>Einsteiger, die meisten Übungen:</strong> 15–30 Sekunden, etwa 3–5 langsame Atemzüge.</li>
<li><strong>Stehende Übungen</strong> (wie Krieger II): 30–60 Sekunden pro Seite.</li>
<li><strong>Gleichgewichtsübungen</strong> (wie der Baum): 15–30 Sekunden pro Seite. Gleichgewicht ermüdet, daher ist kürzer völlig in Ordnung.</li>
<li><strong>Sitzende Übungen und Vorbeugen:</strong> 30–60 Sekunden, mit mehr Erfahrung bis zu 1–2 Minuten.</li>
<li><strong>Entspannende Übungen:</strong> 3–5 Minuten mit voller Unterstützung.</li>
<li><strong>Abschlussentspannung (Savasana):</strong> 5–10 Minuten.</li>
<li><strong>Fließende Abfolgen:</strong> in der Regel ein Atemzug pro Bewegung.</li>
</ul>
[[triangle.jpg|Dreieck: eine stehende Übung, 30–60 Sekunden pro Seite]]
<h2>Warum die Zeit wichtig ist</h2>
<p>Kurze Haltezeiten schulen Wahrnehmung und Körperkontrolle. Längere Haltezeiten lassen die Muskeln entspannen und sich verlängern und trainieren Geduld und gleichmäßige Atmung. Eine gute Einheit mischt: kürzere aktive Übungen, längere passive Dehnungen und eine Abschlussruhe.</p>
<h2>Zeichen, dass es Zeit ist, die Haltung zu verlassen</h2>
<ul>
<li>Stechender, einklemmender oder brennender Schmerz, besonders in den Gelenken.</li>
<li>Taubheit oder Kribbeln.</li>
<li>Schwindel oder Atemnot.</li>
<li>Zittern, das stärker wird und dir die Kontrolle über die Haltung nimmt.</li>
</ul>
<p>Leichte Muskelspannung oder sanftes Zittern in den Beinen ist normal. Stechender Schmerz nicht.</p>
[[child.jpg|Kindhaltung: eine Ruheposition, in der du eine Minute oder länger bleiben kannst]]
<h2>So hältst du sicher länger</h2>
<ul>
<li>Füge nur jeweils 5 Sekunden hinzu. Steigere dich langsam über Wochen, nicht über Tage.</li>
<li>Zähle Atemzüge statt Sekunden, wenn dich der Blick auf die Uhr verspannt.</li>
<li>Nutze Hilfsmittel wie Blöcke oder eine Wand, damit die Übung gut haltbar wird.</li>
<li>Halte beide Seiten immer gleich lang.</li>
<li>Verlasse die Haltung so langsam, wie du hineingegangen bist.</li>
</ul>
<h2>Die Zeit in der App einstellen</h2>
<p>In TonnYog hat jede Übung eine empfohlene Zeit, die du in 5-Sekunden-Schritten an dein Niveau anpassen kannst, mit gesprochenen Anweisungen und einem Countdown, die dir sagen, wann du wechseln sollst. Die App funktioniert offline, sodass du überall üben kannst.</p>
""",
}

POSTS_DE["improve-flexibility-in-30-days"] = {
 "title": "Beweglichkeit in 30 Tagen verbessern: ein realistischer Plan",
 "desc": "Ein realistischer 30-Tage-Plan für mehr Beweglichkeit: wie oft du dehnen solltest, welche Dehnungen am besten wirken und wie du Fortschritte festhältst.",
 "body": """
<p>Dreißig Tage machen dich nicht zum Schlangenmenschen, reichen aber aus, um dich deutlich lockerer zu fühlen und eine dauerhafte Gewohnheit aufzubauen. Beweglichkeit verbessert sich durch regelmäßiges, geduldiges Üben statt durch extreme Dehnungen.</p>
<h2>Die Grundsätze</h2>
<ul>
<li><strong>Häufigkeit schlägt Intensität.</strong> Zehn bis fünfzehn Minuten an fünf Tagen pro Woche sind besser als eine lange Einheit.</li>
<li><strong>Wärme dich auf.</strong> Ein paar Minuten leichte Bewegung vor dem Dehnen.</li>
<li><strong>Halten, nicht wippen.</strong> Bleibe 30–60 Sekunden in jeder Dehnung und atme langsam.</li>
<li><strong>Dehne bis zur Spannung, nicht bis zum Schmerz.</strong> Ziel ist ein leichter bis mäßiger Zug.</li>
</ul>
<h2>Grunddehnungen</h2>
<p><strong>Sitzende Vorbeuge</strong> für die Beinrückseiten und die Wirbelsäule.</p>
[[seatedfold.jpg|Sitzende Vorbeuge]]
<p><strong>Pyramide</strong> für die Oberschenkelrückseiten.</p>
[[pyramid.jpg|Pyramide]]
<p><strong>Schmetterling</strong> für die Oberschenkelinnenseiten und die Hüften.</p>
[[butterfly.jpg|Schmetterling]]
<p>Ergänze einen tiefen Ausfallschritt für die Hüftbeuger und eine Schulterdehnung, wenn du viel sitzt.</p>
<h2>Die 30 Tage</h2>
<ul>
<li><strong>Woche 1:</strong> 10 Minuten, fünf Tage. Lerne die Dehnungen kennen und merke, wo du verspannt bist.</li>
<li><strong>Woche 2:</strong> 12–15 Minuten. Füge eine zweite Runde der schwierigsten Dehnung hinzu.</li>
<li><strong>Woche 3:</strong> 15 Minuten. Halte jede Dehnung etwas länger.</li>
<li><strong>Woche 4:</strong> 15–20 Minuten. Wiederhole den Test aus der ersten Woche.</li>
</ul>
<h2>Fortschritte festhalten</h2>
<p>Notiere dir am ersten Tag, wie weit du in der sitzenden Vorbeuge kommst, und wiederhole den Test an Tag 30. Sichtbare Fortschritte halten die Motivation hoch.</p>
""",
}

POSTS_DE["how-to-do-the-splits"] = {
 "title": "So gelingt der Spagat: ein sicherer Schritt-für-Schritt-Plan",
 "desc": "Ein sicherer Plan auf dem Weg zum Spagat: Aufwärmen, die besten Dehnungen, wie lange du sie hältst, wie oft du übst und welche Fehler du vermeiden solltest.",
 "body": """
<p>Der Spagat sieht beeindruckend aus, ist aber keine Gabe für wenige Glückliche. Mit einer sicheren Routine und Geduld können sich die meisten gesunden Menschen ihm annähern. Sei aber realistisch: Es dauert Wochen oder Monate, und der Zeitrahmen hängt von deiner Ausgangsbeweglichkeit, deinem Alter und deiner Regelmäßigkeit ab.</p>
<h2>Zwei Arten des Spagats</h2>
<p>Der <strong>Frontspagat</strong> (ein Bein vorn, eins hinten) braucht bewegliche Oberschenkelrückseiten und Hüftbeuger. Der <strong>Seitspagat</strong> (Beine zur Seite) braucht geöffnete Oberschenkelinnenseiten. Wähle einen und trainiere ihn zuerst; die Dehnungen überschneiden sich ein wenig.</p>
[[straddle.jpg|Der Seitspagat]]
<h2>Zuerst aufwärmen</h2>
<p>Dehne nie kalte Muskeln. Nimm dir 5–10 Minuten für zügiges Gehen auf der Stelle, Beinschwingen, sanfte Kniebeugen und Ausfallschritte, bis dir warm ist. Ein warmer Muskel dehnt sich weiter und mit geringerem Risiko.</p>
<h2>Die besten Dehnungen</h2>
<ul>
<li><strong>Tiefer Ausfallschritt.</strong> Öffnet die Hüftbeuger des hinteren Beins. Halte die Hüften gerade.</li>
<li><strong>Pyramide.</strong> Eine Vorbeuge mit gestrecktem vorderem Bein für die Oberschenkelrückseiten.</li>
<li><strong>Halber Spagat.</strong> Hüften nach hinten über das hintere Knie, vorderes Bein gestreckt, sanft nach vorn beugen.</li>
<li><strong>Schmetterling.</strong> Öffnet die Oberschenkelinnenseiten, nützlich für den Seitspagat.</li>
</ul>
[[lunge.jpg|Tiefer Ausfallschritt für die Hüftbeuger]]
[[pyramid.jpg|Pyramide für die Oberschenkelrückseiten]]
<h2>So übst du</h2>
<ul>
<li>Trainiere drei- bis viermal pro Woche; gönne den Muskeln zwischen harten Einheiten einen Ruhetag.</li>
<li>Halte jede Dehnung 30–60 Sekunden und atme langsam. Mit jedem Ausatmen kannst du etwas tiefer sinken.</li>
<li>Wippe nie. Wippen löst einen Schutzreflex aus und erhöht das Zerrungsrisiko.</li>
<li>Nutze Unterstützung: Blöcke, Kissen oder eine gefaltete Decke unter den Händen oder der Hüfte. Unterstützung lässt dich entspannen, und entspannte Muskeln verlängern sich.</li>
<li>Übe beide Seiten, auch wenn eine beweglicher ist.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li><strong>Erzwingen.</strong> Schmerz bedeutet Stopp. Ziele auf kräftige, aber erträgliche Spannung.</li>
<li><strong>Die Hüften verdrehen.</strong> Halte beim Frontspagat die Hüften gerade und die Zehen des hinteren Fußes nach unten gerichtet oder sauber gedreht, nicht nach außen gerollt.</li>
<li><strong>Die Hüftbeuger vernachlässigen.</strong> Viele dehnen nur die Oberschenkelrückseiten und wundern sich, warum der Fortschritt stockt.</li>
<li><strong>Ruhe auslassen.</strong> Beweglichkeit verbessert sich während der Erholung. Überdehnen reizt die Muskeln und bremst den Fortschritt.</li>
</ul>
<h2>Eine Wochenvorlage</h2>
<p>Tag 1: Ausfallschritt und Pyramide. Tag 2: Ruhe oder ein Spaziergang. Tag 3: Halber Spagat und Schmetterling. Tag 4: Ruhe. Tag 5: alle Dehnungen, etwas länger. Wochenende: sanfte Mobilisation. Notiere den Abstand zwischen Hüfte und Boden, damit du Fortschritte siehst.</p>
<h2>Lass eine App planen</h2>
<p>Viele der obigen Übungen kannst du in TonnYog üben.</p>
""",
}

POSTS_DE["middle-splits-step-by-step"] = {
 "title": "Seitspagat: ein Schritt-für-Schritt-Plan",
 "desc": "Wie du sicher auf den Seitspagat hinarbeitest: Aufwärmen, wichtige Dehnungen, wie oft du übst und typische Fehler.",
 "body": """
<p>Der Seitspagat braucht geöffnete Oberschenkelinnenseiten und entspannte Hüften. Der Fortschritt dauert Wochen bis Monate und hängt vom Ausgangspunkt ab. Geduldige, regelmäßige Arbeit mit Atmung funktioniert; Erzwingen führt nur zu Zerrungen.</p>
<h2>Aufwärmen</h2>
<p>Nimm dir 5–10 Minuten für zügiges Gehen, Beinschwingen und seitliche Ausfallschritte, bis dir warm ist. Dehne nie kalt.</p>
<h2>Wichtige Dehnungen</h2>
<p><strong>Weite Vorbeuge.</strong> Füße weit auseinander, beuge dich aus der Hüfte mit langer Wirbelsäule nach vorn.</p>
[[widefold.jpg|Weite Vorbeuge]]
<p><strong>Seitlicher Ausfallschritt.</strong> Sinke zu einer Seite, das andere Bein bleibt gestreckt, und wechsle die Seiten.</p>
[[sidelunge.jpg|Seitlicher Ausfallschritt]]
<p><strong>Frosch.</strong> Eine tiefe Öffnung der Oberschenkelinnenseiten; lege ein Kissen unter die Knie.</p>
[[frog.jpg|Frosch]]
<p>Übe außerdem den Schmetterling und die sitzende Grätschvorbeuge.</p>
<h2>So übst du</h2>
<ul>
<li>Trainiere 3–4 Mal pro Woche; dazwischen ruhen.</li>
<li>Halte jede Dehnung 30–60 Sekunden.</li>
<li>Entspanne die Hüften und lass die Schwerkraft arbeiten.</li>
<li>Wippe nicht und höre bei stechendem Schmerz auf, besonders am Knie.</li>
</ul>
<h2>Typische Fehler</h2>
<ul>
<li>Die Zehen so ausrichten, dass die Knie verdreht werden; halte die Knie in einer Linie mit den Zehen.</li>
<li>Den Rücken runden, statt sich aus der Hüfte zu beugen.</li>
<li>Zu schnell vorgehen: Fortschritte von wenigen Zentimetern im Monat sind normal.</li>
</ul>
""",
}

POSTS_DE["stretching-after-workout"] = {
 "title": "Dehnen nach dem Training: was, wie lange und warum",
 "desc": "So dehnst du nach dem Sport: welche Muskeln du dehnen solltest, wie lange du jede Dehnung hältst und welche Fehler du vermeiden solltest.",
 "body": """
<p>Kurzes Dehnen nach dem Training hilft dem Körper, sich zu beruhigen, und hält die Gelenke beweglich. Es beseitigt nicht jeden Muskelkater, ist aber ein angenehmes Abkühlen und eine gute Gewohnheit für die Beweglichkeit. Dehne, wenn die Muskeln warm sind, direkt nach deiner Einheit.</p>
<h2>Die Grundregeln</h2>
<ul>
<li>Nimm dir 5–10 Minuten und konzentriere dich auf die Muskeln, die du gerade benutzt hast.</li>
<li>Halte jede Dehnung 20–40 Sekunden ohne Wippen.</li>
<li>Atme langsam und entspanne dich mit jedem Ausatmen tiefer in die Dehnung.</li>
<li>Dehne bis zu leichter Spannung, nie bis zum Schmerz.</li>
</ul>
<h2>Ein einfaches Abkühlen</h2>
<p><strong>Dehnung des Oberschenkelstreckers.</strong> Fasse im Stehen den Fuß hinter dir und halte die Knie zusammen. Nutze die Wand für das Gleichgewicht.</p>
[[quadwall.jpg|Stehende Dehnung des Oberschenkelstreckers an der Wand]]
<p><strong>Wadendehnung.</strong> Drücke die Ferse nach unten, das Bein hinten gestreckt, die Hände an einer Wand.</p>
[[calfwall.jpg|Wadendehnung an der Wand]]
<p><strong>Brustdehnung.</strong> Öffne die Arme hinter dem Rücken, um die Brust nach Druckübungen zu lösen.</p>
[[chest.jpg|Brustdehnung]]
<p><strong>Oberschenkelrückseiten und Hüften.</strong> Eine stehende oder sitzende Vorbeuge und eine Dehnung im „Vierer“.</p>
<h2>Typische Fehler</h2>
<ul>
<li>Das Abkühlen auslassen, weil du es eilig hast. Schon drei Minuten helfen.</li>
<li>Den Atem anhalten.</li>
<li>Lange statische Dehnungen vor einem schweren oder explosiven Training; mache stattdessen dynamische Bewegungen.</li>
</ul>
""",
}

POSTS_DE["breathing-techniques-for-calm"] = {
 "title": "Atemtechniken für mehr Ruhe: 4 einfache Übungen",
 "desc": "Vier leichte Atemübungen, die in wenigen Minuten beruhigen: Bauchatmung, Box-Atmung, verlängertes Ausatmen und 4-7-8, mit Tipps für Einsteiger.",
 "body": """
<p>Die Atmung ist die einzige Körperfunktion, die automatisch abläuft und die wir trotzdem bewusst steuern können. Langsames, gleichmäßiges Atmen signalisiert dem Nervensystem, dass du in Sicherheit bist; deshalb nutzt man Atemübungen zur Entspannung, vor dem Schlafen und in stressigen Momenten. Hier sind vier einfache Techniken, die du heute ausprobieren kannst.</p>
<h2>Die Grundlagen</h2>
<ul>
<li>Setze dich bequem mit geradem Rücken hin oder lege dich hin.</li>
<li>Atme durch die Nase, sofern die Technik nichts anderes vorgibt.</li>
<li>Strenge dich nie an. Der Atem soll sich leicht und leise anfühlen.</li>
<li>Fünf Minuten genügen. Regelmäßige kurze Einheiten wirken besser als eine lange.</li>
</ul>
[[butterfly.jpg|Eine bequeme Sitzposition für die Atemübung]]
<h2>1. Bauchatmung (Zwerchfellatmung)</h2>
<p>Lege eine Hand auf die Brust und eine auf den Bauch. Atme langsam durch die Nase ein, sodass sich der Bauch stärker hebt als die Brust; atme langsam aus und lass den Bauch sinken. Mache drei bis fünf Minuten weiter. Das ist die Grundlage aller anderen Techniken.</p>
<h2>2. Box-Atmung</h2>
<p>Atme 4 Zähler ein, halte 4, atme 4 aus, halte 4 und wiederhole. Der gleichmäßige Rhythmus bündelt die Aufmerksamkeit und ist beliebt, um unter Druck ruhig zu bleiben. Wenn vier Zähler zu lang sind, beginne mit drei.</p>
<h2>3. Verlängertes Ausatmen</h2>
<p>Atme 4 Zähler ein und 6 oder 8 aus. Ein längeres Ausatmen wirkt in der Regel entspannend, daher eignet sich diese Technik, wenn du angespannt bist oder schlecht einschläfst.</p>
<h2>4. Die 4-7-8-Atmung</h2>
<p>Atme leise 4 Zähler durch die Nase ein, halte 7 und atme 8 Zähler langsam durch den Mund aus. Beginne mit nur vier Durchgängen. Das Anhalten des Atems kann intensiv sein, also dränge dich nicht.</p>
<h2>Tipps für Einsteiger</h2>
<ul>
<li>Übe jeden Tag zur gleichen Zeit, zum Beispiel nach dem Aufwachen oder vor dem Schlafen.</li>
<li>Wenn dir schwindelig wird oder du dich unwohl fühlst, kehre zur normalen Atmung zurück.</li>
<li>Halte Schultern und Kiefer entspannt.</li>
<li>Wenn dich das Zählen ablenkt, nutze eine visuelle oder akustische Anleitung.</li>
</ul>
[[relax.jpg|Auch im Liegen kannst du bequem atmen üben]]
<h2>Geführte Atmung in den Apps</h2>
<p>TonnYog enthält einen geführten Atemkreis mit gleichmäßigem Rhythmus (4 Sekunden ein, 4 Sekunden aus), den du während der Übung einschalten kannst.</p>
""",
}

POSTS_DE["guided-breathing-circle-explained"] = {
 "title": "Was ist ein geführter Atemkreis und warum er wirkt",
 "desc": "Ein geführter Atemkreis ist ein visueller Taktgeber für langsames Atmen. Erfahre, wie er funktioniert, wie du ihn nutzt und wem er hilft.",
 "body": """
<p>Ein geführter Atemkreis ist ein einfaches Werkzeug: Ein Kreis wächst, während du einatmest, und schrumpft, während du ausatmest. Wenn du ihm folgst, atmest du in einem gleichmäßigen, langsamen Rhythmus, ohne zählen oder auf die Uhr schauen zu müssen.</p>
<h2>Warum eine visuelle Anleitung hilft</h2>
<ul>
<li>Sie nimmt dem Kopf das Zählen ab, was für Einsteiger leichter ist.</li>
<li>Sie hält den Rhythmus stabil, wenn du abgelenkt oder müde bist.</li>
<li>Sie macht die Atemübung weniger abstrakt und angenehmer.</li>
</ul>
<h2>So nutzt du ihn</h2>
<ol>
<li>Setze oder lege dich bequem hin und entspanne die Schultern.</li>
<li>Atme durch die Nase ein, während sich der Kreis ausdehnt.</li>
<li>Atme langsam aus, während er schrumpft.</li>
<li>Mache drei bis fünf Minuten weiter und spüre, wie sich der Körper anfühlt.</li>
</ol>
[[twist.jpg|Eine ruhige Sitzposition für die Atemübung]]
<h2>Für wen er geeignet ist</h2>
<p>Für alle, die ruhiger atmen möchten: Einsteiger, Menschen, die das Zählen ablenkt, und alle, die sich während oder nach dem Sport entspannen wollen. Wenn dir der Rhythmus zu schnell oder zu langsam ist, kannst du ihn verkürzen oder verlängern.</p>
<h2>Probiere es in einer App aus</h2>
<p>In TonnYog kannst du während der Übung eine Atemanleitung einschalten: ein gleichmäßiger Rhythmus aus vier Sekunden Einatmen und vier Sekunden Ausatmen, begleitet von Klang.</p>
""",
}

POSTS_DE["reduce-stress-in-3-minutes-breathing"] = {
 "title": "Stress in 3 Minuten abbauen: Atmen bei der Arbeit",
 "desc": "Eine 3-minütige Atempause am Schreibtisch, um Stress abzubauen: was du tust, wie sie wirkt und wann du sie wiederholen solltest.",
 "body": """
<p>Wenn der Stress mitten im Arbeitstag steigt, brauchst du weder einen ruhigen Raum noch eine Matte. Eine dreiminütige Atempause am Schreibtisch kann dir helfen, dich zurückzusetzen. Hier ist eine einfache Routine.</p>
<h2>Der 3-Minuten-Reset</h2>
<ol>
<li><strong>Aufrecht sitzen (30 Sekunden).</strong> Füße auf dem Boden, Schultern entspannt, Hände auf den Oberschenkeln.</li>
<li><strong>Den Atem verlangsamen (2 Minuten).</strong> Atme vier Zähler durch die Nase ein, sechs Zähler durch die Nase oder die gespitzten Lippen aus. Halte es leicht und leise.</li>
<li><strong>Durchspüren und loslassen (30 Sekunden).</strong> Beachte Kiefer, Schultern und Hände und lass sie weich werden.</li>
</ol>
<p>Ein längeres Ausatmen beruhigt den Körper in der Regel, deshalb steht es im Mittelpunkt dieser Routine.</p>
<h2>Eine Dehnung ergänzen</h2>
<p>Wenn du aufstehen kannst, mache eine sanfte Vorbeuge für zehn Atemzüge mit weichen Knien. Sie löst Nacken und Rücken nach dem Sitzen.</p>
[[fold.jpg|Eine stehende Vorbeuge für einen schnellen Reset]]
<p>Auch eine sitzende Drehung hilft, Brust und Rücken zu öffnen.</p>
[[twist.jpg|Eine sitzende Drehung]]
<h2>Wann du wiederholen solltest</h2>
<ul>
<li>Vor einem Meeting oder einem schwierigen Gespräch.</li>
<li>Nach einer stressigen E-Mail oder einem Anruf.</li>
<li>Alle paar Stunden als Gewohnheit.</li>
</ul>
<p>Wenn dir Atemübungen schwindelig machen oder Unruhe auslösen, kehre zur normalen Atmung zurück. Der Ansatz ist eine beruhigende Praxis, keine medizinische Behandlung.</p>
""",
}

POSTS_DE["breathing-exercises-before-sleep"] = {
 "title": "Atmen vor dem Schlafen: Techniken, die beim Runterkommen helfen",
 "desc": "Einfache Atemtechniken für den Abend: wie du zur Ruhe kommst, den Körper entspannst und dich auf den Schlaf vorbereitest, mit einer kurzen Routine zum Nachmachen.",
 "body": """
<p>Wenn die Gedanken nachts nicht zur Ruhe kommen, kann langsames Atmen dem Körper helfen, vom Wachmodus in den Ruhemodus zu wechseln. Diese Techniken dauern nur wenige Minuten und brauchen nichts außer einem Bett.</p>
<h2>Vorbereitung</h2>
<ul>
<li>Lege dich auf den Rücken mit einem Kissen unter dem Kopf oder auf die Seite, wenn es dir so angenehmer ist.</li>
<li>Dimme das Licht und lege das Handy weg.</li>
<li>Lass Schultern, Kiefer und Hände weich werden.</li>
</ul>
[[relax.jpg|In entspannter Haltung liegen]]
<h2>Drei Techniken</h2>
<p><strong>Verlängertes Ausatmen.</strong> Atme vier Zähler ein, sechs bis acht aus. Wiederhole drei bis fünf Minuten lang.</p>
<p><strong>Bauchatmung.</strong> Lege eine Hand auf den Bauch und atme so, dass sich die Hand beim Einatmen hebt und beim Ausatmen senkt.</p>
<p><strong>4-7-8-Atmung.</strong> Atme vier Zähler ein, halte sieben, atme acht aus. Beginne mit vier Durchgängen und strenge dich nicht an.</p>
<h2>Eine leichte Abendroutine</h2>
<ol>
<li>Lege die Füße zwei Minuten lang an die Wand oder auf Kissen.</li>
<li>Mache fünf Minuten verlängertes Ausatmen.</li>
<li>Lass das Zählen los und spüre einfach, wie dein Körper schwerer wird.</li>
</ol>
[[legsup.jpg|Beine an der Wand, eine entspannende Haltung vor dem Schlafen]]
<h2>Wenn der Schlaf nicht kommt</h2>
<p>Kämpfe nicht dagegen an. Halte den Atem langsam und entspannt; schon die Ruhe selbst ist nützlich. Wenn Schlafprobleme wochenlang anhalten, sprich mit einem Arzt.</p>
""",
}

POSTS_DE["meditation-for-beginners-5-minutes"] = {
 "title": "Meditation für Einsteiger: so startest du in 5 Minuten",
 "desc": "Eine einfache Anleitung für den Start in die Meditation: wie du sitzt, worauf du dich konzentrierst, wie lange du übst und was du tust, wenn die Gedanken wandern.",
 "body": """
<p>Meditation ist einfach Aufmerksamkeitstraining. Du musst den Kopf nicht leeren oder eine Stunde sitzen. Fünf Minuten am Tag sind ein guter Anfang, und die Fähigkeit wächst mit regelmäßiger Praxis.</p>
<h2>So beginnst du</h2>
<ol>
<li><strong>Suche einen ruhigen Ort</strong> und setze dich bequem auf einen Stuhl oder ein Kissen mit geradem Rücken.</li>
<li><strong>Stelle einen Timer</strong> auf fünf Minuten, damit du nicht auf die Uhr schaust.</li>
<li><strong>Schließe die Augen</strong> oder lass den Blick weich werden.</li>
<li><strong>Folge dem Atem.</strong> Beobachte, wie die Luft ein- und ausströmt, oder das Heben und Senken des Bauches.</li>
<li><strong>Wenn die Gedanken wandern,</strong> und das werden sie, kehre ruhig zum Atem zurück. Dieses Zurückkehren ist die Übung, kein Scheitern.</li>
</ol>
[[halflotus.jpg|Eine Sitzposition für die Meditation]]
<h2>Häufige Fragen</h2>
<ul>
<li><strong>Muss ich die Beine kreuzen?</strong> Nein. Ein Stuhl ist völlig in Ordnung.</li>
<li><strong>Was, wenn ich einschlafe?</strong> Probiere eine andere Tageszeit oder sitze aufrechter.</li>
<li><strong>Wann spüre ich etwas?</strong> Manche fühlen sich sofort ruhiger; bei anderen zeigt sich die Wirkung nach Wochen. Übe ohne Erwartungen.</li>
</ul>
<h2>Eine Gewohnheit aufbauen</h2>
<ul>
<li>Wähle eine feste Zeit, zum Beispiel nach dem Aufwachen.</li>
<li>Beginne mit fünf Minuten und füge jede Woche eine Minute hinzu.</li>
<li>Nutze eine Anleitung mit einer sanften Glocke, wenn die Stille schwerfällt.</li>
</ul>
""",
}
