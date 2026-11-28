# Польська версія, порція 2: хаби «Siła» і «Trening w domu» та їхні 8 статей. Доповнює словники з blog_pl.py.
from blog_pl import HUB_PL, POSTS_PL

HUB_PL["strength"] = {
 "nav": "Siła",
 "title": "Trening siłowy: dziennik treningowy, progresja, 1RM, odpoczynek | Tonn",
 "desc": "Praktyczne porady do treningu na siłowni: prowadzenie dziennika treningowego, progresywne przeciążenie, szacowanie 1RM i odpoczynek między seriami.",
 "h1": "Trening siłowy: wszystkie porady",
 "intro": ["Stabilna siła bierze się z notowania tego, co robisz, i stopniowego zwiększania wymagań wobec mięśni. Te porady obejmują podstawy treningu na siłowni: jak prowadzić dziennik, jak progresować bez zastojów, jak oszacować maksymalny ciężar na jedno powtórzenie i jak długo odpoczywać.",
           "Technika zawsze jest przed ciężarem. Jeśli nie jesteś pewien jakiegoś ćwiczenia, zapytaj wykwalifikowanego trenera i używaj asekuracji lub zabezpieczeń przy ciężkich seriach."],
 "groups": ["Podstawy siłowni i postępy"],
 "app_h": "Dziennik siłowni w kieszeni",
 "app_p": "TonnPower jest w przygotowaniu. To dziennik siłowni offline, który zapisuje ciężar i powtórzenia każdej serii, uzupełnia poprzedni ciężar, ma timer odpoczynku z odliczaniem głosowym i pokazuje rekordy życiowe.",
}

HUB_PL["home-workouts"] = {
 "nav": "Trening w domu",
 "title": "Trening w domu: plany z masą ciała, deska i codzienne nawyki | Tonn",
 "desc": "Praktyczne porady do treningu w domu bez sprzętu: plan na 30 dni, pompki i przysiady, deska oraz budowanie codziennego nawyku ćwiczeń.",
 "h1": "Trening w domu: wszystkie porady",
 "intro": ["Nie potrzebujesz siłowni, żeby być sprawniejszym. Kilka ćwiczeń z masą ciała wykonywanych regularnie może zbudować siłę i wytrzymałość. Te porady dają plan na 30 dni, dzienne cele powtórzeń, deskę i sposób na zamienienie ćwiczeń w nawyk.",
           "Zacznij od małych kroków, dbaj o poprawną technikę i zwiększaj obciążenie stopniowo. Dni odpoczynku są częścią planu."],
 "groups": ["Zacznij trenować w domu", "Core i regularność"],
 "app_h": "Trening w domu z aplikacją",
 "app_p": "TonnFit i TonnAIM są w przygotowaniu. TonnFit obejmuje treningi z własną masą ciała i sprzętem z programami na 30 dni i trackerem; TonnAIM stworzono do codziennych ćwiczeń z przyciskiem „+5”, seriami dni i deskami.",
}

