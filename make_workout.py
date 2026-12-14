# Готує матеріали сторінки TonnWorkout із теки застосунку: workout_langs.py, img/shots/tonnworkout-*.webp, img/og-tonnworkout.jpg.
# Запускати вручну, коли в застосунку оновили тексти сторінки Google Play або скриншоти. Потрібен Pillow.
import json, pathlib, re
from PIL import Image, ImageDraw

ROOT = pathlib.Path(__file__).parent
SRC = pathlib.Path(r"D:/Applications/Fitnes_app/TonnWorkout/TonnWorkout_developing")
SHOTS = ["1_home", "2_exercise", "3_listen", "4_yard", "5_course", "6_guide", "7_programs", "8_steps"]
FOLDER = {"en": "Англ", "uk": "Укр", "es": "іспанська", "de": "Німецька", "fr": "французька",
          "pt": "португальська", "pl": "польська", "tr": "турецька", "it": "італійська"}

# рядки, яких немає в описі Google Play; t — заголовки карток (у Play вони великими літерами)
M = {
 "en": dict(h="outdoor workout app with no gym", shots="TonnWorkout outdoor workout app screenshots", feat="What you get in the TonnWorkout app", lvl="Free to start, unlock more when you need it", cta="Get it on Google Play", langs="9 languages",
   t=["30-day workout plans", "Pull-up bar, parallel bars and bodyweight", "My Yard", "Voice coach", "Quick workouts", "Progress and motivation", "Offline and private"],
   q=[("Is TonnWorkout free?", "Yes, you can start for free: three 30-day courses, the Gentle start workouts, the beginner audio course, My Yard and the exercise guide. Standard and Advanced are one-time purchases, no subscription."),
      ("Do I need internet to train with TonnWorkout?", "No. The app works offline; internet is needed only for purchases and, once, to download a voice if your phone has none."),
      ("What if there is no pull-up bar nearby?", "Mark what you have in My Yard: exercises in the programs are replaced with ones you can do, including bodyweight moves.")],
   plat=("Which platforms are supported?", "TonnWorkout is being prepared for Android.", "TonnWorkout is available for Android on Google Play."),
   foot="Outdoor workout app for Android by TonnKM", kw="outdoor workout app, street workout, pull-up bar, dips, bodyweight training, 30 day plan, offline workout",
   alts=["TonnWorkout home screen with daily steps, weekly progress and current workout", "Exercise card with pictures and technique: Australian pull-ups", "Listen mode with audio courses and programs", "My Yard: mark your equipment and build a workout", "30-day beginner course with its days", "Exercise guide with 136 exercises and filters", "Standard programs by level", "Daily steps and distance goals"]),
 "uk": dict(h="вуличні тренування без спортзалу", shots="Скриншоти застосунку для тренувань на вулиці TonnWorkout", feat="Що є в застосунку TonnWorkout", lvl="Починайте безкоштовно, відкривайте більше за потреби", cta="Завантажити в Google Play", langs="9 мов",
   t=["Програми на 30 днів", "Турнік, бруси та власна вага", "Мій двір", "Голосовий тренер", "Швидкі тренування", "Прогрес і мотивація", "Офлайн і приватність"],
   q=[("TonnWorkout безкоштовний?", "Так, почати можна безкоштовно: три курси по 30 днів, тренування «М’який старт», аудіокурс «Початківець», «Мій двір» і довідник. «Стандарт» і «Просунутий» — разові покупки без підписки."),
      ("Чи потрібен інтернет для тренувань у TonnWorkout?", "Ні. Застосунок працює офлайн; інтернет потрібен лише для покупок і, якщо на телефоні немає голосу, щоб один раз його завантажити."),
      ("Що робити, якщо поруч немає турніка?", "Позначте в розділі «Мій двір», що є поруч: вправи в програмах заміняться на ті, які ви можете виконати, зокрема з власною вагою.")],
   plat=("На яких платформах доступний застосунок?", "TonnWorkout готується для Android.", "TonnWorkout доступний для Android у Google Play."),
   foot="Застосунок для вуличних тренувань на Android від TonnKM", kw="вуличні тренування, воркаут, турнік, бруси, вправи з власною вагою, програма на 30 днів, офлайн тренування",
   alts=["Головний екран TonnWorkout: кроки за день, прогрес за тиждень і поточне тренування", "Картка вправи з картинками й технікою: австралійські підтягування", "Режим «Слухати» з аудіокурсами та програмами", "«Мій двір»: позначте обладнання й складіть тренування", "30-денний курс «Початківець» з днями", "Довідник із 136 вправ і фільтрами", "Стандартні програми за рівнями", "Денні цілі кроків і дистанції"]),
 "es": dict(h="entrenamiento al aire libre sin gimnasio", shots="Capturas de la app de entrenamiento al aire libre TonnWorkout", feat="Qué ofrece la app TonnWorkout", lvl="Gratis para empezar, desbloquea más cuando lo necesites", cta="Descargar en Google Play", langs="9 idiomas",
   t=["Planes de 30 días", "Barra, paralelas y peso corporal", "Mi patio", "Entrenador por voz", "Entrenamientos rápidos", "Progreso y motivación", "Sin conexión y privado"],
   q=[("¿TonnWorkout es gratis?", "Sí, puedes empezar gratis: tres cursos de 30 días, los entrenos de inicio suave, el curso de audio para principiantes, Mi patio y la guía. Estándar y Avanzado son compras únicas, sin suscripción."),
      ("¿Necesito internet para entrenar con TonnWorkout?", "No. La app funciona sin conexión; internet solo hace falta para las compras y, una vez, para descargar una voz si tu móvil no la tiene."),
      ("¿Y si no tengo una barra cerca?", "Marca en Mi patio lo que tienes: los ejercicios de los programas se sustituyen por otros que puedes hacer, también con peso corporal.")],
   plat=("¿Qué plataformas se admiten?", "TonnWorkout se está preparando para Android.", "TonnWorkout está disponible para Android en Google Play."),
   foot="App de entrenamiento al aire libre para Android de TonnKM", kw="entrenamiento al aire libre, street workout, barra de dominadas, paralelas, peso corporal, plan de 30 días, sin conexión",
   alts=["Inicio de TonnWorkout con pasos del día, progreso semanal y entreno actual", "Ficha de ejercicio con imágenes y técnica: dominadas australianas", "Modo Escuchar con cursos de audio y programas", "Mi patio: marca tu material y crea un entreno", "Curso de 30 días para principiantes", "Guía con 136 ejercicios y filtros", "Programas estándar por nivel", "Objetivos diarios de pasos y distancia"]),
 "de": dict(h="Outdoor-Training ohne Fitnessstudio", shots="Screenshots der Outdoor-Trainings-App TonnWorkout", feat="Das bietet die App TonnWorkout", lvl="Kostenlos starten, bei Bedarf mehr freischalten", cta="Bei Google Play laden", langs="9 Sprachen",
   t=["Trainingspläne für 30 Tage", "Klimmzugstange, Barren und Eigengewicht", "Mein Hof", "Sprachcoach", "Schnelle Workouts", "Fortschritt und Motivation", "Offline und privat"],
   q=[("Ist TonnWorkout kostenlos?", "Ja, du kannst kostenlos starten: drei 30-Tage-Kurse, die sanften Einstiegs-Workouts, der Audiokurs für Einsteiger, Mein Hof und das Übungsverzeichnis. „Standard“ und „Fortgeschritten“ sind Einmalkäufe ohne Abo."),
      ("Brauche ich Internet für das Training mit TonnWorkout?", "Nein. Die App funktioniert offline; Internet brauchst du nur für Käufe und einmalig zum Laden einer Stimme, falls dein Handy keine hat."),
      ("Was, wenn keine Klimmzugstange in der Nähe ist?", "Markiere in „Mein Hof“, was vorhanden ist: Übungen in den Programmen werden durch machbare ersetzt, auch mit eigenem Körpergewicht.")],
   plat=("Welche Plattformen werden unterstützt?", "TonnWorkout wird für Android vorbereitet.", "TonnWorkout ist für Android bei Google Play erhältlich."),
   foot="Outdoor-Trainings-App für Android von TonnKM", kw="Outdoor Training App, Street Workout, Klimmzugstange, Barren, Eigengewichtstraining, 30 Tage Plan, offline",
   alts=["TonnWorkout-Startseite mit Tagesschritten, Wochenfortschritt und aktuellem Training", "Übungskarte mit Bildern und Technik: Australische Klimmzüge", "Modus „Hören“ mit Audiokursen und Programmen", "Mein Hof: Geräte markieren und Training zusammenstellen", "30-Tage-Kurs für Einsteiger", "Übungsverzeichnis mit 136 Übungen und Filtern", "Standardprogramme nach Niveau", "Tägliche Schritt- und Distanzziele"]),
 "fr": dict(h="entraînement en plein air sans salle", shots="Captures de l'appli d'entraînement en plein air TonnWorkout", feat="Ce que propose l'appli TonnWorkout", lvl="Gratuit pour commencer, débloquez plus au besoin", cta="Télécharger sur Google Play", langs="9 langues",
   t=["Programmes de 30 jours", "Barre de traction, barres parallèles et poids du corps", "Mon terrain", "Coach vocal", "Séances rapides", "Progrès et motivation", "Hors ligne et privé"],
   q=[("TonnWorkout est-elle gratuite ?", "Oui, vous pouvez commencer gratuitement : trois cours de 30 jours, les séances de démarrage en douceur, le cours audio débutant, Mon terrain et le guide. Standard et Avancé sont des achats uniques, sans abonnement."),
      ("Faut-il internet pour s'entraîner avec TonnWorkout ?", "Non. L'appli fonctionne hors ligne ; internet ne sert qu'aux achats et, une seule fois, à télécharger une voix si votre téléphone n'en a pas."),
      ("Et s'il n'y a pas de barre de traction près de chez moi ?", "Indiquez dans Mon terrain ce qui est disponible : les exercices des programmes sont remplacés par d'autres que vous pouvez faire, y compris au poids du corps.")],
   plat=("Quelles plateformes sont prises en charge ?", "TonnWorkout est en préparation pour Android.", "TonnWorkout est disponible pour Android sur Google Play."),
   foot="Appli d'entraînement en plein air pour Android par TonnKM", kw="entraînement en plein air, street workout, barre de traction, dips, poids du corps, programme 30 jours, hors ligne",
   alts=["Accueil de TonnWorkout avec pas du jour, progression et séance en cours", "Fiche d'exercice avec images et technique : tractions australiennes", "Mode Écouter avec cours audio et programmes", "Mon terrain : indiquez l'équipement et composez une séance", "Cours de 30 jours pour débutants", "Guide de 136 exercices avec filtres", "Programmes standard par niveau", "Objectifs quotidiens de pas et de distance"]),
 "pt": dict(h="treino ao ar livre sem ginásio", shots="Capturas da app de treino ao ar livre TonnWorkout", feat="O que oferece a app TonnWorkout", lvl="Grátis para começar, desbloqueie mais quando precisar", cta="Baixar no Google Play", langs="9 idiomas",
   t=["Planos de 30 dias", "Barra fixa, paralelas e peso do corpo", "O meu pátio", "Treinador por voz", "Treinos rápidos", "Progresso e motivação", "Offline e privado"],
   q=[("O TonnWorkout é grátis?", "Sim, pode começar de graça: três cursos de 30 dias, os treinos de início suave, o curso de áudio para iniciantes, O meu pátio e o guia. O Padrão e o Avançado são compras únicas, sem subscrição."),
      ("Preciso de internet para treinar com o TonnWorkout?", "Não. A app funciona offline; a internet só é necessária para compras e, uma vez, para descarregar uma voz se o telemóvel não a tiver."),
      ("E se não houver barra fixa por perto?", "Marque em O meu pátio o que tem: os exercícios dos planos são substituídos por outros que consegue fazer, também com o peso do corpo.")],
   plat=("Que plataformas são suportadas?", "O TonnWorkout está a ser preparado para Android.", "O TonnWorkout está disponível para Android no Google Play."),
   foot="App de treino ao ar livre para Android da TonnKM", kw="treino ao ar livre, street workout, barra fixa, paralelas, peso corporal, plano de 30 dias, offline",
   alts=["Ecrã principal do TonnWorkout com passos do dia, progresso semanal e treino atual", "Ficha de exercício com imagens e técnica: remada australiana", "Modo Ouvir com cursos de áudio e planos", "O meu pátio: marque o equipamento e monte um treino", "Curso de 30 dias para iniciantes", "Guia com 136 exercícios e filtros", "Planos padrão por nível", "Metas diárias de passos e distância"]),
 "pl": dict(h="trening na świeżym powietrzu bez siłowni", shots="Zrzuty ekranu aplikacji treningowej TonnWorkout", feat="Co daje aplikacja TonnWorkout", lvl="Zacznij za darmo, odblokuj więcej, gdy będzie potrzeba", cta="Pobierz z Google Play", langs="9 języków",
   t=["Plany na 30 dni", "Drążek, poręcze i masa ciała", "Moje podwórko", "Trener głosowy", "Szybkie treningi", "Postępy i motywacja", "Offline i prywatność"],
   q=[("Czy TonnWorkout jest darmowy?", "Tak, możesz zacząć za darmo: trzy kursy 30-dniowe, łagodne treningi na start, audiokurs dla początkujących, Moje podwórko i atlas ćwiczeń. „Standard” i „Zaawansowany” to jednorazowe zakupy bez subskrypcji."),
      ("Czy potrzebuję internetu do treningów z TonnWorkout?", "Nie. Aplikacja działa offline; internet jest potrzebny tylko do zakupów i jednorazowo do pobrania głosu, jeśli telefon go nie ma."),
      ("Co, jeśli w pobliżu nie ma drążka?", "Zaznacz w „Moim podwórku”, co masz pod ręką: ćwiczenia w programach zostaną zastąpione takimi, które możesz wykonać, także z masą ciała.")],
   plat=("Jakie platformy są obsługiwane?", "TonnWorkout jest przygotowywany na Androida.", "TonnWorkout jest dostępny na Androida w Google Play."),
   foot="Aplikacja do treningu na świeżym powietrzu na Androida od TonnKM", kw="street workout, trening na dworze, drążek, poręcze, trening z masą ciała, plan 30 dni, offline",
   alts=["Ekran główny TonnWorkout z krokami dnia, postępem tygodnia i bieżącym treningiem", "Karta ćwiczenia z obrazkami i techniką: podciąganie australijskie", "Tryb „Słuchaj” z audiokursami i programami", "Moje podwórko: zaznacz sprzęt i ułóż trening", "30-dniowy kurs dla początkujących", "Atlas 136 ćwiczeń z filtrami", "Programy standardowe według poziomu", "Dzienne cele kroków i dystansu"]),
 "tr": dict(h="salonsuz açık hava antrenmanı", shots="TonnWorkout açık hava antrenmanı uygulaması ekran görüntüleri", feat="TonnWorkout uygulamasında neler var", lvl="Ücretsiz başla, gerektiğinde daha fazlasını aç", cta="Google Play'den indir", langs="9 dil",
   t=["30 günlük programlar", "Barfiks, paralel bar ve vücut ağırlığı", "Benim bahçem", "Sesli antrenör", "Hızlı antrenmanlar", "İlerleme ve motivasyon", "Çevrimdışı ve gizli"],
   q=[("TonnWorkout ücretsiz mi?", "Evet, ücretsiz başlayabilirsiniz: 30 günlük üç kurs, yumuşak başlangıç antrenmanları, yeni başlayan sesli kursu, Benim bahçem ve egzersiz rehberi. Standart ve İleri tek seferlik satın alımdır, abonelik yoktur."),
      ("TonnWorkout ile antrenman için internet gerekir mi?", "Hayır. Uygulama çevrimdışı çalışır; internet yalnızca satın alma ve telefonda ses yoksa bir kez indirme için gerekir."),
      ("Yakında barfiks barı yoksa ne olur?", "Benim bahçem bölümünde neyiniz olduğunu işaretleyin: programlardaki egzersizler yapabileceklerinizle, vücut ağırlığı hareketleri dahil, değiştirilir.")],
   plat=("Hangi platformlar destekleniyor?", "TonnWorkout Android için hazırlanıyor.", "TonnWorkout, Google Play'de Android için mevcuttur."),
   foot="TonnKM'den Android için açık hava antrenmanı uygulaması", kw="açık hava antrenmanı, street workout, barfiks, paralel bar, vücut ağırlığı, 30 günlük program, çevrimdışı",
   alts=["Günlük adım, haftalık ilerleme ve güncel antrenmanla TonnWorkout ana ekranı", "Görselli ve teknik açıklamalı egzersiz kartı: Avustralya barfiksi", "Sesli kurslar ve programlarla Dinle modu", "Benim bahçem: ekipmanı işaretleyip antrenman oluşturun", "Yeni başlayanlar için 30 günlük kurs", "Filtreli 136 egzersizlik rehber", "Seviyeye göre standart programlar", "Günlük adım ve mesafe hedefleri"]),
 "it": dict(h="allenamento all'aperto senza palestra", shots="Screenshot dell'app di allenamento all'aperto TonnWorkout", feat="Cosa offre l'app TonnWorkout", lvl="Gratis per iniziare, sblocca di più quando serve", cta="Scarica su Google Play", langs="9 lingue",
   t=["Programmi di 30 giorni", "Sbarra, parallele e corpo libero", "Il mio cortile", "Coach vocale", "Allenamenti rapidi", "Progressi e motivazione", "Offline e privato"],
   q=[("TonnWorkout è gratuita?", "Sì, puoi iniziare gratis: tre corsi di 30 giorni, gli allenamenti di avvio dolce, l'audiocorso per principianti, Il mio cortile e la guida. Standard e Avanzato sono acquisti una tantum, senza abbonamento."),
      ("Serve internet per allenarsi con TonnWorkout?", "No. L'app funziona offline; internet serve solo per gli acquisti e, una volta, per scaricare una voce se il telefono non l'ha."),
      ("E se vicino non c'è una sbarra?", "Segna in Il mio cortile cosa hai a disposizione: gli esercizi dei programmi vengono sostituiti con altri che puoi fare, anche a corpo libero.")],
   plat=("Quali piattaforme sono supportate?", "TonnWorkout è in preparazione per Android.", "TonnWorkout è disponibile per Android su Google Play."),
   foot="App di allenamento all'aperto per Android di TonnKM", kw="allenamento all'aperto, street workout, sbarra, parallele, corpo libero, programma 30 giorni, offline",
   alts=["Schermata principale di TonnWorkout con passi, progressi settimanali e allenamento in corso", "Scheda esercizio con immagini e tecnica: trazioni australiane", "Modalità Ascolta con audiocorsi e programmi", "Il mio cortile: segna l'attrezzatura e crea un allenamento", "Corso di 30 giorni per principianti", "Guida con 136 esercizi e filtri", "Programmi standard per livello", "Obiettivi quotidiani di passi e distanza"]),
}


