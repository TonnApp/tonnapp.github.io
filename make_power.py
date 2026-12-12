# Готує матеріали сторінки TonnPower із теки застосунку: power_langs.py, img/shots/tonnpower-*.webp, img/og-tonnpower.jpg.
# Запускати вручну, коли в застосунку оновили тексти сторінки Google Play або скриншоти. Потрібні openpyxl і Pillow.
import json, pathlib
import openpyxl
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).parent
SRC = pathlib.Path(r"D:/Applications/Fitnes_app/TonnPower/TonnPower_Developer")
SHOTS = ["03_головна", "01_журнал_підходів", "05_програми", "04_довідник",
         "02_картка_вправи", "15_графік_ваги", "16_рекорди_історія", "06_конструктор"]
# мова сайту: (аркуш Excel, тека скриншотів)
LANG = {"en": ("en-US", "Англ"), "uk": ("uk", "Укр"), "es": ("es-ES", "іспанська"), "de": ("de-DE", "Німецька"),
        "fr": ("fr-FR", "французька"), "pt": ("pt-PT", "португальська"), "pl": ("pl-PL", "польська"),
        "tr": ("tr-TR", "турецька"), "it": ("it-IT", "італьянська")}

# рядки, яких немає в описі Google Play
M = {
 "en": dict(h="gym and home strength training log", shots="TonnPower strength training app screenshots", feat="What you get in the TonnPower app", lvl="Free to start, unlock more when you need it", cta="Get it on Google Play", langs="9 languages", priv="Is my data private?",
   q=[("Is TonnPower free?", "You can start for free with the Simple level: 30-day programs, the exercise guide and the workout log. Standard and Advanced are one-time purchases, no subscription."),
      ("Do I need internet to train with TonnPower?", "No. The app works offline; internet is needed only to buy and verify levels and to download a voice if your phone has none."),
      ("Can I use TonnPower at home?", "Yes. Switch to At home and get workouts with dumbbells, a barbell and your own body weight.")],
   plat=("Which platforms are supported?", "TonnPower is being prepared for Android.", "TonnPower is available for Android on Google Play."),
   foot="Strength training app for Android by TonnKM", kw="strength training app, gym log, workout diary, dumbbell workout, 30 day program, offline gym tracker",
   alts=["TonnPower home screen with weekly progress and quick workouts", "Set log with weight, reps and rest timer", "30-day programs and quick workouts", "Exercise guide with filters by muscle group and equipment", "Exercise card with technique and common mistakes", "Body weight chart and muscle recovery map", "Personal records and workout history", "Workout program builder"]),
 "uk": dict(h="щоденник силових тренувань для залу та дому", shots="Скриншоти застосунку для силових тренувань TonnPower", feat="Що є в застосунку TonnPower", lvl="Починайте безкоштовно, відкривайте більше за потреби", cta="Завантажити в Google Play", langs="9 мов", priv="",
   q=[("TonnPower безкоштовний?", "Почати можна безкоштовно з рівня «Простий»: програми на 30 днів, довідник вправ і щоденник тренувань. «Стандарт» і «Просунутий» — разові покупки без підписки."),
      ("Чи потрібен інтернет для тренувань у TonnPower?", "Ні. Застосунок працює офлайн; інтернет потрібен лише для покупки й перевірки рівнів та завантаження голосу, якщо його немає на телефоні."),
      ("Чи можна тренуватися з TonnPower вдома?", "Так. Перемкніть на «Вдома» й отримаєте тренування з гантелями, штангою та власною вагою.")],
   plat=("На яких платформах доступний застосунок?", "TonnPower готується для Android.", "TonnPower доступний для Android у Google Play."),
   foot="Застосунок для силових тренувань на Android від TonnKM", kw="силові тренування, щоденник тренувань у залі, програма тренувань на 30 днів, вправи з гантелями, офлайн трекер",
   alts=["Головний екран TonnPower: прогрес за тиждень і швидкі тренування", "Журнал підходів із вагою, повторами й таймером відпочинку", "Програми на 30 днів і швидкі тренування", "Довідник вправ із фільтрами за групою м'язів і обладнанням", "Картка вправи з технікою й типовими помилками", "Графік ваги тіла й карта відновлення м'язів", "Особисті рекорди та історія тренувань", "Конструктор власних програм"]),
 "es": dict(h="diario de entrenamiento de fuerza para gimnasio y casa", shots="Capturas de la app de fuerza TonnPower", feat="Qué ofrece la app TonnPower", lvl="Gratis para empezar, desbloquea más cuando lo necesites", cta="Descargar en Google Play", langs="9 idiomas", priv="",
   q=[("¿TonnPower es gratis?", "Puedes empezar gratis con el nivel Simple: programas de 30 días, guía de ejercicios y diario. Estándar y Avanzado son compras únicas, sin suscripción."),
      ("¿Necesito internet para entrenar con TonnPower?", "No. La app funciona sin conexión; internet solo hace falta para comprar y verificar niveles y para descargar una voz si tu móvil no la tiene."),
      ("¿Puedo usar TonnPower en casa?", "Sí. Cambia a En casa y tendrás entrenamientos con mancuernas, barra y peso corporal.")],
   plat=("¿Qué plataformas se admiten?", "TonnPower se está preparando para Android.", "TonnPower está disponible para Android en Google Play."),
   foot="App de entrenamiento de fuerza para Android de TonnKM", kw="app de gimnasio, diario de entrenamiento, rutina de 30 días, ejercicios con mancuernas, fuerza sin conexión",
   alts=["Pantalla de inicio de TonnPower con progreso semanal y entrenos rápidos", "Registro de series con peso, repeticiones y temporizador de descanso", "Programas de 30 días y entrenos rápidos", "Guía de ejercicios con filtros por músculo y material", "Ficha de ejercicio con técnica y errores comunes", "Gráfico de peso corporal y mapa de recuperación muscular", "Récords personales e historial de entrenos", "Creador de programas propios"]),
 "de": dict(h="Krafttraining-Tagebuch für Studio und Zuhause", shots="Screenshots der Krafttraining-App TonnPower", feat="Das bietet die App TonnPower", lvl="Kostenlos starten, bei Bedarf mehr freischalten", cta="Bei Google Play laden", langs="9 Sprachen", priv="",
   q=[("Ist TonnPower kostenlos?", "Du kannst kostenlos mit der Stufe „Einfach“ starten: 30-Tage-Programme, Übungsverzeichnis und Trainingstagebuch. „Standard“ und „Fortgeschritten“ sind Einmalkäufe ohne Abo."),
      ("Brauche ich Internet für das Training mit TonnPower?", "Nein. Die App funktioniert offline; Internet brauchst du nur zum Kaufen und Prüfen der Stufen und zum Laden einer Stimme, falls dein Handy keine hat."),
      ("Kann ich TonnPower zu Hause nutzen?", "Ja. Wechsle auf „Zu Hause“ und trainiere mit Kurzhanteln, Langhantel und Körpergewicht.")],
   plat=("Welche Plattformen werden unterstützt?", "TonnPower wird für Android vorbereitet.", "TonnPower ist für Android bei Google Play erhältlich."),
   foot="Krafttraining-App für Android von TonnKM", kw="Krafttraining App, Trainingstagebuch, 30 Tage Programm, Kurzhantel Übungen, Gym Tracker offline",
   alts=["TonnPower-Startbildschirm mit Wochenfortschritt und Schnell-Workouts", "Satzprotokoll mit Gewicht, Wiederholungen und Pausentimer", "30-Tage-Programme und Schnell-Workouts", "Übungsverzeichnis mit Filtern nach Muskelgruppe und Gerät", "Übungskarte mit Technik und typischen Fehlern", "Körpergewichtsdiagramm und Muskel-Regenerationskarte", "Persönliche Rekorde und Trainingsverlauf", "Baukasten für eigene Programme"]),
 "fr": dict(h="carnet de musculation en salle et à la maison", shots="Captures de l'appli de musculation TonnPower", feat="Ce que propose l'appli TonnPower", lvl="Gratuit pour commencer, débloquez plus au besoin", cta="Télécharger sur Google Play", langs="9 langues", priv="",
   q=[("TonnPower est-elle gratuite ?", "Vous pouvez commencer gratuitement avec le niveau Simple : programmes de 30 jours, guide des exercices et carnet. Standard et Avancé sont des achats uniques, sans abonnement."),
      ("Faut-il internet pour s'entraîner avec TonnPower ?", "Non. L'appli fonctionne hors ligne ; internet ne sert qu'à acheter et vérifier les niveaux et à télécharger une voix si votre téléphone n'en a pas."),
      ("Peut-on utiliser TonnPower à la maison ?", "Oui. Passez en mode À la maison pour des séances avec haltères, barre et poids du corps.")],
   plat=("Quelles plateformes sont prises en charge ?", "TonnPower est en préparation pour Android.", "TonnPower est disponible pour Android sur Google Play."),
   foot="Appli de musculation pour Android par TonnKM", kw="appli musculation, carnet d'entraînement, programme 30 jours, exercices haltères, suivi salle hors ligne",
   alts=["Écran d'accueil de TonnPower avec progression de la semaine et séances rapides", "Journal des séries avec charge, répétitions et minuteur de repos", "Programmes de 30 jours et séances rapides", "Guide des exercices avec filtres par muscle et matériel", "Fiche d'exercice avec technique et erreurs fréquentes", "Courbe de poids et carte de récupération musculaire", "Records personnels et historique des séances", "Créateur de programmes personnels"]),
 "pt": dict(h="diário de treino de força para ginásio e casa", shots="Capturas da app de força TonnPower", feat="O que oferece a app TonnPower", lvl="Grátis para começar, desbloqueie mais quando precisar", cta="Baixar no Google Play", langs="9 idiomas", priv="",
   q=[("O TonnPower é grátis?", "Pode começar de graça com o nível Simples: planos de 30 dias, guia de exercícios e diário de treino. O Padrão e o Avançado são compras únicas, sem subscrição."),
      ("Preciso de internet para treinar com o TonnPower?", "Não. A app funciona offline; a internet só é necessária para comprar e verificar níveis e para descarregar uma voz se o telemóvel não a tiver."),
      ("Posso usar o TonnPower em casa?", "Sim. Mude para Em casa e terá treinos com halteres, barra e peso do corpo.")],
   plat=("Que plataformas são suportadas?", "O TonnPower está a ser preparado para Android.", "O TonnPower está disponível para Android no Google Play."),
   foot="App de treino de força para Android da TonnKM", kw="app de ginásio, diário de treino, plano de 30 dias, exercícios com halteres, treino de força offline",
   alts=["Ecrã principal do TonnPower com progresso semanal e treinos rápidos", "Registo de séries com carga, repetições e temporizador de descanso", "Planos de 30 dias e treinos rápidos", "Guia de exercícios com filtros por músculo e equipamento", "Ficha de exercício com técnica e erros comuns", "Gráfico de peso corporal e mapa de recuperação muscular", "Recordes pessoais e histórico de treinos", "Criador de planos próprios"]),
 "pl": dict(h="dziennik treningu siłowego na siłownię i do domu", shots="Zrzuty ekranu aplikacji siłowej TonnPower", feat="Co daje aplikacja TonnPower", lvl="Zacznij za darmo, odblokuj więcej, gdy będzie potrzeba", cta="Pobierz z Google Play", langs="9 języków", priv="",
   q=[("Czy TonnPower jest darmowy?", "Możesz zacząć za darmo z poziomem „Prosty”: programy 30-dniowe, atlas ćwiczeń i dziennik. „Standard” i „Zaawansowany” to jednorazowe zakupy bez subskrypcji."),
      ("Czy potrzebuję internetu do treningów z TonnPower?", "Nie. Aplikacja działa offline; internet jest potrzebny tylko do zakupu i weryfikacji poziomów oraz pobrania głosu, jeśli telefon go nie ma."),
      ("Czy mogę używać TonnPower w domu?", "Tak. Przełącz na „W domu” i ćwicz z hantlami, sztangą i masą własnego ciała.")],
   plat=("Jakie platformy są obsługiwane?", "TonnPower jest przygotowywany na Androida.", "TonnPower jest dostępny na Androida w Google Play."),
   foot="Aplikacja do treningu siłowego na Androida od TonnKM", kw="aplikacja na siłownię, dziennik treningowy, plan 30 dni, ćwiczenia z hantlami, trening siłowy offline",
   alts=["Ekran główny TonnPower z postępem tygodnia i szybkimi treningami", "Dziennik serii z ciężarem, powtórzeniami i timerem odpoczynku", "Programy 30-dniowe i szybkie treningi", "Atlas ćwiczeń z filtrami partii mięśni i sprzętu", "Karta ćwiczenia z techniką i typowymi błędami", "Wykres masy ciała i mapa regeneracji mięśni", "Rekordy osobiste i historia treningów", "Kreator własnych programów"]),
 "tr": dict(h="salon ve ev için kuvvet antrenmanı günlüğü", shots="TonnPower kuvvet antrenmanı uygulaması ekran görüntüleri", feat="TonnPower uygulamasında neler var", lvl="Ücretsiz başla, gerektiğinde daha fazlasını aç", cta="Google Play'den indir", langs="9 dil", priv="",
   q=[("TonnPower ücretsiz mi?", "Basit seviyeyle ücretsiz başlayabilirsiniz: 30 günlük programlar, egzersiz rehberi ve antrenman günlüğü. Standart ve İleri tek seferlik satın alımdır, abonelik yoktur."),
      ("TonnPower ile antrenman için internet gerekir mi?", "Hayır. Uygulama çevrimdışı çalışır; internet yalnızca seviye satın alma ve doğrulama ile telefonda ses yoksa indirme için gerekir."),
      ("TonnPower'ı evde kullanabilir miyim?", "Evet. Evde moduna geçin; dambıl, halter ve vücut ağırlığıyla antrenmanlar gelir.")],
   plat=("Hangi platformlar destekleniyor?", "TonnPower Android için hazırlanıyor.", "TonnPower, Google Play'de Android için mevcuttur."),
   foot="TonnKM'den Android için kuvvet antrenmanı uygulaması", kw="kuvvet antrenmanı uygulaması, antrenman günlüğü, 30 günlük program, dambıl egzersizleri, çevrimdışı salon takibi",
   alts=["Haftalık ilerleme ve hızlı antrenmanlarla TonnPower ana ekranı", "Ağırlık, tekrar ve dinlenme zamanlayıcılı set günlüğü", "30 günlük programlar ve hızlı antrenmanlar", "Kas grubu ve ekipman filtreli egzersiz rehberi", "Teknik ve sık hatalarla egzersiz kartı", "Vücut ağırlığı grafiği ve kas toparlanma haritası", "Kişisel rekorlar ve antrenman geçmişi", "Kendi programını oluşturma aracı"]),
 "it": dict(h="diario di allenamento di forza per palestra e casa", shots="Screenshot dell'app di forza TonnPower", feat="Cosa offre l'app TonnPower", lvl="Gratis per iniziare, sblocca di più quando serve", cta="Scarica su Google Play", langs="9 lingue", priv="",
   q=[("TonnPower è gratuita?", "Puoi iniziare gratis con il livello Semplice: schede di 30 giorni, guida agli esercizi e diario. Standard e Avanzato sono acquisti una tantum, senza abbonamento."),
      ("Serve internet per allenarsi con TonnPower?", "No. L'app funziona offline; internet serve solo per acquistare e verificare i livelli e per scaricare una voce se il telefono non l'ha."),
      ("Posso usare TonnPower a casa?", "Sì. Passa alla modalità A casa e allenati con manubri, bilanciere e corpo libero.")],
   plat=("Quali piattaforme sono supportate?", "TonnPower è in preparazione per Android.", "TonnPower è disponibile per Android su Google Play."),
   foot="App di allenamento di forza per Android di TonnKM", kw="app palestra, diario di allenamento, scheda 30 giorni, esercizi con manubri, allenamento di forza offline",
   alts=["Schermata principale di TonnPower con progressi settimanali e allenamenti rapidi", "Diario delle serie con peso, ripetizioni e timer di recupero", "Schede di 30 giorni e allenamenti rapidi", "Guida agli esercizi con filtri per muscolo e attrezzo", "Scheda esercizio con tecnica ed errori comuni", "Grafico del peso corporeo e mappa di recupero muscolare", "Record personali e storico degli allenamenti", "Creatore di schede personali"]),
}


