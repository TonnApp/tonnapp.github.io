# Польська версія, порція 3: хаби «Rozciąganie», «Na dworze», «Oddychanie» та 5 статей, що лишилися. Доповнює словники з blog_pl.py.
from blog_pl import HUB_PL, POSTS_PL

HUB_PL["stretching"] = {
 "nav": "Rozciąganie",
 "title": "Rozciąganie i gibkość: szpagat, wyciszenie po treningu, rutyny | Tonn",
 "desc": "Praktyczne porady o rozciąganiu: poprawa gibkości w 30 dni, szpagat, rozciąganie po treningu, wyciszenie i troska o plecy.",
 "h1": "Rozciąganie i gibkość: wszystkie porady",
 "intro": ["Gibkość poprawia się dzięki regularnej, cierpliwej praktyce, a nie ekstremalnym rozciągnięciom. Te porady pokazują, jak się rozgrzać, które rozciągania są najważniejsze i jak często ćwiczyć, od prostego planu na 30 dni po szpagat podłużny i poprzeczny.",
           "Rozciągaj do lekkiego napięcia, nigdy do bólu, i oddychaj powoli. Ciepłe mięśnie rozciągają się dalej i z mniejszym ryzykiem, więc rozciągaj się po krótkiej rozgrzewce lub po treningu."],
 "groups": ["Gibkość i szpagat", "Wokół treningów i dla pleców"],
 "app_h": "Rozciągaj się z aplikacją",
 "app_p": "TonnYog to aplikacja do jogi offline na Androida: programy na 30 dni, zajęcia z głosem prowadzącym, poradnik póz z obrazkami i kreator własnych programów.",
}

HUB_PL["outdoor"] = {
 "nav": "Na dworze",
 "title": "Trening na dworze: drążek, kroki, bieganie dla początkujących | Tonn",
 "desc": "Praktyczne porady do treningu na świeżym powietrzu: drążek i poręcze, dzienna liczba kroków, bieganie interwałowe i rozgrzewka przed biegiem.",
 "h1": "Trening na dworze: wszystkie porady",
 "intro": ["Parki, podwórka i ulice to darmowa siłownia. Te porady pomogą ci zacząć na drążku i poręczach, wybrać dzienny cel kroków, budować bieganie interwałami i prawidłowo się rozgrzewać.",
           "Sprawdzaj sprzęt przed użyciem, noś odpowiednie buty i zwiększaj obciążenie stopniowo."],
 "groups": ["Drążek i masa ciała", "Chodzenie i bieganie"],
 "app_h": "Trening na dworze z aplikacją",
 "app_p": "TonnWorkout jest w przygotowaniu. Będzie zawierać programy na drążek i poręcze, rozgrzewki przed biegiem, dzienne cele kroków i dystansu oraz 14-dniowy wykres.",
}

HUB_PL["breathing"] = {
 "nav": "Oddychanie",
 "title": "Oddychanie i medytacja: techniki dla spokoju i snu | Tonn",
 "desc": "Praktyczne porady o ćwiczeniach oddechowych i medytacji: cztery proste techniki, prowadzące koło oddechu, 3-minutowy reset stresu, oddychanie przed snem i medytacja dla początkujących.",
 "h1": "Oddychanie i medytacja: wszystkie porady",
 "intro": ["Powolny, równy oddech sygnalizuje układowi nerwowemu, że jesteś bezpieczny, dlatego ćwiczenia oddechowe są popularne do relaksu, przed snem i w stresujących momentach. Te porady dają proste techniki, które możesz wypróbować w kilka minut, oraz łagodne wprowadzenie do medytacji.",
           "Nigdy się nie wysilaj: oddech powinien być łatwy i cichy. Jeśli ćwiczenie powoduje zawroty głowy lub dyskomfort, wróć do normalnego oddychania. Te praktyki wspierają relaks i nie są leczeniem."],
 "groups": ["Techniki oddechowe", "Medytacja"],
 "app_h": "Oddychanie i medytacja z aplikacją",
 "app_p": "TonnYog to aplikacja do jogi offline na Androida: programy na 30 dni, zajęcia z głosem prowadzącym, poradnik póz z obrazkami i kreator własnych programów.",
}

