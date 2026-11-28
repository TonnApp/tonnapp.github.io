# Польська версія блогу й хабів. Підключається в build.py: POSTS[...]["pl"], HUBS[...]["T"]["pl"], BLOG_T["pl"], DISCLAIMER["pl"].
# Додавати можна порціями: сторінка з'являється лише для тих статей і хабів, де є "pl".
# Формат тіла статті такий самий, як в posts.py: [[файл.jpg|підпис]] — картинка з img/blog/.
# Назви програм TonnYog — як у польському застосунку (data/standardPrograms.ts).

BLOG_T_PL = {"blog": "Blog", "title": "Blog Tonn – joga, rozciąganie i oddychanie: praktyczne porady",
             "desc": "Praktyczne porady o jodze dla początkujących, rozciąganiu, oddychaniu i zdrowych nawykach od zespołu aplikacji Tonn.",
             "h1": "Blog Tonn", "lead": "Praktyczne porady o jodze, rozciąganiu i oddychaniu.", "min": "min czytania",
             "related": "Więcej artykułów", "tryh": "Ćwicz z aplikacją", "get": "Pobierz z Google Play",
             "soon": "jest w przygotowaniu", "tryy": "Tymczasem wypróbuj pozy w TonnYog", "pub": "Opublikowano"}

DISCLAIMER_PL = ("Artykuł ma wyłącznie charakter ogólnoinformacyjny i nie jest poradą medyczną. Jeśli jesteś w ciąży, masz kontuzję "
                 "lub przewlekłą chorobę, przed rozpoczęciem ćwiczeń skonsultuj się z lekarzem. Przerwij każde ćwiczenie, które "
                 "powoduje ostry ból, zawroty głowy lub drętwienie.")

HUB_PL = {}

HUB_PL["yoga"] = {
 "nav": "Joga",
 "title": "Joga: porady, pozy, rozciąganie i oddychanie | Tonn",
 "desc": "Zbiór praktycznych porad o jodze: programy dla początkujących, joga poranna i wieczorna, troska o plecy, gibkość, szpagat, oddychanie i medytacja.",
 "h1": "Joga: wszystkie porady",
 "intro": ["Joga to praktyka ruchu, oddechu i uwagi. Może być tak łagodna jak dziesięciominutowe wieczorne rozciąganie albo tak wymagająca jak długa, siłowa sekwencja. Na tej stronie zebraliśmy nasze praktyczne porady, byś mógł znaleźć odpowiedni punkt startu i podążać jasną ścieżką.",
           "Nie wiesz, od czego zacząć? Weź plan dla początkujących, dodaj krótką praktykę poranną lub wieczorną i korzystaj z porad o oddychaniu, aby się rozluźnić. Poruszaj się w komfortowym zakresie i przerwij, jeśli coś boli."],
 "groups": ["Na początek i codzienne praktyki", "Gibkość, rozciąganie i szpagat", "Oddychanie i medytacja"],
 "app_h": "Ćwicz jogę z aplikacją",
 "app_p": "TonnYog to aplikacja do jogi offline na Androida: programy na 30 dni, zajęcia z głosem prowadzącym, poradnik póz z obrazkami i kreator własnych programów.",
}

POSTS_PL = {}

POSTS_PL["yoga-for-beginners-at-home"] = {
 "title": "Joga dla początkujących w domu: prosty plan na 30 dni",
 "desc": "Zacznij jogę w domu z prostym planem na 30 dni dla początkujących: jak często ćwiczyć, jakich póz uczyć się najpierw i jak unikać typowych błędów.",
 "body": """
<p>Nie potrzebujesz studia, specjalnego sprzętu ani gibkości, żeby zacząć jogę. Wystarczą cichy kąt, mata (albo twardy dywan) i 10–15 minut. Ten poradnik pokazuje, co przygotować, jakich póz uczyć się najpierw i jak zbudować 30-dniowy nawyk, który naprawdę uda się utrzymać.</p>
<h2>Zanim zaczniesz</h2>
<ul>
<li><strong>Miejsce i czas.</strong> Wybierz miejsce, w którym możesz rozłożyć ramiona na boki. Ćwicz na pusty żołądek lub dwie godziny po posiłku.</li>
<li><strong>Ubranie.</strong> Cokolwiek, co pozwala swobodnie się ruszać. Jogę ćwiczy się boso.</li>
<li><strong>Cel.</strong> Na początku celuj w trzy–cztery sesje w tygodniu. Krótka, regularna praktyka jest lepsza niż jedna długa sesja w miesiącu.</li>
<li><strong>Oddychanie.</strong> Oddychaj nosem, płynnie i bez wstrzymywania oddechu. Jeśli nie możesz spokojnie oddychać w pozie, zmniejsz intensywność.</li>
</ul>
<h2>Sześć póz do nauki na początek</h2>
<p><strong>1. Pies z głową w dół.</strong> Rozciąga tył nóg i barki. Jeśli tylne części ud są napięte, lekko ugnij kolana i odpychaj podłogę dłońmi.</p>
[[dog.jpg|Pies z głową w dół]]
<p><strong>2. Kot-krowa.</strong> Łagodna rozgrzewka kręgosłupa w podporze klęcznym: zaokrąglaj plecy na wydechu, unoś klatkę piersiową na wdechu.</p>
[[catcow.jpg|Poza kot-krowa]]
<p><strong>3. Sfinks.</strong> Delikatne wygięcie do tyłu, które otwiera klatkę piersiową i wzmacnia dolny odcinek pleców bez wysiłku.</p>
[[sphinx.jpg|Poza sfinksa]]
<p><strong>4. Niski wykrok.</strong> Otwiera biodra i wzmacnia nogi. Utrzymuj przednie kolano nad kostką i rozluźnione barki; jeśli potrzebujesz więcej oparcia, opuść tylne kolano na podłogę.</p>
[[lunge.jpg|Niski wykrok]]
<p><strong>5. Pozycja dziecka.</strong> Poza odpoczynku, do której wracasz zawsze, gdy potrzebujesz przerwy. Usiądź na piętach, wyciągnij ramiona do przodu i oprzyj czoło na podłodze.</p>
[[child.jpg|Pozycja dziecka, poza odpoczynku]]
<p><strong>6. Motyl.</strong> Poza siedząca na biodra. Usiądź prosto i pozwól kolanom opadać naturalnie; nie dociskaj ich.</p>
<h2>Plan na 30 dni</h2>
<ul>
<li><strong>Dni 1–7: podstawy.</strong> 10–15 minut. Naucz się sześciu póz powyżej, trzymaj każdą przez 3–5 oddechów i zakończ krótkim odpoczynkiem na plecach.</li>
<li><strong>Dni 8–14: dodaj wykroki i skłony w przód.</strong> 15 minut. Powtórz sekwencję po obu stronach i dodaj na końcu minutę spokojnego oddychania.</li>
<li><strong>Dni 15–21: siła i równowaga.</strong> 15–20 minut. Trzymaj pozy nieco dłużej (5–8 oddechów).</li>
<li><strong>Dni 22–30: płynna sekwencja.</strong> 20 minut. Połącz pozy w płynną sekwencję i zakończ pięciominutowym relaksem.</li>
</ul>
<p>Rób jeden lub dwa dni odpoczynku w tygodniu. Jeśli opuścisz dzień, po prostu kontynuuj od miejsca, w którym przerwałeś; nie próbuj nadrabiać.</p>
<h2>Typowe błędy początkujących</h2>
<ul>
<li>Wymuszanie pozy, by wyglądała jak ze zdjęcia. Celem nie jest głębokość, lecz komfortowy oddech.</li>
<li>Wstrzymywanie oddechu lub oddychanie krótkimi łapczywymi wdechami.</li>
<li>Pomijanie rozgrzewki i wyciszenia.</li>
<li>Ćwiczenie mimo ostrego bólu. Rozciąganie powinno dawać łagodne napięcie, nigdy ból.</li>
<li>Porównywanie się z innymi. Każde ciało jest inne.</li>
</ul>
<h2>Jak to ułatwić</h2>
<p>Gotowy program zdejmuje najtrudniejszą część, czyli decydowanie, co robić każdego dnia. Aplikacja TonnYog ma 30-dniowy kurs dla początkujących, zajęcia z głosem prowadzącym, poradnik póz z obrazkami i działa w pełni offline, więc możesz ćwiczyć gdziekolwiek.</p>
""",
}