# заголовки карток (у Google Play вони великими літерами, тому тут — звичайним регістром)
T = {
 "en": ["Two modes: gym and home", "Workout plans", "Exercise guide", "Workout log", "Progress and analytics", "Warm-up and consistency", "Your own workout plan", "Privacy and offline"],
 "uk": ["Два режими: зал і дім", "Програми тренувань", "Довідник вправ", "Щоденник тренувань", "Прогрес і аналітика", "Розминка та регулярність", "Своя програма тренувань", "Приватність і офлайн"],
 "es": ["Dos modos: gimnasio y casa", "Programas de entrenamiento", "Guía de ejercicios", "Diario de entrenamiento", "Progreso y análisis", "Calentamiento y constancia", "Tu propio programa", "Privacidad y sin conexión"],
 "de": ["Zwei Modi: Studio und Zuhause", "Trainingspläne", "Übungsverzeichnis", "Trainingstagebuch", "Fortschritt und Auswertung", "Aufwärmen und Regelmäßigkeit", "Dein eigener Trainingsplan", "Datenschutz und offline"],
 "fr": ["Deux modes : salle et maison", "Programmes d'entraînement", "Guide des exercices", "Carnet de séances", "Progrès et analyse", "Échauffement et régularité", "Votre propre programme", "Confidentialité et hors ligne"],
 "pt": ["Dois modos: ginásio e casa", "Planos de treino", "Guia de exercícios", "Diário de treino", "Progresso e análise", "Aquecimento e regularidade", "O seu próprio plano", "Privacidade e offline"],
 "pl": ["Dwa tryby: siłownia i dom", "Plany treningowe", "Atlas ćwiczeń", "Dziennik treningowy", "Postępy i analiza", "Rozgrzewka i regularność", "Własny program", "Prywatność i offline"],
 "tr": ["İki mod: salon ve ev", "Antrenman programları", "Egzersiz rehberi", "Antrenman günlüğü", "İlerleme ve analiz", "Isınma ve düzen", "Kendi programınız", "Gizlilik ve çevrimdışı"],
 "it": ["Due modalità: palestra e casa", "Schede di allenamento", "Guida agli esercizi", "Diario di allenamento", "Progressi e analisi", "Riscaldamento e costanza", "La tua scheda", "Privacy e offline"],
}


