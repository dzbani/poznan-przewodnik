# -*- coding: utf-8 -*-
"""Strona „Jarmarki świąteczne w Poznaniu” (jarmark-swiateczny.html) i jej wersja angielska
(en/christmas-markets.html). Dane ze stron organizatorów i poznan.pl, sprawdzone MARKETS_CHECKED.
Po zmianie polskiej części: zaktualizuj EN i uruchom python src/check_en.py --stamp-markets"""

MARKETS_CHECKED = "07.12.2026"

# Każdy jarmark: (id, nazwa, slug karty miejsca albo None, terminy, godziny, adres/dojazd)
PL = dict(
    title="Jarmark świąteczny Poznań 2026 – terminy, godziny, atrakcje",
    desc="Jarmarki bożonarodzeniowe w Poznaniu 2026/27: Betlejem Poznańskie na Placu Wolności i Starym Rynku (do 6 stycznia). Jarmark na Targach zakończył się 20 grudnia. Godziny, atrakcje, ceny.",
    h1="Jarmarki świąteczne w Poznaniu 2026/27",
    lead="W Poznaniu działają dwa duże jarmarki bożonarodzeniowe: Betlejem Poznańskie w ścisłym centrum, na Placu Wolności i Starym Rynku (do 6 stycznia 2027), oraz Jarmark Świąteczny na Targach, przy dworcu Poznań Główny (zakończył się 20 grudnia 2026).",
    summary_h="W skrócie",
    summary=[
        ("Plac Wolności (Betlejem Poznańskie)", "20 listopada 2026 – 6 stycznia 2027", "Stoiska czynne od 11:00 do 21:00, w piątki i soboty do 22:00 (według poznan.pl).", "plac-wolnosci"),
        ("Stary Rynek (Betlejem Poznańskie)", "21 listopada 2026 – 6 stycznia 2027", "Stoiska czynne od 11:00 do 21:00, w piątki i soboty do 22:00 (według poznan.pl).", "stary-rynek"),
        ("Międzynarodowe Targi Poznańskie (Jarmark Świąteczny na Targach)", "14 listopada – 20 grudnia 2026 (zakończony)", "Wt–czw 15:00–21:00, pt–sob 11:00–22:00, nd 11:00–21:00, w poniedziałki nieczynne.", None),
    ],
    entry_note="Strony organizatorów nie podają biletu wstępu na teren jarmarków. Płatne są poszczególne atrakcje, np. karuzele i koło widokowe.",
    sections=[
        ("betlejem", "Betlejem Poznańskie: Plac Wolności i Stary Rynek", [
            "Jarmark w centrum organizują Miasto Poznań, Międzynarodowe Targi Poznańskie i Anna Dorna Events.",
            "Na stoiskach są ozdoby świąteczne, rękodzieło i jedzenie. Poznańskie Centrum Informacji Turystycznej wśród atrakcji Betlejem wymienia karuzelę, Młyńskie Koło Marzeń z widokiem na miasto, lodowisko, grzane wino i gorące kakao.",
        ]),
        ("program", "Program Betlejem do 6 stycznia (wybór)", [
            "11–13 grudnia: Poznań Ice Festival na Starym Rynku, czyli konkursy rzeźby w lodzie. W niedzielę 13 grudnia konkurs główny (9:00–17:00, wyniki o 18:00) i warsztaty lodowe dla dzieci (12:00–15:00).",
            "Środy 9, 16 i 23 grudnia: rodzinne środy z warsztatami (17:00–19:00) i spektaklami dla dzieci o 17:00.",
            "Czwartki 10 i 17 grudnia, 17:00–21:00: Christmas Silent Disco on Ice.",
            "21 grudnia (poniedziałek), 14:00–21:00: Poznański Konkurs Kolęd.",
            "30 grudnia, 17:00: pre-sylwester dla dzieci.",
            "1 stycznia, 19:00: noworoczny fire show.",
            "Organizator nie przypisuje każdego wydarzenia do konkretnego placu. Pełny program jest na betlejempoznanskie.pl.",
        ]),
        ("targi", "Jarmark Świąteczny na Targach (MTP)", [
            "Jarmark na terenie Międzynarodowych Targów Poznańskich, ul. Głogowska 10, kilka minut pieszo od dworca Poznań Główny. Organizuje go Grupa MTP. Edycja 2026 zakończyła się 20 grudnia; poniżej zostawiamy jej opis jako punkt odniesienia. Obok jest parking PWK (ul. Głogowska 12, 650 miejsc na trzech poziomach).",
            "Atrakcje i ceny według organizatora (cennik może się zmienić): Młyńskie Koło o wysokości 50 m (30 zł, dzieci do 6 lat 25 zł), Booster Maxxx o wysokości 55 m (60 zł), karuzele Choinka i Reniferki (25 zł od osoby), Pociąg z Mikołajem (25 zł), autodrom (30 zł za samochód) i 16-metrowa choinka.",
            "Na scenie: w środy 9 i 16 grudnia Silent Disco (19:00–21:00), w czwartki 10 i 17 grudnia karaoke (18:30–20:30), w piątki 11 i 18 grudnia DJ set (18:30), a w weekendy 12–13 i 19–20 grudnia koncerty i pokazy (od 13:00).",
        ]),
        ("dalej", "Po jarmarku", [
            "Oba place Betlejem leżą kilka minut pieszo od siebie. Przy Starym Rynku zobaczysz koziołki na wieży ratusza (codziennie o 12:00 i 15:00).",
        ]),
    ],
    next_edition="Kolejna edycja Betlejem na Starym Rynku, według warunków konkursu Estrady Poznańskiej, ma trwać od 19 listopada 2027 do 6 stycznia 2028.",
    checked_label="Sprawdzono {d} na stronach organizatorów. Program i ceny mogą się zmienić, przed wizytą potwierdź je u organizatora.",
    see_label="Zobacz też",
    see=[("Kalendarz wydarzeń w Poznaniu", "kalendarz.html"),
         ("Plac Wolności", "atrakcje/plac-wolnosci.html"),
         ("Stary Rynek i Ratusz", "atrakcje/stary-rynek.html"),
         ("Lodowisko Malta", "atrakcje/lodowisko-malta.html")],
    sources_label="Źródła informacji",
    card_link="Godziny, dojazd i opis miejsca",
    faq=[
        ("Do kiedy trwa jarmark świąteczny w Poznaniu w 2026 roku?",
         "Betlejem Poznańskie trwa na Placu Wolności od 20 listopada 2026 do 6 stycznia 2027, a na Starym Rynku od 21 listopada 2026 do 6 stycznia 2027. Jarmark Świąteczny na Targach trwał od 14 listopada do 20 grudnia 2026 i już się zakończył."),
        ("Czy wstęp na jarmarki w Poznaniu jest płatny?",
         "Strony organizatorów nie podają biletu wstępu na teren jarmarków. Płatne są poszczególne atrakcje, np. karuzele i koło widokowe."),
        ("W jakich godzinach działa Jarmark Świąteczny na Targach?",
         "We wtorki, środy i czwartki od 15:00 do 21:00, w piątki i soboty od 11:00 do 22:00, w niedziele od 11:00 do 21:00. W poniedziałki jarmark jest nieczynny."),
        ("Gdzie jest Jarmark Świąteczny na Targach?",
         "Na terenie Międzynarodowych Targów Poznańskich przy ul. Głogowskiej 10, kilka minut pieszo od dworca Poznań Główny. Obok jest parking PWK na 650 miejsc."),
    ],
)