POSTS_PL["morning-yoga-10-minute-routine"] = {
 "title": "Joga poranna: 10-minutowa rutyna na dobry początek dnia",
 "desc": "Prosta 10-minutowa poranna rutyna jogi: łagodne pozy, które budzą ciało, poprawiają koncentrację i nadają dniu spokojny ton.",
 "body": """
<p>Dziesięć minut łagodnego ruchu rano może rozbudzić sztywne stawy, poprawić krążenie i dać spokojny start, zanim dzień nabierze tempa. Nie potrzebujesz maty ani doświadczenia: poniższe pozy są łatwe i można je wykonać zaraz przy łóżku.</p>
<h2>Zanim zaczniesz</h2>
<ul>
<li>Wypij szklankę wody i, jeśli możesz, otwórz okno.</li>
<li>Poruszaj się powoli. Rano ciało jest sztywniejsze niż wieczorem, więc nigdy nie wymuszaj rozciągnięcia.</li>
<li>Oddychaj nosem i łącz każdy ruch z oddechem.</li>
</ul>
<h2>Rutyna</h2>
<p><strong>1. Wyciągnięcie rąk w górę w staniu (1 minuta).</strong> Stań prosto, na wdechu unieś ramiona nad głowę, na wydechu opuść je. Powtórz powoli pięć–sześć razy, by obudzić barki i boki ciała.</p>
[[reach.jpg|Wyciągnięcie rąk w górę w staniu]]
<p><strong>2. Skłon w przód w staniu (1 minuta).</strong> Pochyl się w biodrach, pozwól głowie zwisać ciężko i ugnij kolana tak bardzo, jak potrzebujesz. Oddychaj głęboko i pozwól, by tył nóg się rozluźnił.</p>
[[fold.jpg|Skłon w przód w staniu]]
<p><strong>3. Kot-krowa (2 minuty).</strong> W podporze klęcznym zaokrąglaj plecy na wydechu i unoś klatkę piersiową na wdechu. To łagodnie rozgrzewa kręgosłup.</p>
[[catcow.jpg|Poza kot-krowa]]
<p><strong>4. Pies z głową w dół (1–2 minuty).</strong> Odpychaj podłogę i „pedałuj” stopami, uginając po kolei jedno kolano. Ta poza rozciąga cały tył ciała.</p>
[[dog.jpg|Pies z głową w dół]]
<p><strong>5. Niski wykrok (1 minuta na stronę).</strong> Otwiera przód biodra i uda. Utrzymuj tułów wyprostowany.</p>
<p><strong>6. Pozycja dziecka (1 minuta).</strong> Odpocznij, oddychaj i wyznacz sobie intencję na dzień.</p>
<h2>Zrób z tego nawyk</h2>
<p>Wykonuj rutynę codziennie o tej samej porze, tuż po przebudzeniu lub umyciu zębów. Krótko i regularnie jest lepiej niż długo i rzadko. Jeśli opuścisz dzień, po prostu wróć następnego ranka.</p>
<p>Aplikacja TonnYog ma szybkie programy, takie jak „Poranna rozgrzewka”, z prowadzeniem głosowym, więc nie musisz patrzeć w ekran.</p>
""",
}