def sections(rows):
    start = 7                                   # після "ПОВНИЙ ОПИС": вступ у rows[7], далі блоки через порожній рядок
    blocks, cur = [], []
    for x in rows[start:]:
        if x:
            cur.append(str(x).strip())
        elif cur:
            blocks.append(cur); cur = []
    if cur:
        blocks.append(cur)
    return blocks


def sentence(lines):
    out = []
    for l in lines:
        l = l.lstrip("• ").strip()
        l = l[:1].upper() + l[1:]
        out.append(l if l.endswith((".", "!", "?")) else l + ".")
    return " ".join(out)


wb = openpyxl.load_workbook(SRC / "Google Play - сторінки 9 мов.xlsx", read_only=True)
TEXTS = {}
for lang, (sheet, _) in LANG.items():
    rows = [r[0] for r in wb[sheet].iter_rows(values_only=True)]
    short = str(rows[4]).strip()
    b = sections(rows)
    intro = b[0][0]
    body = b[1:]                                # режими, програми, довідник, щоденник, прогрес, розминка, конструктор, рівні, приватність, мови, застереження
    assert len(body) == 11, (lang, len(body))
    m = M[lang]
    feats = []
    for title, blk in zip(T[lang], body[:7] + [body[8]]):
        feats.append((title, sentence(blk[1:])))
    feats.append((m["langs"], body[9][0]))
    TEXTS[lang] = dict(
        title=f'{rows[1]} – {m["h"]}', desc=f'{short}. TonnPower — Android, {m["langs"]}.', h1=f'TonnPower — {m["h"]}', lead=intro,
        cta=m["cta"], shots_h=m["shots"], alts=m["alts"], feat_h=m["feat"], feats=feats, lvl_h=m["lvl"],
        lvl=" ".join(body[7][1:]), faq=m["q"], plat=m["plat"], foot=m["foot"], kw=m["kw"])

