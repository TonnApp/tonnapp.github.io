# Німецька версія, порція 2: хаби «Kraft» і «Training zu Hause» та їхні 8 статей. Доповнює словники з blog_de.py.
from blog_de import HUB_DE, POSTS_DE

HUB_DE["strength"] = {
 "nav": "Kraft",
 "title": "Krafttraining: Trainingstagebuch, Progression, 1RM, Pausen | Tonn",
 "desc": "Praktische Ratgeber für das Training im Fitnessstudio: ein Trainingstagebuch führen, progressive Überlastung, dein 1RM schätzen und die Pausen zwischen den Sätzen.",
 "h1": "Krafttraining: alle Ratgeber",
 "intro": ["Stetige Kraft entsteht, wenn du festhältst, was du tust, und deinen Muskeln mit der Zeit etwas mehr abverlangst. Diese Ratgeber behandeln die Grundlagen des Trainings im Fitnessstudio: wie du ein Tagebuch führst, wie du ohne Stillstand vorankommst, wie du dein Einwiederholungsmaximum schätzt und wie lange du pausieren solltest.",
           "Technik kommt immer vor dem Gewicht. Wenn du bei einer Übung unsicher bist, frage einen qualifizierten Trainer und nutze bei schweren Sätzen einen Spotter oder Sicherheitsstangen."],
 "groups": ["Grundlagen im Fitnessstudio und Fortschritt"],
 "app_h": "Ein Trainingstagebuch in der Hosentasche",
 "app_p": "TonnPower ist in Entwicklung. Es ist ein Offline-Trainingstagebuch, das Gewicht und Wiederholungen jedes Satzes speichert, das vorherige Gewicht einträgt, einen Pausentimer mit Sprach-Countdown hat und persönliche Rekorde anzeigt.",
}

HUB_DE["home-workouts"] = {
 "nav": "Training zu Hause",
 "title": "Training zu Hause: Pläne mit Körpergewicht, Plank und tägliche Gewohnheiten | Tonn",
 "desc": "Praktische Ratgeber fürs Training zu Hause ohne Geräte: ein 30-Tage-Plan, Liegestütze und Kniebeugen, der Plank und der Aufbau einer täglichen Trainingsgewohnheit.",
 "h1": "Training zu Hause: alle Ratgeber",
 "intro": ["Du brauchst kein Fitnessstudio, um fitter zu werden. Einige Übungen mit dem eigenen Körpergewicht, regelmäßig ausgeführt, können Kraft und Ausdauer aufbauen. Diese Ratgeber geben dir einen 30-Tage-Plan, tägliche Wiederholungsziele, den Plank und einen Weg, Training zur Gewohnheit zu machen.",
           "Beginne klein, achte auf saubere Technik und steigere dich nach und nach. Ruhetage gehören zum Plan."],
 "groups": ["Mit dem Training zu Hause starten", "Rumpf und Regelmäßigkeit"],
 "app_h": "Training zu Hause mit einer App",
 "app_p": "TonnFit und TonnAIM sind in Entwicklung. TonnFit deckt Workouts mit dem eigenen Körpergewicht und mit Geräten ab, mit 30-Tage-Programmen und einem Tracker; TonnAIM ist für tägliche Übungen mit einer „+5“-Taste, Tagesserien und Planks gebaut.",
}