POSTS_PL["bedtime-yoga-for-better-sleep"] = {
 "title": "Joga przed snem: 5 póz, które pomagają szybciej zasnąć",
 "desc": "Pięć łagodnych póz jogi przed snem, które uwalniają napięcie, zwalniają oddech i przygotowują ciało do spokojnego snu.",
 "body": """
<p>Spokojna wieczorna rutyna mówi ciału, że czas odpocząć. Łagodna, powolna joga przed snem uwalnia napięcie dnia i zwalnia oddech, co wielu osobom pomaga zasnąć. Przyciemnij światło, utrzymuj w pokoju ciepło i nie spiesz się.</p>
<h2>Pięć póz na wieczór</h2>
<p><strong>1. Nogi w górze przy ścianie (3–5 minut).</strong> Połóż się na plecach, opierając nogi o ścianę. To klasyczna regenerująca poza dla zmęczonych nóg.</p>
[[legsup.jpg|Nogi w górze przy ścianie]]
<p><strong>2. Pozycja dziecka (1–2 minuty).</strong> Usiądź na piętach i oprzyj czoło na podłodze. Oddychaj w kierunku pleców.</p>
[[child.jpg|Pozycja dziecka]]
<p><strong>3. Szczęśliwe dziecko (1 minuta).</strong> Na plecach chwyć stopy lub podudzia i delikatnie kołysz się na boki, by rozluźnić dolny odcinek pleców i biodra.</p>
[[happy.jpg|Poza szczęśliwego dziecka]]
<p><strong>4. Skręt w leżeniu (1 minuta na stronę).</strong> Opuść kolana na jedną stronę, a barki zostaw na podłodze. Łagodny skręt rozluźnia kręgosłup.</p>
[[recltwist.jpg|Skręt w leżeniu]]
<p><strong>5. Motyl w leżeniu (2–3 minuty).</strong> Złącz stopy podeszwami i pozwól kolanom opaść na boki. W razie potrzeby podeprzyj je poduszkami.</p>
<h2>Zakończ oddychaniem</h2>
<p>Połóż się na plecach i oddychaj tak, by wydech był trochę dłuższy niż wdech, na przykład wdech na cztery, wydech na sześć. Po pięciu minutach prawdopodobnie poczujesz się cięższy i spokojniejszy.</p>
<h2>Wskazówki</h2>
<ul>
<li>Unikaj głębokich lub mocnych rozciągań przed snem; mogą zbyt pobudzać.</li>
<li>Wyłącz ekrany co najmniej 30 minut przed końcem praktyki.</li>
<li>Powtarzaj rutynę codziennie, by stała się sygnałem do snu.</li>
</ul>
<p>Aplikacja TonnYog zawiera program „Środek uspokajający na noc”, stworzony właśnie do tego.</p>
""",
}

POSTS_PL["yoga-for-back-pain-office-workers"] = {
 "title": "Joga dla pleców: łagodne ćwiczenia dla osób pracujących przy biurku",
 "desc": "Łagodne ćwiczenia jogi na plecy po długich godzinach siedzenia: jak rozluźnić sztywność, jakie pozy wybrać i czego unikać.",
 "body": """
<p>Długie godziny przy biurku napinają biodra, zaokrąglają barki i usztywniają dolny odcinek pleców. Łagodna joga może przywrócić ruchomość i złagodzić codzienne napięcie. Ten artykuł dotyczy zwykłej sztywności, a nie urazów czy silnego bólu: jeśli masz ostry ból pleców, drętwienie lub zdiagnozowaną chorobę, przed ćwiczeniami porozmawiaj z lekarzem.</p>
<h2>Łagodne pozy do wypróbowania</h2>
<p><strong>Kot-krowa.</strong> Porusza cały kręgosłup. Wykonaj 8–10 powolnych obrotów w rytmie oddechu.</p>
[[catcow.jpg|Poza kot-krowa]]
<p><strong>Pozycja dziecka.</strong> Wydłuża plecy i odpoczywają w niej mięśnie. Zostań na 5–8 oddechów.</p>
[[child.jpg|Pozycja dziecka]]
<p><strong>Niska kobra.</strong> Niewielkie, łagodne wygięcie do tyłu, które budzi mięśnie pleców. Trzymaj łokcie blisko ciała, a szyję długą.</p>
[[cobra.jpg|Poza niskiej kobry]]
<p><strong>Kolana do klatki.</strong> Leżąc na plecach, obejmij kolana i delikatnie się kołysz, by rozluźnić dolny odcinek pleców.</p>
[[kneeschest.jpg|Kolana do klatki piersiowej]]
<p><strong>Skręt w leżeniu.</strong> Miękki obrót dla kręgosłupa i boków ciała.</p>
<h2>Jak ćwiczyć</h2>
<ul>
<li>Wykonuj krótką sekwencję codziennie, najlepiej wieczorem lub w przerwie.</li>
<li>Poruszaj się powoli i pozostań w komfortowym zakresie.</li>
<li>Wstawaj i ruszaj się co 45–60 minut siedzenia; żadna poza nie zrekompensuje całego dnia bez ruchu.</li>
</ul>
<h2>Czego unikać</h2>
<ul>
<li>Głębokich skłonów w przód z prostymi nogami, jeśli dolny odcinek pleców jest wrażliwy; zamiast tego ugnij kolana.</li>
<li>Wymuszania skrętów lub głębokich wygięć do tyłu.</li>
<li>Każdego ruchu, który powoduje ostry ból, mrowienie lub drętwienie nóg.</li>
</ul>
<p>Aplikacja TonnYog ma szybki program „Zdrowy kręgosłup” oraz poradnik póz z opisami krok po kroku.</p>
""",
}