def sentence(lines):
    out = []
    for l in lines:
        l = l.lstrip("• ").strip()
        l = l[:1].upper() + l[1:]
        out.append(l if l.endswith((".", "!", "?")) else l + ".")
    return " ".join(out)


md = (SRC / "Сторінка_Google_Play_SEO_9_мов.md").read_text(encoding="utf-8")
TEXTS = {}
for part in re.split(r"(?m)^## ", md)[1:]:
    lang = part[:2]
    codes = re.findall(r"```\n(.*?)\n```", part, re.S)
    name, short = codes[0].strip(), codes[1].strip()
    b = [x.strip().split("\n") for x in codes[2].split("\n\n") if x.strip()]
    assert len(b) == 11, (lang, len(b))
    m = M[lang]
    feats = [(t, sentence(blk[1:])) for t, blk in zip(m["t"], b[1:7] + [b[8]])]
    feats.append((m["langs"], b[10][0]))
    TEXTS[lang] = dict(
        title=f'{name} – {m["h"]}', desc=f'{short}. TonnWorkout — Android, {m["langs"]}.', h1=f'TonnWorkout — {m["h"]}',
        lead=b[0][0], cta=m["cta"], shots_h=m["shots"], alts=m["alts"], feat_h=m["feat"], feats=feats, lvl_h=m["lvl"],
        lvl=sentence(b[7][1:]), faq=m["q"], plat=m["plat"], foot=m["foot"], kw=m["kw"])