POSTS_PL["pull-up-bar-and-parallel-bars-for-beginners"] = {
 "title": "Drążek i poręcze dla początkujących: od czego zacząć",
 "desc": "Jak zacząć trening na drążku i poręczach: łatwiejsze warianty, pierwszy plan i typowe błędy, których warto unikać.",
 "body": """
<p>Drążki na dworze to jedna z najbardziej dostępnych form treningu siłowego. Nie musisz od pierwszego dnia robić pełnego podciągnięcia: są łatwiejsze kroki, które do niego prowadzą.</p>
<h2>Podciągnięcia: najpierw łatwiejsze opcje</h2>
<ul>
<li><strong>Zwis na drążku:</strong> zawisnąć na drążku na 10–30 sekund, by wzmocnić chwyt i barki.</li>
<li><strong>Podciągnięcia negatywne:</strong> wskocz do pozycji górnej i opuszczaj się powoli przez 3–5 sekund.</li>
<li><strong>Podciągnięcia z asystą:</strong> użyj gumy lub zostaw stopy na niskim podparciu.</li>
<li><strong>Wiosłowanie w podporze tyłem</strong> pod niskim drążkiem.</li>
</ul>
[[m_pullup.jpg|Podciągnięcia na drążku]]
<h2>Poręcze</h2>
<ul>
<li><strong>Utrzymanie w podporze:</strong> trzymaj ciało nad poręczami z prostymi rękami przez 10–20 sekund.</li>
<li><strong>Dipy negatywne:</strong> opuszczaj się powoli, a potem wejdź lub wskocz z powrotem.</li>
<li><strong>Dipy na ławce</strong> jako łatwiejszy krok.</li>
</ul>
[[p_dip.jpg|Dipy na poręczach]]
<h2>Pierwszy plan tygodniowy</h2>
<ul>
<li>Dwie lub trzy sesje w tygodniu z dniem odpoczynku pomiędzy.</li>
<li>3 serie po 3–5 powtórzeń negatywnych każdego ćwiczenia plus utrzymanie.</li>
<li>Dodawaj jedno powtórzenie tygodniowo, gdy poprzedni poziom wydaje się łatwy.</li>
</ul>
<h2>Bezpieczeństwo</h2>
<ul>
<li>Sprawdź, czy drążek jest stabilny, a podłoże suche.</li>
<li>Rozgrzej barki i nadgarstki.</li>
<li>Nie szarp ciałem; kontroluj ruch.</li>
</ul>
<p>Aplikacja TonnWorkout, w przygotowaniu, zawiera programy na drążek i poręcze do treningu na dworze.</p>
""",
}

POSTS_PL["how-many-steps-per-day"] = {
 "title": "Ile kroków dziennie potrzebujesz i jak je liczyć",
 "desc": "Ile kroków dziennie to dobry cel, jak stopniowo je zwiększać oraz jak śledzić kroki i dystans.",
 "body": """
<p>Chodzenie to najłatwiejsze ćwiczenie do wpasowania w dzień. Często cytowany cel to 10 000 kroków, ale to wygodna okrągła liczba, a nie reguła. Badania sugerują, że korzyści dla zdrowia zaczynają się znacznie poniżej tej wartości, a więcej kroków zwykle pomaga do pewnego momentu.</p>
<h2>Wybór celu</h2>
<ul>
<li><strong>Start z siedzącego trybu życia:</strong> zmierz swoją obecną średnią w ciągu tygodnia i dodaj 1000 kroków.</li>
<li><strong>Ogólne zdrowie:</strong> około 7000–10 000 kroków dziennie to rozsądny cel dla wielu dorosłych.</li>
<li><strong>Odchudzanie lub kondycja:</strong> wyższa liczba w połączeniu z ćwiczeniami i nawykami żywieniowymi.</li>
</ul>
<h2>Sposoby na dodanie kroków</h2>
<ul>
<li>Idź 10 minut po każdym posiłku.</li>
<li>Wysiądź przystanek wcześniej lub zaparkuj dalej.</li>
<li>Rozmawiaj przez telefon podczas spaceru.</li>
<li>Korzystaj ze schodów zamiast windy.</li>
</ul>
[[m_lunge.jpg|Wykroki budują siłę nóg, która wspiera dłuższe chodzenie]]
<h2>Śledź kroki i dystans</h2>
<p>Telefon lub zegarek liczy kroki; suma tygodniowa jest bardziej użyteczna niż pojedynczy dzień. Notuj też dystans, jeśli biegasz lub chodzisz po górach, i patrz na trend z 14 dni.</p>
<h2>Słuchaj swojego ciała</h2>
<p>Zwiększaj stopniowo, noś wygodne buty i odpocznij, jeśli czujesz ból stawów lub stóp. Jeśli masz chorobę, zapytaj lekarza o bezpieczny poziom.</p>
<p>Aplikacja TonnWorkout, w przygotowaniu, ma dzienne cele kroków i dystansu, ręczne wpisywanie dla dowolnego dnia i 14-dniowy wykres.</p>
""",
}