POSTS_PL["yoga-for-men-myths-and-benefits"] = {
 "title": "Joga dla mężczyzn: mity, korzyści i od czego zacząć",
 "desc": "Joga dla mężczyzn: popularne mity o gibkości, korzyści dla siły i regeneracji oraz prosty plan na start.",
 "body": """
<p>Wielu mężczyzn omija jogę z powodu kilku uporczywych mitów. Tymczasem joga jest praktycznym uzupełnieniem treningu siłowego, biegania i pracy przy biurku. Oto, co jest prawdą i jak zacząć.</p>
<h2>Popularne mity</h2>
<ul>
<li><strong>„Nie jestem wystarczająco gibki.”</strong> Joga to sposób, by stać się gibkim. Nikt nie musi zaczynać jako gibki.</li>
<li><strong>„To zbyt łatwe.”</strong> Utrzymanie wykroku lub deski przez minutę przy równym oddechu jest wymagające.</li>
<li><strong>„To tylko dla kobiet.”</strong> Przez wieki jogę praktykowali głównie mężczyźni, a dziś korzysta z niej wielu sportowców.</li>
</ul>
<h2>Co ci daje</h2>
<ul>
<li>Lepszy zakres ruchu w biodrach i barkach, które często ograniczają przysiady i wyciskanie.</li>
<li>Silniejszy core i lepszą równowagę.</li>
<li>Spokojniejszy oddech i szybszą regenerację psychiczną po stresujących dniach.</li>
</ul>
<h2>Od czego zacząć</h2>
<p><strong>Pies z głową w dół</strong> rozciąga tył nóg i barki.</p>
[[dog.jpg|Pies z głową w dół]]
<p><strong>Niski wykrok</strong> otwiera zginacze bioder, które napinają się od siedzenia.</p>
[[lunge.jpg|Niski wykrok]]
<p><strong>Poza gołębia</strong> to głębokie otwarcie bioder; wchodź w nią stopniowo i używaj poduszek jako podparcia.</p>
[[pigeon.jpg|Poza gołębia]]
<p>Zacznij od dwóch–trzech sesji w tygodniu po 15–20 minut, w dni odpoczynku lub po treningu. Gdy poczujesz się swobodnie, dodaj dłuższą sesję.</p>
<p>TonnYog ma programy dla początkujących i zaawansowanych; możesz wybrać krótką rutynę po siłowni.</p>
""",
}

POSTS_PL["how-long-to-hold-yoga-poses"] = {
 "title": "Jak długo trzymać każdą pozę jogi?",
 "desc": "Jak długo trzymać pozy jogi: proste wskazówki dla początkujących według rodzaju pozy, sygnały, że czas wyjść z pozy, i jak bezpiecznie wydłużać czas.",
 "body": """
<p>Jedno z najczęstszych pytań początkujących brzmi: jak długo zostawać w każdej pozie. Nie ma jednej magicznej liczby, ale są rozsądne wskazówki. Najlepszą miarą jest oddech: jeśli oddychasz spokojnie i płynnie, możesz zostać; jeśli oddech staje się poszarpany, czas wyjść z pozy.</p>
<h2>Krótki przewodnik</h2>
<ul>
<li><strong>Początkujący, większość póz:</strong> 15–30 sekund, około 3–5 powolnych oddechów.</li>
<li><strong>Pozy stojące</strong> (np. Wojownik II): 30–60 sekund na stronę.</li>
<li><strong>Pozy równowagi</strong> (np. Drzewo): 15–30 sekund na stronę. Równowaga męczy, więc krócej też jest w porządku.</li>
<li><strong>Pozy siedzące i skłony w przód:</strong> 30–60 sekund, z czasem do 1–2 minut.</li>
<li><strong>Pozy regenerujące:</strong> 3–5 minut z pełnym podparciem.</li>
<li><strong>Końcowy relaks (Savasana):</strong> 5–10 minut.</li>
<li><strong>Płynne sekwencje:</strong> zwykle jeden oddech na ruch.</li>
</ul>
[[triangle.jpg|Poza trójkąta: poza stojąca, 30–60 sekund na stronę]]
<h2>Dlaczego czas ma znaczenie</h2>
<p>Krótkie utrzymania budują świadomość i kontrolę nad ciałem. Dłuższe pozwalają mięśniom się rozluźnić i wydłużyć oraz uczą cierpliwości i równego oddechu. Dobra sesja łączy: krótsze pozy aktywne, dłuższe rozciągania pasywne i końcowy odpoczynek.</p>
<h2>Sygnały, że czas wyjść z pozy</h2>
<ul>
<li>Ostry, kłujący lub piekący ból, zwłaszcza w stawach.</li>
<li>Drętwienie lub mrowienie.</li>
<li>Zawroty głowy lub zadyszka.</li>
<li>Drżenie, które się nasila i sprawia, że tracisz kontrolę nad pozą.</li>
</ul>
<p>Lekkie napięcie mięśni lub delikatne drżenie nóg jest normalne. Ostry ból nie.</p>
[[child.jpg|Pozycja dziecka: poza odpoczynku, w której możesz zostać minutę lub dłużej]]
<h2>Jak bezpiecznie trzymać dłużej</h2>
<ul>
<li>Dodawaj tylko po 5 sekund naraz. Postępuj powoli, w tygodniach, a nie dniach.</li>
<li>Licz oddechy zamiast sekund, jeśli patrzenie na zegar cię spina.</li>
<li>Używaj pomocy, takich jak klocki lub ściana, by pozę dało się utrzymać.</li>
<li>Zawsze trzymaj obie strony tak samo długo.</li>
<li>Wychodź z pozy tak wolno, jak do niej weszłeś.</li>
</ul>
<h2>Ustaw czas w aplikacji</h2>
<p>W TonnYog każde ćwiczenie ma zalecany czas, który możesz skrócić lub wydłużyć o 5 sekund, dopasowując do swojego poziomu, z komunikatami głosowymi i odliczaniem, które mówią, kiedy zmienić pozę. Aplikacja działa offline, więc możesz ćwiczyć gdziekolwiek.</p>
""",
}