assert set(TEXTS) == set(FOLDER)

(ROOT / "workout_langs.py").write_text(
    "# Згенеровано make_workout.py з тексту сторінки Google Play TonnWorkout — руками не правити.\nWORKOUT = "
    + json.dumps(TEXTS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

for lang, folder in FOLDER.items():
    for i, n in enumerate(SHOTS, 1):
        im = Image.open(SRC / "Скріншоти с телефона" / f"Скріншоти додатку телефон {folder}" / f"{n}.png").convert("RGB")
        im.resize((360, round(360 * im.height / im.width)), Image.LANCZOS).save(ROOT / "img" / "shots" / f"tonnworkout-{lang}-{i}.webp", "WEBP", quality=80, method=6)

bg = Image.new("RGB", (1200, 630), (9, 24, 23))
for i, x in ((1, 76), (4, 453), (6, 830)):
    s = Image.open(ROOT / "img" / "shots" / f"tonnworkout-en-{i}.webp").convert("RGB")
    s = s.resize((278, round(278 * s.height / s.width)), Image.LANCZOS)
    w, h = s.width + 16, s.height + 16
    ph = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    ImageDraw.Draw(ph).rounded_rectangle((0, 0, w - 1, h - 1), radius=34, fill=(38, 116, 112))
    mask = Image.new("L", s.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, s.width - 1, s.height - 1), radius=26, fill=255)
    ph.paste(s, (8, 8), mask)
    bg.paste(ph, (x, 40), ph)
bg.save(ROOT / "img" / "og-tonnworkout.jpg", quality=88)
print("ok", len(TEXTS))