SOURCES = [
    ("Betlejem Poznańskie (organizator): terminy i program 2026/27", "https://betlejempoznanskie.pl/"),
    ("poznan.pl: Betlejem Poznańskie na Placu Wolności i Starym Rynku (godziny stoisk)", "https://www.poznan.pl/mim/info/news/betlejem-poznanskie-na-placu-wolnosci-i-starym-rynku,290840.html"),
    ("Jarmark Świąteczny na Targach (organizator)", "https://jarmark.poznan.pl/pl/"),
    ("Jarmark na Targach: atrakcje i ceny", "https://jarmark.poznan.pl/pl/o-jarmarku/informacje-o-jarmarku/atrakcje-na-jarmarku/"),
    ("Jarmark na Targach: kalendarium wydarzeń", "https://jarmark.poznan.pl/pl/o-jarmarku/informacje-o-jarmarku/kalendarium-wydarzen/"),
    ("Jarmark na Targach: co, gdzie, kiedy (godziny, parking)", "https://jarmark.poznan.pl/pl/o-jarmarku/informacje-o-jarmarku/co-gdzie-kiedy/"),
    ("Estrada Poznańska: warunki konkursu na Betlejem 2026–2029 (terminy edycji)", "https://www.estrada.poznan.pl/content/uploads/2026/06/warunki-konkursu-Betlejem-2026-2029.doc"),
]