POSTS_DE["workout-diary-why-and-how"] = {
 "title": "So führst du ein Trainingstagebuch und warum es sich lohnt",
 "desc": "Warum du ein Trainingstagebuch führen solltest, was du festhältst und wie du damit im Fitnessstudio stetig vorankommst.",
 "body": """
<p>Das Gedächtnis ist ein schlechter Trainer. Ohne Notizen wiederholst du leicht monatelang dieselben Gewichte oder vergisst, was funktioniert hat. Ein Trainingstagebuch macht aus Training einen messbaren Prozess.</p>
<h2>Warum du eines führen solltest</h2>
<ul>
<li>Du siehst echten Fortschritt, auch wenn der Spiegel ihn noch nicht zeigt.</li>
<li>Du weißt, was du heute heben sollst, weil die letzte Woche aufgeschrieben ist.</li>
<li>Es zeigt Muster: welche Übungen stagnieren und wann du dich am besten erholst.</li>
<li>Es hält dich konstant, weil jede Einheit ein kleiner Rekord ist, den du schlagen kannst.</li>
</ul>
<h2>Was du festhalten solltest</h2>
<ul>
<li>Datum und Übungen.</li>
<li>Gewicht und Wiederholungen jedes Satzes.</li>
<li>Die Pausenzeit zwischen den Sätzen, wenn du sie erfasst.</li>
<li>Eine kurze Notiz, wie du dich gefühlt hast: Energie, Schlaf, Muskelkater.</li>
</ul>
[[p_bench.jpg|Langhantel-Bankdrücken, eine klassische Übung zum Festhalten]]
<h2>So nutzt du die Notizen</h2>
<ol>
<li>Sieh dir vor der Einheit die Zahlen vom letzten Mal an.</li>
<li>Versuche, sie um eine Wiederholung oder eine kleine Gewichtssteigerung zu übertreffen.</li>
<li>Prüfe alle paar Wochen das Protokoll und passe den Plan an.</li>
</ol>
<h2>Papier oder App?</h2>
<p>Beides funktioniert, wenn du es jedes Mal nutzt. Eine App spart Zeit, weil sie das Gewicht der letzten Einheit eintragen und Diagramme automatisch anzeigen kann.</p>
<p>Unsere App TonnPower, in Entwicklung, ist ein Trainingstagebuch: Sie speichert Gewicht und Wiederholungen jedes Satzes, trägt das vorherige Gewicht ein, hat einen Pausentimer mit Sprach-Countdown und zeigt persönliche Rekorde an.</p>
""",
}

POSTS_DE["progressive-overload-explained"] = {
 "title": "Progressive Überlastung: so wirst du stärker ohne Stillstand",
 "desc": "Was progressive Überlastung ist, fünf praktische Wege, sie anzuwenden, und wie du im Krafttraining Plateaus vermeidest.",
 "body": """
<p>Der Körper passt sich den Anforderungen an, die an ihn gestellt werden. Wenn du ewig dasselbe Gewicht mit denselben Wiederholungen hebst, hat er keinen Grund, sich zu verändern. Progressive Überlastung bedeutet einfach, deinen Muskeln mit der Zeit schrittweise etwas mehr abzuverlangen.</p>
<h2>Fünf Wege zum Fortschritt</h2>
<ol>
<li><strong>Gewicht steigern.</strong> Eine kleine Erhöhung, zum Beispiel 1–2,5 kg bei Übungen für den Oberkörper oder 2,5–5 kg bei Übungen für den Unterkörper, wenn du alle geplanten Wiederholungen mit guter Technik schaffst.</li>
<li><strong>Wiederholungen steigern.</strong> Bleibe beim selben Gewicht und strebe eine Wiederholung mehr pro Satz an.</li>
<li><strong>Sätze hinzufügen.</strong> Ein zusätzlicher Satz erhöht das Volumen.</li>
<li><strong>Technik verbessern.</strong> Ein tieferer Bewegungsumfang oder ein langsameres Tempo ist ein legitimer Fortschritt.</li>
<li><strong>Pausen verkürzen.</strong> Dieselbe Arbeit in kürzerer Zeit.</li>
</ol>
[[p_deadlift.jpg|Das Kreuzheben, eine Grundübung, bei der sich kleine Steigerungen summieren]]
<h2>Eine einfache Regel</h2>
<p>Wähle einen Wiederholungsbereich, zum Beispiel 3 Sätze zu je 8–12. Wenn du in jedem Satz 12 Wiederholungen mit guter Technik erreichst, erhöhe das Gewicht und gehe wieder in Richtung 8 zurück.</p>
<h2>Wenn der Fortschritt stockt</h2>
<ul>
<li>Prüfe Schlaf, Eiweiß und die gesamte Nahrungsaufnahme.</li>
<li>Lege alle 6–8 Wochen eine leichtere Woche ein (Deload).</li>
<li>Verändere immer nur eine Variable.</li>
<li>Achte darauf, dass du die Zahlen wirklich aufschreibst.</li>
</ul>
<h2>Sicherheit</h2>
<p>Opfere nie Technik für Gewicht und frage einen qualifizierten Trainer, wenn du bei einer Übung unsicher bist. Die App TonnPower, in Entwicklung, speichert deine Gewichte und Wiederholungen, damit du immer weißt, was du als Nächstes schlagen kannst.</p>
""",
}