POSTS_PL["improve-flexibility-in-30-days"] = {
 "title": "Jak poprawić gibkość w 30 dni: realistyczny plan",
 "desc": "Realistyczny 30-dniowy plan poprawy gibkości: jak często się rozciągać, które ćwiczenia działają najlepiej i jak śledzić postępy.",
 "body": """
<p>Trzydzieści dni nie zrobi z ciebie kontorsjonisty, ale to dość, by wyraźnie poczuć się luźniej i zbudować trwały nawyk. Gibkość poprawia się dzięki regularnej, cierpliwej praktyce, a nie ekstremalnym rozciągnięciom.</p>
<h2>Zasady</h2>
<ul>
<li><strong>Częstotliwość wygrywa z intensywnością.</strong> Dziesięć–piętnaście minut pięć razy w tygodniu jest lepsze niż jedna długa sesja.</li>
<li><strong>Rozgrzej się.</strong> Kilka minut lekkiego ruchu przed rozciąganiem.</li>
<li><strong>Trzymaj, nie podskakuj.</strong> Zostań w każdym rozciągnięciu 30–60 sekund i oddychaj powoli.</li>
<li><strong>Rozciągaj do napięcia, nie do bólu.</strong> Celuj w łagodne do umiarkowanego pociągnięcie.</li>
</ul>
<h2>Podstawowe rozciągania</h2>
<p><strong>Skłon w przód w siadzie</strong> na tył nóg i kręgosłup.</p>
[[seatedfold.jpg|Skłon w przód w siadzie]]
<p><strong>Poza piramidy</strong> na tylne części ud.</p>
[[pyramid.jpg|Poza piramidy]]
<p><strong>Motyl</strong> na wewnętrzne części ud i biodra.</p>
[[butterfly.jpg|Poza motyla]]
<p>Dodaj niski wykrok na zginacze bioder i rozciąganie barków, jeśli dużo siedzisz.</p>
<h2>30 dni</h2>
<ul>
<li><strong>Tydzień 1:</strong> 10 minut, pięć dni. Naucz się rozciągań i zauważ, gdzie jesteś napięty.</li>
<li><strong>Tydzień 2:</strong> 12–15 minut. Dodaj drugą rundę najtrudniejszego rozciągania.</li>
<li><strong>Tydzień 3:</strong> 15 minut. Trzymaj każde rozciąganie trochę dłużej.</li>
<li><strong>Tydzień 4:</strong> 15–20 minut. Powtórz test z pierwszego tygodnia.</li>
</ul>
<h2>Śledź postępy</h2>
<p>W pierwszym dniu zanotuj, jak daleko sięgasz w skłonie w przód w siadzie, a potem powtórz test w 30. dniu. Widoczne postępy podtrzymują motywację.</p>
""",
}

POSTS_PL["how-to-do-the-splits"] = {
 "title": "Jak zrobić szpagat: bezpieczny plan krok po kroku",
 "desc": "Bezpieczny plan dojścia do szpagatu: rozgrzewka, najlepsze rozciągania, jak długo je trzymać, jak często ćwiczyć i jakich błędów unikać.",
 "body": """
<p>Szpagat wygląda imponująco, ale nie jest darem dla wybranych. Z bezpieczną rutyną i cierpliwością większość zdrowych osób może się do niego zbliżyć. Bądź jednak realistą: zajmuje to tygodnie lub miesiące, a termin zależy od twojej wyjściowej gibkości, wieku i systematyczności.</p>
<h2>Dwa rodzaje szpagatu</h2>
<p><strong>Szpagat podłużny</strong> (jedna noga z przodu, druga z tyłu) wymaga gibkich tylnych części ud i zginaczy bioder. <strong>Szpagat poprzeczny</strong> (nogi na boki) wymaga otwartych wewnętrznych części ud. Wybierz jeden i trenuj go najpierw; rozciągania częściowo się pokrywają.</p>
[[straddle.jpg|Szpagat poprzeczny]]
<h2>Najpierw rozgrzewka</h2>
<p>Nigdy nie rozciągaj zimnych mięśni. Poświęć 5–10 minut na szybki marsz w miejscu, wymachy nóg, łagodne przysiady i wykroki, aż poczujesz ciepło. Rozgrzany mięsień rozciąga się dalej i z mniejszym ryzykiem.</p>
<h2>Najlepsze rozciągania</h2>
<ul>
<li><strong>Niski wykrok.</strong> Otwiera zginacze bioder tylnej nogi. Utrzymuj biodra w jednej linii.</li>
<li><strong>Poza piramidy.</strong> Skłon w przód z prostą przednią nogą na tylne części ud.</li>
<li><strong>Półszpagat.</strong> Biodra cofnięte nad tylnym kolanem, przednia noga prosta, łagodny skłon do przodu.</li>
<li><strong>Motyl.</strong> Otwiera wewnętrzne części ud, przydatny przy szpagacie poprzecznym.</li>
</ul>
[[lunge.jpg|Niski wykrok na zginacze bioder]]
[[pyramid.jpg|Poza piramidy na tylne części ud]]
<h2>Jak ćwiczyć</h2>
<ul>
<li>Trenuj trzy–cztery razy w tygodniu; między ciężkimi sesjami daj mięśniom dzień odpoczynku.</li>
<li>Trzymaj każde rozciąganie 30–60 sekund, oddychając powoli. Na każdym wydechu możesz zejść nieco głębiej.</li>
<li>Nigdy nie podskakuj. Podskoki wywołują odruch obronny i zwiększają ryzyko naciągnięcia.</li>
<li>Używaj podparcia: klocków, poduszek lub złożonego koca pod dłońmi lub biodrami. Podparcie pozwala się rozluźnić, a rozluźnione mięśnie się wydłużają.</li>
<li>Rób obie strony, nawet jeśli jedna jest gibsza.</li>
</ul>
<h2>Typowe błędy</h2>
<ul>
<li><strong>Wymuszanie.</strong> Ból oznacza stop. Celuj w mocne, ale znośne napięcie.</li>
<li><strong>Skręcanie bioder.</strong> W szpagacie podłużnym utrzymuj biodra w jednej linii, a palce tylnej stopy skierowane w dół lub starannie obrócone, nie wywinięte na zewnątrz.</li>
<li><strong>Zaniedbywanie zginaczy bioder.</strong> Wielu ludzi rozciąga tylko tylne części ud, a potem dziwi się, że postępy stają.</li>
<li><strong>Pomijanie odpoczynku.</strong> Gibkość poprawia się podczas regeneracji. Przeciąganie podrażnia mięśnie i spowalnia postępy.</li>
</ul>
<h2>Tygodniowy szablon</h2>
<p>Dzień 1: wykrok i piramida. Dzień 2: odpoczynek lub spacer. Dzień 3: półszpagat i motyl. Dzień 4: odpoczynek. Dzień 5: wszystkie rozciągania, trochę dłużej. Weekendy: łagodna mobilność. Notuj odległość między biodrami a podłogą, by widzieć postępy.</p>
<h2>Niech aplikacja to zaplanuje</h2>
<p>Wiele z powyższych póz możesz ćwiczyć w TonnYog.</p>
""",
}