EN = dict(
    title="Poznań Christmas markets 2026 – dates, opening hours, attractions",
    desc="Christmas markets in Poznań 2026/27: Betlejem Poznańskie on Plac Wolności and the Old Market Square (until 6 January). The market at the Poznań fairgrounds ended on 20 December. Hours, rides, prices.",
    h1="Christmas markets in Poznań 2026/27",
    lead="Poznań has two large Christmas markets: Betlejem Poznańskie (Poznań Bethlehem) right in the centre, on Plac Wolności and the Old Market Square (until 6 January 2027), and the Christmas Market at the Poznań International Fair, next to Poznań Główny station (ended on 20 December 2026).",
    summary_h="At a glance",
    summary=[
        ("Plac Wolności (Betlejem Poznańskie)", "20 November 2026 – 6 January 2027", "Stalls open 11:00–21:00, until 22:00 on Fridays and Saturdays (according to poznan.pl).", "plac-wolnosci"),
        ("Old Market Square (Betlejem Poznańskie)", "21 November 2026 – 6 January 2027", "Stalls open 11:00–21:00, until 22:00 on Fridays and Saturdays (according to poznan.pl).", "stary-rynek"),
        ("Poznań International Fair (Christmas Market at the fairgrounds)", "14 November – 20 December 2026 (ended)", "Tue–Thu 15:00–21:00, Fri–Sat 11:00–22:00, Sun 11:00–21:00, closed on Mondays.", None),
    ],
    entry_note="The organisers' websites do not mention an entrance ticket to the market grounds. Individual attractions, such as the carousels and the observation wheel, are paid.",
    sections=[
        ("betlejem", "Betlejem Poznańskie: Plac Wolności and the Old Market Square", [
            "The market in the centre is organised by the City of Poznań, the Poznań International Fair and Anna Dorna Events.",
            "The stalls sell Christmas decorations, crafts and food. The Poznań tourist information centre lists among the attractions a carousel, an observation wheel with a view of the city (Młyńskie Koło Marzeń), an ice rink, mulled wine and hot chocolate.",
        ]),
        ("program", "Betlejem programme until 6 January (selection)", [
            "11–13 December: Poznań Ice Festival on the Old Market Square, an ice sculpture competition. On Sunday 13 December the main competition (9:00–17:00, results at 18:00) and ice workshops for children (12:00–15:00).",
            "Wednesdays 9, 16 and 23 December: family Wednesdays with workshops (17:00–19:00) and children's shows at 17:00.",
            "Thursdays 10 and 17 December, 17:00–21:00: Christmas Silent Disco on Ice.",
            "21 December (Monday), 14:00–21:00: Poznań Carol Competition.",
            "30 December, 17:00: New Year's Eve party for children.",
            "1 January, 19:00: New Year fire show.",
            "The organiser does not assign every event to a specific square. The full programme is on betlejempoznanskie.pl (in Polish).",
        ]),
        ("targi", "Christmas Market at the Poznań International Fair (MTP)", [
            "The market is held on the grounds of the Poznań International Fair, ul. Głogowska 10, a few minutes' walk from Poznań Główny station. It is organised by the MTP Group. The 2026 edition ended on 20 December; the description below is kept for reference. Next to it is the PWK car park (ul. Głogowska 12, 650 spaces on three levels).",
            "Attractions and prices according to the organiser (prices may change): the 50-metre Młyńskie Koło observation wheel (30 zł, children up to 6 years 25 zł), the 55-metre Booster Maxxx (60 zł), the Choinka and Reniferki carousels (25 zł per person), the Santa train (25 zł), bumper cars (30 zł per car) and a 16-metre Christmas tree.",
            "On the stage: Silent Disco on Wednesdays 9 and 16 December (19:00–21:00), karaoke on Thursdays 10 and 17 December (18:30–20:30), a DJ set on Fridays 11 and 18 December (18:30), and concerts and shows on the weekends of 12–13 and 19–20 December (from 13:00).",
        ]),
        ("dalej", "After the market", [
            "The two Betlejem squares are a few minutes' walk apart. On the Old Market Square you can see the goats on the town hall tower (every day at 12:00 and 15:00).",
        ]),
    ],
    next_edition="According to the Estrada Poznańska tender terms, the next Betlejem edition on the Old Market Square is to run from 19 November 2027 to 6 January 2028.",
    checked_label="Checked {d} on the organisers' websites. The programme and prices may change, so please confirm them with the organiser before your visit.",
    see_label="See also",
    see=[("Events calendar", "calendar.html"),
         ("Plac Wolności", "attractions/plac-wolnosci.html"),
         ("Old Market Square and Town Hall", "attractions/stary-rynek.html"),
         ("Malta Ice Rink", "attractions/lodowisko-malta.html")],
    sources_label="Sources (in Polish)",
    card_link="Hours, directions and description",
    faq=[
        ("When do the Christmas markets in Poznań run in 2026?",
         "Betlejem Poznańskie runs on Plac Wolności from 20 November 2026 to 6 January 2027 and on the Old Market Square from 21 November 2026 to 6 January 2027. The Christmas Market at the Poznań International Fair ran from 14 November to 20 December 2026 and has ended."),
        ("Is there an entrance fee for the Christmas markets in Poznań?",
         "The organisers' websites do not mention an entrance ticket to the market grounds. Individual attractions, such as the carousels and the observation wheel, are paid."),
        ("What are the opening hours of the Christmas Market at the fairgrounds?",
         "Tuesday to Thursday 15:00–21:00, Friday and Saturday 11:00–22:00, Sunday 11:00–21:00. The market is closed on Mondays."),
        ("Where is the Christmas Market at the Poznań International Fair?",
         "On the grounds of the Poznań International Fair at ul. Głogowska 10, a few minutes' walk from Poznań Główny station. The PWK car park with 650 spaces is next to it."),
    ],
)