POSTS_DE["one-rep-max-1rm-calculate"] = {
 "title": "Was ist das 1RM und wie du es sicher schätzt",
 "desc": "Was das Einwiederholungsmaximum (1RM) ist, wie du es mit der Epley-Formel schätzt und wie du es zur Trainingsplanung nutzt.",
 "body": """
<p>Das Einwiederholungsmaximum, kurz 1RM, ist das schwerste Gewicht, das du einmal mit guter Technik heben kannst. Es ist ein nützlicher Bezugswert für die Planung von Trainingsgewichten, doch es direkt zu testen belastet den Körper stark und ist ohne Spotter riskant.</p>
<h2>Schätze es stattdessen</h2>
<p>Du kannst das 1RM aus einem leichteren Satz nahe der Erschöpfung mit der Epley-Formel schätzen:</p>
<p><strong>1RM ≈ Gewicht × (1 + Wiederholungen ÷ 30)</strong></p>
<p>Beispiel: Du hebst 60 kg für 8 Wiederholungen. 60 × (1 + 8 ÷ 30) ≈ 76 kg. Betrachte das Ergebnis als grobe Schätzung, denn die Formel ist oberhalb von etwa 10 Wiederholungen weniger genau.</p>
[[p_squat.jpg|Die Langhantel-Kniebeuge, eine Übung, die oft über ein geschätztes 1RM verfolgt wird]]
<h2>So nutzt du es</h2>
<ul>
<li><strong>Kraft:</strong> trainiere mit etwa 80–90 % des 1RM bei wenigen Wiederholungen.</li>
<li><strong>Muskelaufbau:</strong> etwa 65–80 % bei mittleren Wiederholungszahlen (6–12).</li>
<li><strong>Ausdauer:</strong> leichtere Lasten mit mehr Wiederholungen.</li>
</ul>
<p>Diese Bereiche sind allgemeine Richtwerte, und die individuelle Reaktion ist unterschiedlich.</p>
<h2>Sicherheit</h2>
<ul>
<li>Wärme dich gründlich auf.</li>
<li>Nutze bei schweren Kniebeugen und Bankdrücken einen Spotter oder Sicherheitsstangen.</li>
<li>Teste kein echtes Maximum, wenn du müde oder allein bist.</li>
</ul>
<h2>Im Zeitverlauf verfolgen</h2>
<p>Die Zahl zählt weniger als ihr Trend. Steigt dein geschätztes 1RM über Wochen, funktioniert dein Programm. Die App TonnPower, in Entwicklung, zeigt ein mit der Epley-Formel geschätztes 1RM neben deinen persönlichen Rekorden.</p>
""",
}