POSTS_PL["middle-splits-step-by-step"] = {
 "title": "Szpagat poprzeczny: plan krok po kroku",
 "desc": "Jak bezpiecznie dążyć do szpagatu poprzecznego: rozgrzewka, kluczowe rozciągania, jak często ćwiczyć i typowe błędy.",
 "body": """
<p>Szpagat poprzeczny wymaga otwartych wewnętrznych części ud i rozluźnionych bioder. Postępy zajmują tygodnie lub miesiące i zależą od punktu wyjścia. Działa cierpliwa, regularna praca z oddechem; wymuszanie kończy się jedynie naciągnięciami.</p>
<h2>Rozgrzewka</h2>
<p>Poświęć 5–10 minut na szybki marsz, wymachy nóg i wykroki boczne, aż poczujesz ciepło. Nigdy nie rozciągaj zimnych mięśni.</p>
<h2>Kluczowe rozciągania</h2>
<p><strong>Szeroki skłon w przód.</strong> Stopy szeroko, skłon w przód od bioder z długim kręgosłupem.</p>
[[widefold.jpg|Szeroki skłon w przód]]
<p><strong>Wykrok boczny.</strong> Zniżaj się na jedną stronę z drugą nogą prostą, zmieniając strony.</p>
[[sidelunge.jpg|Wykrok boczny]]
<p><strong>Poza żaby.</strong> Głębokie otwarcie wewnętrznych części ud; podłóż poduszkę pod kolana.</p>
[[frog.jpg|Poza żaby]]
<p>Ćwicz też pozę motyla i skłon w przód w siadzie rozkrocznym.</p>
<h2>Jak ćwiczyć</h2>
<ul>
<li>Trenuj 3–4 razy w tygodniu; między sesjami odpoczywaj.</li>
<li>Trzymaj każde rozciąganie 30–60 sekund.</li>
<li>Rozluźnij biodra i pozwól grawitacji pracować.</li>
<li>Nie podskakuj i przerwij przy ostrym bólu, zwłaszcza w kolanie.</li>
</ul>
<h2>Typowe błędy</h2>
<ul>
<li>Ustawianie palców tak, że skręcają kolana; trzymaj kolana w linii z palcami.</li>
<li>Zaokrąglanie pleców zamiast skłonu od bioder.</li>
<li>Pośpiech: postęp rzędu kilku centymetrów miesięcznie jest normalny.</li>
</ul>
""",
}

POSTS_PL["stretching-after-workout"] = {
 "title": "Rozciąganie po treningu: co, jak długo i dlaczego",
 "desc": "Jak się rozciągać po ćwiczeniach: które mięśnie rozciągać, jak długo trzymać każde rozciąganie i jakich błędów unikać.",
 "body": """
<p>Krótkie rozciąganie po treningu pomaga ciału się uspokoić i utrzymuje swobodę stawów. Nie usunie całej zakwasowej bolesności, ale to przyjemne wyciszenie i dobry nawyk dla gibkości. Rozciągaj się, gdy mięśnie są ciepłe, zaraz po sesji.</p>
<h2>Podstawowe zasady</h2>
<ul>
<li>Poświęć 5–10 minut, skupiając się na mięśniach, których właśnie używałeś.</li>
<li>Trzymaj każde rozciąganie 20–40 sekund bez podskoków.</li>
<li>Oddychaj powoli i rozluźniaj się w rozciągnięciu z każdym wydechem.</li>
<li>Rozciągaj do lekkiego napięcia, nigdy do bólu.</li>
</ul>
<h2>Prosta rutyna wyciszająca</h2>
<p><strong>Rozciąganie mięśnia czworogłowego.</strong> W staniu chwyć stopę za sobą i trzymaj kolana razem. Dla równowagi oprzyj się o ścianę.</p>
[[quadwall.jpg|Rozciąganie mięśnia czworogłowego w staniu przy ścianie]]
<p><strong>Rozciąganie łydek.</strong> Dociśnij piętę do podłogi z prostą nogą z tyłu, dłonie na ścianie.</p>
[[calfwall.jpg|Rozciąganie łydek przy ścianie]]
<p><strong>Rozciąganie klatki piersiowej.</strong> Otwórz ramiona za plecami, by rozluźnić klatkę po ćwiczeniach wyciskających.</p>
[[chest.jpg|Rozciąganie klatki piersiowej]]
<p><strong>Tylne części ud i biodra.</strong> Skłon w przód w staniu lub w siadzie oraz rozciąganie „czwórka”.</p>
<h2>Typowe błędy</h2>
<ul>
<li>Pomijanie wyciszenia, bo się spieszysz. Nawet trzy minuty pomagają.</li>
<li>Wstrzymywanie oddechu.</li>
<li>Długie statyczne rozciągania przed ciężkim lub dynamicznym treningiem; zamiast nich rób ruchy dynamiczne.</li>
</ul>
""",
}