POSTS_PL["workout-diary-why-and-how"] = {
 "title": "Jak prowadzić dziennik treningowy i dlaczego się opłaca",
 "desc": "Dlaczego warto prowadzić dziennik treningowy, co zapisywać i jak go używać, by robić stałe postępy na siłowni.",
 "body": """
<p>Pamięć to kiepski trener. Bez notatek łatwo miesiącami powtarzać te same ciężary albo zapomnieć, co działało. Dziennik treningowy zamienia trening w mierzalny proces.</p>
<h2>Po co go prowadzić</h2>
<ul>
<li>Widzisz prawdziwe postępy, nawet gdy lustro jeszcze ich nie pokazuje.</li>
<li>Wiesz, co dziś podnosić, bo zeszły tydzień masz zapisany.</li>
<li>Ujawnia prawidłowości: które ćwiczenia stoją w miejscu i kiedy regenerujesz się najlepiej.</li>
<li>Utrzymuje regularność, bo każda sesja to mały rekord do pobicia.</li>
</ul>
<h2>Co zapisywać</h2>
<ul>
<li>Datę i ćwiczenia.</li>
<li>Ciężar i powtórzenia każdej serii.</li>
<li>Czas odpoczynku między seriami, jeśli go mierzysz.</li>
<li>Krótką notatkę o samopoczuciu: energia, sen, zakwasy.</li>
</ul>
[[p_bench.jpg|Wyciskanie sztangi na ławce, klasyczne ćwiczenie do notowania]]
<h2>Jak korzystać z notatek</h2>
<ol>
<li>Przed sesją spójrz na wyniki z ostatniego razu.</li>
<li>Staraj się je pobić o jedno powtórzenie lub niewielki wzrost ciężaru.</li>
<li>Co kilka tygodni przejrzyj dziennik i dostosuj plan.</li>
</ol>
<h2>Papier czy aplikacja?</h2>
<p>Działa jedno i drugie, jeśli używasz tego za każdym razem. Aplikacja oszczędza czas, bo potrafi uzupełnić ciężar z poprzedniej sesji i automatycznie pokazać wykresy.</p>
<p>Nasza aplikacja TonnPower, w przygotowaniu, to dziennik siłowni: zapisuje ciężar i powtórzenia każdej serii, uzupełnia poprzedni ciężar, ma timer odpoczynku z odliczaniem głosowym i pokazuje rekordy życiowe.</p>
""",
}

POSTS_PL["progressive-overload-explained"] = {
 "title": "Progresywne przeciążenie: jak stawać się silniejszym bez zastojów",
 "desc": "Czym jest progresywne przeciążenie, pięć praktycznych sposobów jego stosowania i jak uniknąć zastoju w treningu siłowym.",
 "body": """
<p>Ciało dostosowuje się do wymagań, jakie przed nim stawiasz. Jeśli podnosisz ten sam ciężar w tych samych powtórzeniach w nieskończoność, nie ma powodu się zmieniać. Progresywne przeciążenie oznacza po prostu stopniowe wymaganie od mięśni trochę więcej.</p>
<h2>Pięć sposobów progresji</h2>
<ol>
<li><strong>Dodaj ciężar.</strong> Niewielki przyrost, np. 1–2,5 kg przy ćwiczeniach na górne partie lub 2,5–5 kg przy dolnych, gdy potrafisz wykonać wszystkie zaplanowane powtórzenia z dobrą techniką.</li>
<li><strong>Dodaj powtórzenia.</strong> Zostań przy tym samym ciężarze i celuj w jedno powtórzenie więcej na serię.</li>
<li><strong>Dodaj serie.</strong> Jedna dodatkowa seria zwiększa objętość.</li>
<li><strong>Popraw technikę.</strong> Głębszy zakres ruchu lub wolniejsze tempo to pełnoprawna forma postępu.</li>
<li><strong>Skróć odpoczynek.</strong> Wykonanie tej samej pracy w krótszym czasie.</li>
</ol>
[[p_deadlift.jpg|Martwy ciąg, podstawowe ćwiczenie, w którym drobne przyrosty się sumują]]
<h2>Prosta zasada</h2>
<p>Wybierz zakres powtórzeń, na przykład 3 serie po 8–12. Gdy osiągniesz 12 powtórzeń w każdej serii z dobrą techniką, zwiększ ciężar i wróć w okolice 8.</p>
<h2>Gdy postępy stają</h2>
<ul>
<li>Sprawdź sen, białko i ogólną ilość jedzenia.</li>
<li>Co 6–8 tygodni zrób łatwiejszy tydzień (deload).</li>
<li>Zmieniaj jedną zmienną naraz.</li>
<li>Upewnij się, że naprawdę zapisujesz liczby.</li>
</ul>
<h2>Bezpieczeństwo</h2>
<p>Nigdy nie poświęcaj techniki dla ciężaru i zapytaj wykwalifikowanego trenera, jeśli nie jesteś pewien ćwiczenia. Aplikacja TonnPower, w przygotowaniu, zapamięta twoje ciężary i powtórzenia, byś zawsze wiedział, co pobić następnym razem.</p>
""",
}