POSTS_DE["how-long-rest-between-sets"] = {
 "title": "Wie lange solltest du zwischen den Sätzen pausieren?",
 "desc": "Wie lange du je nach Ziel zwischen den Sätzen pausieren solltest: Kraft, Muskelaufbau oder Ausdauer, mit praktischen Tipps.",
 "body": """
<p>Die Pause zwischen den Sätzen beeinflusst, wie viel du im nächsten Satz heben kannst. Pausierst du zu kurz, sinkt deine Leistung; pausierst du zu lang, zieht sich die Einheit. Die richtige Dauer hängt von deinem Ziel und der Übung ab.</p>
<h2>Allgemeine Richtwerte</h2>
<ul>
<li><strong>Kraft (schwer, 1–5 Wiederholungen):</strong> 2–5 Minuten, damit du wieder schwer heben kannst.</li>
<li><strong>Muskelaufbau (6–12 Wiederholungen):</strong> 1–3 Minuten. Länger bei großen Grundübungen wie Kniebeugen, kürzer bei Isolationsübungen wie Bizepscurls.</li>
<li><strong>Ausdauer (15+ Wiederholungen):</strong> 30–90 Sekunden.</li>
</ul>
[[p_row.jpg|Vorgebeugtes Langhantelrudern, eine Grundübung, die meist eine längere Pause braucht]]
<h2>Faktoren, die die Antwort verändern</h2>
<ul>
<li><strong>Größe der Übung:</strong> Mehrgelenkübungen ermüden stärker als Eingelenkübungen.</li>
<li><strong>Fitnesslevel:</strong> Einsteiger erholen sich oft schneller, weil sie leichter heben.</li>
<li><strong>Verfügbare Zeit:</strong> Mit Supersätzen kannst du Zeit sparen.</li>
</ul>
<h2>Nutze einen Timer</h2>
<p>Es ist leicht, durch das Handy zu scrollen und aus einer Minute Pause fünf werden zu lassen. Ein Timer hält die Pause gleichmäßig, sodass du Einheiten vergleichen kannst. Wenn der Timer abläuft, beginne den nächsten Satz.</p>
<h2>Zeichen, dass du mehr Pause brauchst</h2>
<ul>
<li>Die Wiederholungen sinken zwischen den Sätzen stark.</li>
<li>Deine Technik bricht zusammen.</li>
<li>Du atmest beim Start des nächsten Satzes noch schwer.</li>
</ul>
<p>Die App TonnPower, in Entwicklung, hat einen Pausentimer mit Sprach-Countdown, sodass du das Handy nicht ansehen musst.</p>
""",
}

POSTS_DE["home-workout-no-equipment-30-days"] = {
 "title": "Training zu Hause ohne Geräte: ein 30-Tage-Plan",
 "desc": "Ein einfacher 30-Tage-Plan mit Körpergewichtsübungen für zu Hause ohne Geräte: Übungen, Wochenstruktur und Tipps für Regelmäßigkeit.",
 "body": """
<p>Du brauchst kein Fitnessstudio, um fitter zu werden. Eine Handvoll Übungen mit dem eigenen Körpergewicht, regelmäßig ausgeführt, kann Kraft und Ausdauer aufbauen. Hier ist ein unkomplizierter Plan für 30 Tage.</p>
<h2>Grundübungen</h2>
<p><strong>Kniebeugen</strong> für Beine und Gesäß.</p>
[[m_squat.jpg|Kniebeugen]]
<p><strong>Liegestütze</strong> für Brust, Schultern und Arme. Mache sie bei Bedarf auf den Knien.</p>
[[m_pushup.jpg|Liegestütze]]
<p><strong>Ausfallschritte</strong> für Gleichgewicht und Beinkraft.</p>
[[m_lunge.jpg|Wechselnde Ausfallschritte]]
<p><strong>Glute Bridge</strong> für die Hüftrückseite und die Körpermitte.</p>
[[m_glute.jpg|Glute Bridge]]
<h2>Die Wochenstruktur</h2>
<ul>
<li><strong>Tag 1, 3, 5:</strong> Training (20–30 Minuten). Zirkel aus den vier Übungen plus einem Plank.</li>
<li><strong>Tag 2, 4:</strong> Spaziergang oder Dehnen.</li>
<li><strong>Tag 6–7:</strong> Ruhe oder eine leichte Aktivität, die dir Spaß macht.</li>
</ul>
<h2>Steigerung über 30 Tage</h2>
<ul>
<li><strong>Woche 1:</strong> 2 Runden zu je 8–10 Wiederholungen jeder Übung.</li>
<li><strong>Woche 2:</strong> 3 Runden desselben.</li>
<li><strong>Woche 3:</strong> füge 2–3 Wiederholungen hinzu oder verlangsame das Tempo.</li>
<li><strong>Woche 4:</strong> nutze schwerere Varianten, etwa eine tiefere Kniebeuge oder volle Liegestütze.</li>
</ul>
<h2>Tipps</h2>
<ul>
<li>Wärme dich 3–5 Minuten auf und kühle mit einer Dehnung ab.</li>
<li>Gib sauberer Technik Vorrang vor Tempo.</li>
<li>Nutze einen Timer oder eine App, die deine Workouts verfolgt.</li>
</ul>
<p>Unsere App TonnFit, in Entwicklung, deckt Workouts mit Körpergewicht und Geräten ab, mit 30-Tage-Programmen und einem Tracker.</p>
""",
}