POSTS_PL["breathing-techniques-for-calm"] = {
 "title": "Techniki oddechowe dla spokoju: 4 proste ćwiczenia",
 "desc": "Cztery łatwe ćwiczenia oddechowe, które uspokajają w kilka minut: oddychanie brzuszne, oddech kwadratowy, dłuższy wydech i 4-7-8, z wskazówkami dla początkujących.",
 "body": """
<p>Oddychanie to jedyna funkcja ciała, która działa automatycznie, a jednocześnie możemy ją świadomie kontrolować. Powolny, równy oddech sygnalizuje układowi nerwowemu, że jesteś bezpieczny, dlatego ćwiczenia oddechowe stosuje się do relaksu, przed snem i w stresujących momentach. Oto cztery proste techniki, które możesz wypróbować już dziś.</p>
<h2>Podstawy</h2>
<ul>
<li>Usiądź wygodnie z prostymi plecami lub połóż się.</li>
<li>Oddychaj nosem, chyba że technika mówi inaczej.</li>
<li>Nigdy się nie wysilaj. Oddech powinien być łatwy i cichy.</li>
<li>Pięć minut wystarczy. Regularne, krótkie sesje działają lepiej niż jedna długa.</li>
</ul>
[[butterfly.jpg|Wygodna pozycja siedząca do ćwiczeń oddechowych]]
<h2>1. Oddychanie brzuszne (przeponowe)</h2>
<p>Połóż jedną dłoń na klatce piersiowej, drugą na brzuchu. Wdychaj powoli nosem tak, by brzuch unosił się bardziej niż klatka; wydychaj powoli i pozwól brzuchowi opaść. Kontynuuj przez trzy do pięciu minut. To fundament wszystkich pozostałych technik.</p>
<h2>2. Oddech kwadratowy</h2>
<p>Wdech na 4 liczenia, zatrzymanie na 4, wydech na 4, zatrzymanie na 4, potem powtórz. Równy rytm skupia uwagę i jest popularny do zachowania spokoju pod presją. Jeśli cztery liczenia to dla ciebie za dużo, zacznij od trzech.</p>
<h2>3. Dłuższy wydech</h2>
<p>Wdech na 4 liczenia i wydech na 6 lub 8. Dłuższy wydech zwykle rozluźnia, więc ta technika to dobry wybór, gdy czujesz napięcie lub masz kłopot z zasypianiem.</p>
<h2>4. Oddech 4-7-8</h2>
<p>Wdychaj cicho nosem na 4 liczenia, zatrzymaj na 7 i wydychaj powoli ustami na 8. Zacznij od zaledwie czterech cykli. Zatrzymania oddechu mogą być intensywne, więc nie forsuj się.</p>
<h2>Wskazówki dla początkujących</h2>
<ul>
<li>Ćwicz o tej samej porze każdego dnia, na przykład po przebudzeniu lub przed snem.</li>
<li>Jeśli poczujesz zawroty głowy lub dyskomfort, wróć do normalnego oddychania.</li>
<li>Utrzymuj rozluźnione barki i żuchwę.</li>
<li>Jeśli liczenie rozprasza, skorzystaj z przewodnika wizualnego lub dźwiękowego.</li>
</ul>
[[relax.jpg|Leżenie to kolejna wygodna pozycja do ćwiczeń oddechowych]]
<h2>Oddychanie z prowadzeniem w aplikacjach</h2>
<p>TonnYog zawiera prowadzące koło oddechu z równym rytmem (4 sekundy wdech, 4 sekundy wydech), które możesz włączyć podczas praktyki.</p>
""",
}

POSTS_PL["guided-breathing-circle-explained"] = {
 "title": "Czym jest prowadzące koło oddechu i dlaczego działa",
 "desc": "Prowadzące koło oddechu to wizualny rozrusznik wolnego oddechu. Dowiedz się, jak działa, jak z niego korzystać i komu pomaga.",
 "body": """
<p>Prowadzące koło oddechu to proste narzędzie: koło rośnie, gdy wdychasz, i maleje, gdy wydychasz. Podążając za nim, oddychasz równym, wolnym rytmem, nie musząc liczyć ani patrzeć na zegar.</p>
<h2>Dlaczego przewodnik wizualny pomaga</h2>
<ul>
<li>Zdejmuje z umysłu liczenie, co jest łatwiejsze dla początkujących.</li>
<li>Utrzymuje stały rytm, gdy jesteś rozproszony lub zmęczony.</li>
<li>Sprawia, że ćwiczenia oddechowe są mniej abstrakcyjne i bardziej przyjemne.</li>
</ul>
<h2>Jak z niego korzystać</h2>
<ol>
<li>Usiądź lub połóż się wygodnie i rozluźnij barki.</li>
<li>Wdychaj nosem, gdy koło się powiększa.</li>
<li>Wydychaj powoli, gdy się zmniejsza.</li>
<li>Kontynuuj przez trzy do pięciu minut i zwróć uwagę, jak czuje się ciało.</li>
</ol>
[[twist.jpg|Spokojna pozycja siedząca do ćwiczeń oddechowych]]
<h2>Dla kogo</h2>
<p>Dla każdego, kto chce oddychać spokojniej: początkujących, osób, którym liczenie przeszkadza, oraz tych, którzy chcą się rozluźnić podczas lub po ćwiczeniach. Jeśli rytm wydaje się zbyt szybki lub zbyt wolny, możesz go skrócić lub wydłużyć.</p>
<h2>Wypróbuj w aplikacji</h2>
<p>W TonnYog możesz włączyć przewodnik oddechu podczas praktyki: równy rytm czterech sekund wdechu i czterech sekund wydechu, któremu towarzyszy dźwięk.</p>
""",
}