POSTS_PL["interval-running-for-beginners"] = {
 "title": "Bieganie interwałowe dla początkujących: twój pierwszy miesiąc",
 "desc": "Plan interwałów bieg–marsz dla początkujących na pierwsze cztery tygodnie: jak zacząć, jak progresować i jak unikać kontuzji.",
 "body": """
<p>Jeśli nigdy nie biegałeś lub nie biegałeś od dawna, naprzemienne bieganie i marsz to najbezpieczniejszy sposób na start. Buduje wytrzymałość bez przeciążania stawów i ścięgien.</p>
<h2>Zanim zaczniesz</h2>
<ul>
<li>Załóż dobrze dopasowane buty do biegania.</li>
<li>Wybierz płaską, miękką nawierzchnię, jeśli to możliwe.</li>
<li>Najpierw przez pięć minut idź szybkim krokiem.</li>
<li>Biegnij w tempie, przy którym nadal możesz mówić krótkimi zdaniami.</li>
</ul>
<h2>Plan na cztery tygodnie (trzy sesje w tygodniu)</h2>
<ul>
<li><strong>Tydzień 1:</strong> 1 minuta biegu, 2 minuty marszu, 8 razy.</li>
<li><strong>Tydzień 2:</strong> 2 minuty biegu, 2 minuty marszu, 6 razy.</li>
<li><strong>Tydzień 3:</strong> 3 minuty biegu, 2 minuty marszu, 5 razy.</li>
<li><strong>Tydzień 4:</strong> 5 minut biegu, 1–2 minuty marszu, 4 razy.</li>
</ul>
<p>W pozostałe dni odpoczywaj lub spaceruj. Jeśli tydzień wydaje się zbyt trudny, powtórz go, zanim przejdziesz dalej.</p>
[[m_jumpsquat.jpg|Przysiady z wyskokiem budują dynamiczną siłę nóg do biegania]]
<h2>Wspieraj bieganie</h2>
<ul>
<li>Wzmacniaj nogi i core dwa razy w tygodniu przysiadami, wykrokami i deskami.</li>
<li>Rozciągaj się po każdym biegu.</li>
<li>Zwiększaj łączny czas nie więcej niż o około 10% tygodniowo.</li>
</ul>
<h2>Sygnały ostrzegawcze</h2>
<p>Ostry ból, ból nasilający się w trakcie biegu lub trwający kilka dni to powody, by przerwać i odpocząć. Jeśli utrzymuje się, zasięgnij porady lekarza.</p>
<p>Aplikacja TonnWorkout, w przygotowaniu, zawiera szybkie programy do biegania interwałowego, rozgrzewkę przed biegiem i wyciszenie.</p>
""",
}