POSTS_PL["one-rep-max-1rm-calculate"] = {
 "title": "Czym jest 1RM i jak bezpiecznie je oszacować",
 "desc": "Czym jest maksymalny ciężar na jedno powtórzenie (1RM), jak go oszacować wzorem Epleya i jak wykorzystać do planowania treningu.",
 "body": """
<p>Maksymalny ciężar na jedno powtórzenie, czyli 1RM, to najcięższy ciężar, jaki możesz podnieść raz z dobrą techniką. To przydatny punkt odniesienia do planowania ciężarów treningowych, ale bezpośrednie testowanie jest obciążające dla organizmu i ryzykowne bez asekuranta.</p>
<h2>Zamiast tego oszacuj</h2>
<p>1RM możesz oszacować na podstawie lżejszej serii wykonanej blisko upadku mięśniowego, używając wzoru Epleya:</p>
<p><strong>1RM ≈ ciężar × (1 + powtórzenia ÷ 30)</strong></p>
<p>Przykład: podnosisz 60 kg na 8 powtórzeń. 60 × (1 + 8 ÷ 30) ≈ 76 kg. Traktuj wynik jako przybliżone oszacowanie, bo wzór jest mniej dokładny powyżej około 10 powtórzeń.</p>
[[p_squat.jpg|Przysiad ze sztangą, ćwiczenie często śledzone przez szacowane 1RM]]
<h2>Jak z tego korzystać</h2>
<ul>
<li><strong>Siła:</strong> trenuj w przybliżeniu na 80–90% 1RM przy niewielkiej liczbie powtórzeń.</li>
<li><strong>Przyrost mięśni:</strong> około 65–80% przy umiarkowanej liczbie powtórzeń (6–12).</li>
<li><strong>Wytrzymałość:</strong> lżejsze obciążenia z większą liczbą powtórzeń.</li>
</ul>
<p>Te zakresy to ogólne wytyczne, a reakcja organizmu bywa różna.</p>
<h2>Bezpieczeństwo</h2>
<ul>
<li>Dokładnie się rozgrzej.</li>
<li>Używaj asekuranta lub zabezpieczeń przy ciężkich przysiadach i wyciskaniu na ławce.</li>
<li>Nie testuj prawdziwego maksimum, gdy jesteś zmęczony lub sam.</li>
</ul>
<h2>Śledź w czasie</h2>
<p>Liczba liczy się mniej niż jej trend. Jeśli twoje szacowane 1RM rośnie w ciągu tygodni, program działa. Aplikacja TonnPower, w przygotowaniu, pokazuje szacowane 1RM według wzoru Epleya obok twoich rekordów życiowych.</p>
""",
}