POSTS_DE["how-many-push-ups-and-squats-per-day"] = {
 "title": "Wie viele Liegestütze und Kniebeugen pro Tag sollte ein Einsteiger machen?",
 "desc": "Wie viele Liegestütze und Kniebeugen ein Einsteiger täglich machen sollte, wie du startest, dich sicher steigerst und wann du ruhst.",
 "body": """
<p>Es gibt keine allgemeingültige Zahl, denn die richtige Menge hängt von deiner Fitness und Erholung ab. Entscheidend ist, auf einem Niveau zu beginnen, das du mit guter Technik wiederholen kannst, und es schrittweise zu steigern.</p>
<h2>Finde deinen Startpunkt</h2>
<p>Mache von jeder Übung einen Satz bis nahe an die Erschöpfung mit guter Technik. Nimm etwa die Hälfte dieser Zahl als Tagesgesamtzahl, aufgeteilt auf mehrere kurze Sätze.</p>
<ul>
<li>Wenn du 10 Liegestütze schaffst, beginne mit 5 pro Satz, mehrmals am Tag.</li>
<li>Wenn du 20 Kniebeugen schaffst, beginne mit 10 pro Satz.</li>
</ul>
[[m_pushup.jpg|Liegestütze]]
<h2>Ein Plan für Einsteiger</h2>
<ul>
<li><strong>Woche 1–2:</strong> insgesamt 20–30 Wiederholungen jeder Übung pro Tag.</li>
<li><strong>Woche 3–4:</strong> insgesamt 40–60 Wiederholungen.</li>
<li><strong>Später:</strong> steigere um etwa 10 % pro Woche, solange die Technik sauber bleibt.</li>
</ul>
[[m_squat.jpg|Kniebeugen]]
<h2>Leichter oder schwerer machen</h2>
<ul>
<li><strong>Leichter:</strong> Liegestütze auf den Knien, Liegestütze mit den Händen auf einer Bank, Kniebeugen zu einem Stuhl.</li>
<li><strong>Schwerer:</strong> langsameres Tempo, Liegestütze mit weitem oder engem Griff, Sprung-Kniebeugen.</li>
</ul>
<h2>Ruhe und Erholung</h2>
<p>Tägliches Üben ist möglich, wenn das Volumen niedrig ist. Wenn du Muskelkater oder Müdigkeit spürst, lege einen Ruhetag oder einen leichteren Tag ein. Gelenkschmerzen sind ein Signal zum Aufhören.</p>
<p>Mit der App TonnAIM, in Entwicklung, fügst du Wiederholungen mit einem Fingertipp hinzu und siehst, wie dein Tagesziel von Rot über Orange zu Grün wechselt.</p>
""",
}