POSTS_PL["warm-up-before-running-and-cool-down"] = {
 "title": "Rozgrzewka przed bieganiem i wyciszenie po nim: prosta rutyna",
 "desc": "5-minutowa rozgrzewka przed bieganiem i 5-minutowe wyciszenie po nim: ćwiczenia, kolejność i dlaczego mają znaczenie.",
 "body": """
<p>Dobra rozgrzewka przygotowuje mięśnie, stawy i serce do wysiłku, a wyciszenie przywraca ciało do spoczynku i pomaga w gibkości. Razem zajmują około dziesięciu minut i mogą zmniejszyć ryzyko dyskomfortu.</p>
<h2>Rozgrzewka (5 minut)</h2>
<ol>
<li><strong>Szybki marsz (2 minuty),</strong> by stopniowo podnieść tętno.</li>
<li><strong>Wymachy nóg (po 10 na nogę)</strong> do przodu i na boki.</li>
<li><strong>Wykroki w marszu lub kroki wykrokowe (10–12),</strong> by otworzyć biodra.</li>
<li><strong>Krążenia kostek i bioder</strong> dla ruchomości stawów.</li>
<li><strong>Lekki trucht</strong> przez ostatnią minutę.</li>
</ol>
[[lunge.jpg|Niski wykrok, łagodne otwarcie bioder]]
<p>Długie statyczne rozciągania zostaw na po biegu. Przed nim wybieraj ruchy dynamiczne.</p>
<h2>Wyciszenie (5 minut)</h2>
<ol>
<li><strong>Wolny marsz (2–3 minuty),</strong> aż oddech się uspokoi.</li>
<li><strong>Rozciąganie łydek</strong> po 30 sekund na nogę.</li>
<li><strong>Rozciąganie czworogłowych</strong> po 30 sekund na nogę.</li>
<li><strong>Rozciąganie tylnych części ud i bioder</strong> po 30 sekund.</li>
</ol>
[[quadwall.jpg|Rozciąganie mięśnia czworogłowego w staniu przy ścianie]]
[[calfwall.jpg|Rozciąganie łydek przy ścianie]]
<h2>Typowe błędy</h2>
<ul>
<li>Start z pełną prędkością na zimnych mięśniach.</li>
<li>Nagłe zatrzymanie po ciężkim biegu i natychmiastowe usiadanie.</li>
<li>Pomijanie rutyny na krótkich biegach; wtedy najłatwiej ją wykonać.</li>
</ul>
<p>Aplikacja TonnWorkout, w przygotowaniu, oferuje gotowe programy rozgrzewki i wyciszenia przed i po biegu.</p>
""",
}

POSTS_PL["why-offline-fitness-apps-are-better"] = {
 "title": "Dlaczego aplikacje fitness offline są wygodniejsze",
 "desc": "Zalety aplikacji fitness offline: brak potrzeby internetu, lepsza prywatność, brak przerw oraz mniejsze zużycie danych i baterii.",
 "body": """
<p>Wiele aplikacji fitness wymaga stałego połączenia, konta i subskrypcji. Aplikacje offline przyjmują inne podejście: wszystko, czego potrzebujesz, jest na twoim urządzeniu. Oto dlaczego to wygodne.</p>
<h2>Zalety aplikacji offline</h2>
<ul>
<li><strong>Działają wszędzie.</strong> W domu, w parku, w samolocie lub w miejscu ze słabym zasięgiem.</li>
<li><strong>Bez przerw.</strong> Bez buforujących się filmów, nieudanego ładowania i reklam między ćwiczeniami w dobrze zaprojektowanej aplikacji.</li>
<li><strong>Prywatność.</strong> Twoje treningi i waga mogą zostać na telefonie, a nie na serwerze firmy.</li>
<li><strong>Oszczędność danych i baterii.</strong> Bez streamingu i ciągłej synchronizacji w tle.</li>
<li><strong>Brak bariery konta.</strong> Możesz zacząć od razu.</li>
</ul>
[[m_squat.jpg|Instrukcje ćwiczeń zapisane na urządzeniu]]
<h2>Na co zwracać uwagę</h2>
<ul>
<li>Wszystkie ćwiczenia i obrazki zawarte w aplikacji, a nie strumieniowane.</li>
<li>Instrukcje głosowe lub tekstowe działające bez internetu.</li>
<li>Lokalny tracker postępów z historią i wykresami.</li>
<li>Możliwość udostępniania lub tworzenia kopii zapasowej programów jako pliku.</li>
</ul>
<h2>Kompromisy</h2>
<p>Aplikacje offline zwykle nie oferują synchronizacji w chmurze ani kanałów społecznościowych. Jeśli zmieniasz telefon, sprawdź, jak działa kopia zapasowa.</p>
<h2>Podejście Tonn</h2>
<p>Wszystkie aplikacje Tonn są zbudowane tak, by działać offline: TonnYog jest już dostępny w Google Play, a TonnProSport, TonnPower, TonnFit, TonnWorkout, TonnAIM i TonnCalis są w przygotowaniu.</p>
""",
}