POSTS_PL["how-long-rest-between-sets"] = {
 "title": "Jak długo odpoczywać między seriami?",
 "desc": "Jak długo odpoczywać między seriami w zależności od celu: siła, przyrost mięśni lub wytrzymałość, z praktycznymi wskazówkami.",
 "body": """
<p>Odpoczynek między seriami wpływa na to, ile podniesiesz w następnej serii. Odpoczywasz za krótko i wyniki spadają; za długo i trening się wlecze. Właściwy czas zależy od celu i ćwiczenia.</p>
<h2>Ogólne wytyczne</h2>
<ul>
<li><strong>Siła (ciężko, 1–5 powtórzeń):</strong> 2–5 minut, aby znów móc podnieść ciężko.</li>
<li><strong>Przyrost mięśni (6–12 powtórzeń):</strong> 1–3 minuty. Dłużej przy dużych ćwiczeniach wielostawowych, takich jak przysiady, krócej przy izolowanych, jak uginanie ramion.</li>
<li><strong>Wytrzymałość (15+ powtórzeń):</strong> 30–90 sekund.</li>
</ul>
[[p_row.jpg|Wiosłowanie sztangą w opadzie, ćwiczenie wielostawowe, które zwykle wymaga dłuższego odpoczynku]]
<h2>Czynniki, które zmieniają odpowiedź</h2>
<ul>
<li><strong>Rozmiar ćwiczenia:</strong> ćwiczenia wielostawowe męczą bardziej niż jednostawowe.</li>
<li><strong>Poziom sprawności:</strong> początkujący często regenerują się szybciej, bo podnoszą mniej.</li>
<li><strong>Dostępny czas:</strong> możesz użyć superserii, by zaoszczędzić czas.</li>
</ul>
<h2>Użyj timera</h2>
<p>Łatwo przeglądać telefon i pozwolić, by minutowy odpoczynek zamienił się w pięć. Timer utrzymuje stały odpoczynek, dzięki czemu możesz porównywać sesje. Gdy timer się skończy, zacznij następną serię.</p>
<h2>Sygnały, że potrzebujesz więcej odpoczynku</h2>
<ul>
<li>Liczba powtórzeń gwałtownie spada między seriami.</li>
<li>Technika się załamuje.</li>
<li>Gdy zaczyna się następna seria, wciąż ciężko oddychasz.</li>
</ul>
<p>Aplikacja TonnPower, w przygotowaniu, ma timer odpoczynku z odliczaniem głosowym, więc możesz nie patrzeć na telefon.</p>
""",
}

POSTS_PL["home-workout-no-equipment-30-days"] = {
 "title": "Trening w domu bez sprzętu: plan na 30 dni",
 "desc": "Prosty 30-dniowy plan treningu z masą ciała, który zrobisz w domu bez sprzętu: ćwiczenia, struktura tygodnia i wskazówki dla regularności.",
 "body": """
<p>Nie potrzebujesz siłowni, żeby być sprawniejszym. Kilka ćwiczeń z masą ciała wykonywanych regularnie może zbudować siłę i wytrzymałość. Oto prosty plan na 30 dni.</p>
<h2>Podstawowe ćwiczenia</h2>
<p><strong>Przysiady</strong> na nogi i pośladki.</p>
[[m_squat.jpg|Przysiady]]
<p><strong>Pompki</strong> na klatkę piersiową, barki i ramiona. W razie potrzeby rób je na kolanach.</p>
[[m_pushup.jpg|Pompki]]
<p><strong>Wykroki</strong> na równowagę i siłę nóg.</p>
[[m_lunge.jpg|Wykroki naprzemienne]]
<p><strong>Mostek biodrowy</strong> na tył bioder i core.</p>
[[m_glute.jpg|Mostek biodrowy]]
<h2>Struktura tygodnia</h2>
<ul>
<li><strong>Dni 1, 3, 5:</strong> trening (20–30 minut). Obwód z czterech ćwiczeń plus deska.</li>
<li><strong>Dni 2, 4:</strong> spacer lub rozciąganie.</li>
<li><strong>Dni 6–7:</strong> odpoczynek lub łatwa aktywność, którą lubisz.</li>
</ul>
<h2>Progresja przez 30 dni</h2>
<ul>
<li><strong>Tydzień 1:</strong> 2 rundy po 8–10 powtórzeń każdego ćwiczenia.</li>
<li><strong>Tydzień 2:</strong> 3 rundy tego samego.</li>
<li><strong>Tydzień 3:</strong> dodaj 2–3 powtórzenia lub zwolnij tempo.</li>
<li><strong>Tydzień 4:</strong> użyj trudniejszych wariantów, takich jak głębszy przysiad lub pełne pompki.</li>
</ul>
<h2>Wskazówki</h2>
<ul>
<li>Rozgrzewaj się 3–5 minut i wyciszaj rozciąganiem.</li>
<li>Stawiaj poprawną technikę ponad tempo.</li>
<li>Używaj timera lub aplikacji, która śledzi treningi.</li>
</ul>
<p>Nasza aplikacja TonnFit, w przygotowaniu, obejmuje treningi z masą ciała i sprzętem z programami na 30 dni i trackerem.</p>
""",
}