(ROOT / "power_langs.py").write_text(
    "# Згенеровано make_power.py з тексту сторінки Google Play TonnPower — руками не правити.\nPOWER = "
    + json.dumps(TEXTS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

# скриншоти: зрізаємо рядок стану телефона
for lang, (_, folder) in LANG.items():
    for i, name in enumerate(SHOTS, 1):
        im = Image.open(SRC / "Скріншоти Телефон" / f"Скріншоти додатку телефон {folder}" / f"{name}.png").convert("RGB")
        im = im.crop((0, 72, im.width, im.height))
        im.resize((360, round(360 * im.height / im.width)), Image.LANCZOS).save(ROOT / "img" / "shots" / f"tonnpower-{lang}-{i}.webp", "WEBP", quality=80, method=6)

# картинка для поширення
bg = Image.new("RGB", (1200, 630), (10, 18, 36))
for i, x in ((1, 66), (2, 443), (6, 820)):
    s = Image.open(ROOT / "img" / "shots" / f"tonnpower-en-{i}.webp").convert("RGB")
    s = s.resize((298, round(298 * s.height / s.width)), Image.LANCZOS)
    w, h = s.width + 16, s.height + 16
    ph = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(ph).rounded_rectangle((0, 0, w - 1, h - 1), radius=34, fill=(62, 104, 190))
    mask = Image.new("L", s.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, s.width - 1, s.height - 1), radius=26, fill=255)
    ph.paste(s, (8, 8), mask)
    bg.paste(ph, (x, 42), ph)
bg.save(ROOT / "img" / "og-tonnpower.jpg", quality=88)
print("ok", len(TEXTS))