POSTS_DE["plank-technique-and-progression"] = {
 "title": "Der Plank: richtige Technik und ein Plan von 20 Sekunden bis 2 Minuten",
 "desc": "So gelingt der Plank richtig, typische Fehler und ein 4-Wochen-Steigerungsplan von 20 Sekunden bis zu 2 Minuten.",
 "body": """
<p>Der Plank trainiert Rumpf, Schultern und Gesäß gleichzeitig. Richtig ausgeführt ist er sicher und effektiv; schlecht ausgeführt belastet er nur den unteren Rücken. Qualität zählt mehr als Zeit.</p>
<h2>Richtige Technik</h2>
<ol>
<li>Stütze die Unterarme auf dem Boden ab, die Ellbogen unter den Schultern.</li>
<li>Strecke die Beine nach hinten und stütze dich auf die Zehen.</li>
<li>Halte eine gerade Linie vom Kopf bis zu den Fersen.</li>
<li>Spanne das Gesäß an und ziehe den Bauch sanft ein.</li>
<li>Blicke auf den Boden und atme gleichmäßig.</li>
</ol>
[[m_plank.jpg|Der Unterarmstütz]]
<h2>Typische Fehler</h2>
<ul>
<li><strong>Durchhängende Hüfte,</strong> die den unteren Rücken belastet.</li>
<li><strong>Zu hohe Hüfte,</strong> wodurch der Plank zur Dehnung wird.</li>
<li><strong>Den Atem anhalten.</strong></li>
<li><strong>Der Zeit mit schlechter Technik hinterherjagen.</strong> Beende den Satz, wenn deine Technik zusammenbricht.</li>
</ul>
<h2>Ein 4-Wochen-Plan</h2>
<ul>
<li><strong>Woche 1:</strong> 3 × 20–30 Sekunden, 4 Tage pro Woche.</li>
<li><strong>Woche 2:</strong> 3 × 30–45 Sekunden.</li>
<li><strong>Woche 3:</strong> 3 × 45–60 Sekunden.</li>
<li><strong>Woche 4:</strong> 2–3 × 60–90 Sekunden; ein 2-Minuten-Halt ist ein gutes Ziel.</li>
</ul>
<p>Wenn es zu schwer ist, beginne auf den Knien.</p>
<h2>Varianten</h2>
<p>Der seitliche Plank trainiert die schrägen Bauchmuskeln und die Stabilisatoren.</p>
[[m_sideplank.jpg|Seitlicher Plank mit erhobenem Arm]]
<p>Die App TonnAIM, in Entwicklung, hat einen Plank-Modus mit Stoppuhr und Rekorden oder mit einem Countdown für eine feste Zeit.</p>
""",
}

POSTS_DE["build-a-daily-exercise-habit"] = {
 "title": "So baust du eine tägliche Trainingsgewohnheit auf, die bleibt",
 "desc": "Praktische Schritte zum Aufbau einer täglichen Trainingsgewohnheit: klein anfangen, Auslöser nutzen, Serien festhalten und Ruhetage planen, ohne die Motivation zu verlieren.",
 "body": """
<p>Die meisten scheitern beim Training nicht an fehlender Willenskraft, sondern daran, dass der Plan zu groß ist. Eine Gewohnheit bleibt, wenn sie klein, konkret und leicht zu wiederholen ist.</p>
<h2>Fünf Prinzipien</h2>
<ol>
<li><strong>Winzig anfangen.</strong> Fünf Minuten am Tag sind besser als eine Stunde, die du nach einer Woche aufgibst.</li>
<li><strong>An einen Auslöser koppeln.</strong> Mache es direkt nach etwas, das du ohnehin täglich tust, etwa dem Zähneputzen.</li>
<li><strong>Sichtbar machen.</strong> Lass Schuhe oder Matte dort liegen, wo du sie siehst.</li>
<li><strong>Festhalten.</strong> Eine sichtbare Serie motiviert, also hake jeden erledigten Tag ab.</li>
<li><strong>Nie zweimal aussetzen.</strong> Ein ausgefallener Tag ist in Ordnung; zwei hintereinander beginnen eine neue Gewohnheit des Auslassens.</li>
</ol>
[[m_burpee.jpg|Burpees, eine kurze hochintensive Übung]]
<h2>Beispiel: ein 10-Minuten-Set pro Tag</h2>
<ul>
<li>10 Kniebeugen</li>
<li>10 Liegestütze (oder Liegestütze auf den Knien)</li>
<li>20 Sekunden Plank</li>
</ul>
<p>Wiederhole zwei oder drei Runden.</p>
<h2>Ruhetage planen</h2>
<p>Ruhe ist Teil des Trainings. Lege im Voraus fest, welche Tage Ruhetage sind, und behandle sie als Teil des Plans, damit sie deine Serie nicht unterbrechen.</p>
<h2>Wenn die Motivation sinkt</h2>
<ul>
<li>Mache die kleinste Version, selbst eine Minute.</li>
<li>Erinnere dich daran, warum du angefangen hast.</li>
<li>Variiere die Übungen, damit es interessant bleibt.</li>
</ul>
<p>Die App TonnAIM, in Entwicklung, baut genau auf dieser Idee auf: tägliche Übungen mit einer „+5“-Taste, Tagesserien, Ränge und bis zu zwei Ruhetage pro Woche, die die Serie nicht unterbrechen.</p>
""",
}