POSTS_PL["how-many-push-ups-and-squats-per-day"] = {
 "title": "Ile pompek i przysiadów dziennie powinien robić początkujący?",
 "desc": "Ile pompek i przysiadów dziennie powinien robić początkujący, jak zacząć, bezpiecznie progresować i kiedy odpoczywać.",
 "body": """
<p>Nie ma uniwersalnej liczby, bo właściwa ilość zależy od twojej sprawności i regeneracji. Liczy się to, by zacząć od poziomu, który możesz powtarzać z dobrą techniką, i zwiększać go stopniowo.</p>
<h2>Znajdź punkt startowy</h2>
<p>Wykonaj jedną serię każdego ćwiczenia do bliskiego zmęczenia z dobrą techniką. Weź około połowy tej liczby jako dzienną sumę, podzieloną na kilka krótkich serii.</p>
<ul>
<li>Jeśli zrobisz 10 pompek, zacznij od 5 na serię, kilka razy dziennie.</li>
<li>Jeśli zrobisz 20 przysiadów, zacznij od 10 na serię.</li>
</ul>
[[m_pushup.jpg|Pompki]]
<h2>Plan dla początkującego</h2>
<ul>
<li><strong>Tygodnie 1–2:</strong> łącznie 20–30 powtórzeń każdego ćwiczenia dziennie.</li>
<li><strong>Tygodnie 3–4:</strong> łącznie 40–60 powtórzeń.</li>
<li><strong>Później:</strong> zwiększaj o około 10% tygodniowo, dopóki technika pozostaje czysta.</li>
</ul>
[[m_squat.jpg|Przysiady]]
<h2>Jak ułatwić lub utrudnić</h2>
<ul>
<li><strong>Łatwiej:</strong> pompki na kolanach, pompki z rękami na ławce, przysiady do krzesła.</li>
<li><strong>Trudniej:</strong> wolniejsze tempo, pompki szerokim lub wąskim chwytem, przysiady z wyskokiem.</li>
</ul>
<h2>Odpoczynek i regeneracja</h2>
<p>Codzienna praktyka jest możliwa, jeśli objętość jest niska. Jeśli czujesz zakwasy lub zmęczenie, zrób dzień odpoczynku lub lżejszy dzień. Ból stawów to sygnał, by przerwać.</p>
<p>Aplikacja TonnAIM, w przygotowaniu, pozwala dodawać powtórzenia jednym dotknięciem i patrzeć, jak dzienny cel zmienia kolor z czerwonego na pomarańczowy i zielony.</p>
""",
}