POSTS_PL["reduce-stress-in-3-minutes-breathing"] = {
 "title": "Jak zmniejszyć stres w 3 minuty: oddychanie w pracy",
 "desc": "Trzyminutowa przerwa na oddychanie przy biurku, która zmniejsza stres: co zrobić, jak to działa i kiedy powtarzać.",
 "body": """
<p>Gdy stres narasta w środku dnia pracy, nie potrzebujesz cichego pokoju ani maty. Trzyminutowa przerwa na oddychanie przy biurku może pomóc się zresetować. Oto prosta rutyna.</p>
<h2>3-minutowy reset</h2>
<ol>
<li><strong>Usiądź prosto (30 sekund).</strong> Stopy na podłodze, barki rozluźnione, dłonie na udach.</li>
<li><strong>Zwolnij oddech (2 minuty).</strong> Wdychaj nosem na cztery liczenia, wydychaj nosem lub przez złożone usta na sześć. Niech będzie łatwo i cicho.</li>
<li><strong>Przeskanuj i rozluźnij (30 sekund).</strong> Zwróć uwagę na żuchwę, barki i dłonie i pozwól im zmięknąć.</li>
</ol>
<p>Dłuższy wydech zwykle uspokaja ciało, dlatego to na nim skupia się ta rutyna.</p>
<h2>Dodaj rozciąganie</h2>
<p>Jeśli możesz wstać, zrób łagodny skłon w przód na dziesięć oddechów z miękkimi kolanami. Rozluźnia szyję i plecy po siedzeniu.</p>
[[fold.jpg|Skłon w przód w staniu na szybki reset]]
<p>Pomaga też skręt w siadzie, który otwiera klatkę piersiową i plecy.</p>
[[twist.jpg|Skręt w siadzie]]
<h2>Kiedy powtarzać</h2>
<ul>
<li>Przed spotkaniem lub trudną rozmową.</li>
<li>Po stresującym mailu lub telefonie.</li>
<li>Co kilka godzin jako nawyk.</li>
</ul>
<p>Jeśli ćwiczenia oddechowe powodują zawroty głowy lub niepokój, wróć do normalnego oddychania. To praktyka uspokajająca, a nie leczenie.</p>
""",
}

POSTS_PL["breathing-exercises-before-sleep"] = {
 "title": "Oddychanie przed snem: techniki, które pomagają się wyciszyć",
 "desc": "Proste techniki oddechowe na wieczór: jak zwolnić, rozluźnić ciało i przygotować się do snu, z krótką rutyną do naśladowania.",
 "body": """
<p>Jeśli w nocy myśli nie dają ci spokoju, powolne oddychanie może pomóc ciału przełączyć się z trybu czujności na tryb odpoczynku. Te techniki zajmują kilka minut i nie wymagają niczego poza łóżkiem.</p>
<h2>Przygotuj się</h2>
<ul>
<li>Połóż się na plecach z poduszką pod głową albo na boku, jeśli tak jest wygodniej.</li>
<li>Przyciemnij światło i odłóż telefon.</li>
<li>Pozwól, by barki, żuchwa i dłonie zmiękły.</li>
</ul>
[[relax.jpg|Leżenie w rozluźnionej pozycji]]
<h2>Trzy techniki</h2>
<p><strong>Dłuższy wydech.</strong> Wdech na cztery liczenia, wydech na sześć do ośmiu. Powtarzaj przez trzy do pięciu minut.</p>
<p><strong>Oddychanie brzuszne.</strong> Połóż dłoń na brzuchu i oddychaj tak, by dłoń unosiła się na wdechu i opadała na wydechu.</p>
<p><strong>Oddech 4-7-8.</strong> Wdech na cztery liczenia, zatrzymanie na siedem, wydech na osiem. Zacznij od czterech cykli i nie forsuj się.</p>
<h2>Łatwa wieczorna rutyna</h2>
<ol>
<li>Unieś stopy na ścianę lub na poduszki na dwie minuty.</li>
<li>Zrób pięć minut dłuższego wydechu.</li>
<li>Przestań liczyć i po prostu czuj, jak ciało staje się cięższe.</li>
</ol>
[[legsup.jpg|Nogi w górze przy ścianie, poza odpoczynku przed snem]]
<h2>Jeśli sen nie przychodzi</h2>
<p>Nie walcz z tym. Utrzymuj oddech wolny i rozluźniony; sam odpoczynek jest pożyteczny. Jeśli problemy ze snem trwają tygodniami, porozmawiaj z lekarzem.</p>
""",
}

POSTS_PL["meditation-for-beginners-5-minutes"] = {
 "title": "Medytacja dla początkujących: jak zacząć w 5 minut",
 "desc": "Prosty przewodnik po początkach medytacji: jak siedzieć, na czym się skupić, jak długo ćwiczyć i co robić, gdy umysł wędruje.",
 "body": """
<p>Medytacja to po prostu trening uwagi. Nie musisz opróżniać umysłu ani siedzieć godzinę. Pięć minut dziennie to dobry początek, a umiejętność rośnie wraz z regularną praktyką.</p>
<h2>Jak zacząć</h2>
<ol>
<li><strong>Znajdź ciche miejsce</strong> i usiądź wygodnie na krześle lub poduszce z prostymi plecami.</li>
<li><strong>Ustaw minutnik</strong> na pięć minut, by nie patrzeć na zegar.</li>
<li><strong>Zamknij oczy</strong> lub zmiękcz spojrzenie.</li>
<li><strong>Podążaj za oddechem.</strong> Zauważaj powietrze wchodzące i wychodzące albo unoszenie się i opadanie brzucha.</li>
<li><strong>Gdy umysł wędruje,</strong> a będzie, spokojnie wróć do oddechu. To powracanie jest praktyką, a nie porażką.</li>
</ol>
[[halflotus.jpg|Pozycja siedząca do medytacji]]
<h2>Częste pytania</h2>
<ul>
<li><strong>Czy muszę siedzieć ze skrzyżowanymi nogami?</strong> Nie. Krzesło jest w porządku.</li>
<li><strong>Co, jeśli zasnę?</strong> Spróbuj innej pory dnia lub usiądź bardziej prosto.</li>
<li><strong>Kiedy coś poczuję?</strong> Niektórzy czują spokój od razu; u innych efekt pojawia się po tygodniach. Ćwicz bez oczekiwań.</li>
</ul>
<h2>Zbuduj nawyk</h2>
<ul>
<li>Wybierz stałą porę, na przykład po przebudzeniu.</li>
<li>Zacznij od pięciu minut i dodawaj minutę tygodniowo.</li>
<li>Skorzystaj z przewodnika z delikatnym dzwonkiem, jeśli cisza jest trudna.</li>
</ul>
""",
}