POSTS_PL["plank-technique-and-progression"] = {
 "title": "Deska: poprawna technika i plan od 20 sekund do 2 minut",
 "desc": "Jak poprawnie wykonać deskę, typowe błędy i 4-tygodniowy plan progresji od 20 sekund do 2 minut.",
 "body": """
<p>Deska trenuje jednocześnie core, barki i pośladki. Wykonana poprawnie jest bezpieczna i skuteczna; wykonana źle tylko obciąża dolny odcinek pleców. Jakość liczy się bardziej niż czas.</p>
<h2>Poprawna technika</h2>
<ol>
<li>Połóż przedramiona na podłodze z łokciami pod barkami.</li>
<li>Wyciągnij nogi do tyłu, opierając się na palcach stóp.</li>
<li>Utrzymuj prostą linię od głowy do pięt.</li>
<li>Napnij pośladki i delikatnie wciągnij brzuch.</li>
<li>Patrz w podłogę i oddychaj równo.</li>
</ol>
[[m_plank.jpg|Deska na przedramionach]]
<h2>Typowe błędy</h2>
<ul>
<li><strong>Opadające biodra,</strong> które obciążają dolny odcinek pleców.</li>
<li><strong>Zbyt wysoko uniesione biodra,</strong> przez co deska zamienia się w rozciąganie.</li>
<li><strong>Wstrzymywanie oddechu.</strong></li>
<li><strong>Gonienie za czasem kosztem techniki.</strong> Zakończ serię, gdy technika się załamie.</li>
</ul>
<h2>Plan na 4 tygodnie</h2>
<ul>
<li><strong>Tydzień 1:</strong> 3 × 20–30 sekund, 4 dni w tygodniu.</li>
<li><strong>Tydzień 2:</strong> 3 × 30–45 sekund.</li>
<li><strong>Tydzień 3:</strong> 3 × 45–60 sekund.</li>
<li><strong>Tydzień 4:</strong> 2–3 × 60–90 sekund; dobrym celem jest 2-minutowe utrzymanie.</li>
</ul>
<p>Jeśli to zbyt trudne, zacznij na kolanach.</p>
<h2>Warianty</h2>
<p>Deska boczna angażuje mięśnie skośne i stabilizatory.</p>
[[m_sideplank.jpg|Deska boczna z uniesioną ręką]]
<p>Aplikacja TonnAIM, w przygotowaniu, ma tryb deski ze stoperem i rekordami lub z odliczaniem na stały czas.</p>
""",
}

POSTS_PL["build-a-daily-exercise-habit"] = {
 "title": "Jak zbudować trwały codzienny nawyk ćwiczeń",
 "desc": "Praktyczne kroki do zbudowania codziennego nawyku ćwiczeń: zacznij od małych, używaj wskazówek, śledź serie i planuj dni odpoczynku bez utraty motywacji.",
 "body": """
<p>Większość ludzi nie zawodzi w ćwiczeniach z braku silnej woli, lecz dlatego, że plan jest zbyt duży. Nawyk się utrwala, gdy jest mały, konkretny i łatwy do powtarzania.</p>
<h2>Pięć zasad</h2>
<ol>
<li><strong>Zacznij od drobiazgu.</strong> Pięć minut dziennie jest lepsze niż godzina, którą porzucisz po tygodniu.</li>
<li><strong>Powiąż to ze wskazówką.</strong> Rób to zaraz po czymś, co już robisz codziennie, na przykład po umyciu zębów.</li>
<li><strong>Uczyń to oczywistym.</strong> Zostaw buty lub matę tam, gdzie je widzisz.</li>
<li><strong>Śledź to.</strong> Widoczna seria motywuje, więc zaznaczaj każdy ukończony dzień.</li>
<li><strong>Nigdy nie opuszczaj dwa razy.</strong> Jeden pominięty dzień jest w porządku; dwa z rzędu zaczynają nowy nawyk pomijania.</li>
</ol>
[[m_burpee.jpg|Burpees, krótkie ćwiczenie o wysokiej intensywności]]
<h2>Przykład: 10-minutowy zestaw dzienny</h2>
<ul>
<li>10 przysiadów</li>
<li>10 pompek (lub pompek na kolanach)</li>
<li>20-sekundowa deska</li>
</ul>
<p>Powtórz dwie lub trzy rundy.</p>
<h2>Zaplanuj dni odpoczynku</h2>
<p>Odpoczynek jest częścią treningu. Z góry zdecyduj, które dni są dniami odpoczynku, i traktuj je jako część planu, by nie przerywały twojej serii.</p>
<h2>Gdy motywacja spada</h2>
<ul>
<li>Zrób najmniejszą wersję, nawet minutę.</li>
<li>Przypomnij sobie, dlaczego zacząłeś.</li>
<li>Zmieniaj ćwiczenia, by było ciekawie.</li>
</ul>
<p>Aplikacja TonnAIM, w przygotowaniu, jest zbudowana właśnie na tym pomyśle: codzienne ćwiczenia z przyciskiem „+5”, serie dni, rangi i do dwóch dni odpoczynku w tygodniu, które nie przerywają serii.</p>
""",
}
