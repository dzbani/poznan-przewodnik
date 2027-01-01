# -*- coding: utf-8 -*-
"""Angielska wersja przewodnika (strony pod /en/). Polskie dane w site_data.py pozostają jedynym
źródłem faktów; tu są tylko przetłumaczone teksty, kluczowane po slug atrakcji.

Zasady tłumaczenia:
- nazwy własne zostają po polsku, z krótkim wyjaśnieniem przy pierwszym użyciu;
- ceny „PLN 35”, ulgowy = „reduced”, rodzinny = „family”;
- godziny w formacie 24-godzinnym (9:00–16:00), daty „1 Mar–15 Nov”;
- brytyjska pisownia, krótkie zdania.

Po zmianie polskiej atrakcji uruchom: python src/check_en.py  (pokaże, które tłumaczenia są nieaktualne).
Po zaktualizowaniu tłumaczenia: python src/check_en.py --stamp <slug>
"""

# Kategorie: slug -> (nazwa, opis)
CATEGORIES_EN = {
    "zabytki": ("Sights and history", "A thousand years of history: from Mieszko I's stronghold to the emperor's castle."),
    "pomniki": ("Monuments and fountains", "From the Baroque fountain outside the town hall to Old Marych with his bicycle."),
    "koscioly": ("Churches", "From the Romanesque Hospitaller church to interwar rotundas."),
    "muzea": ("Museums", "Art, archaeology, the history of Greater Poland and croissants."),
    "przyroda": ("Parks and nature", "A lake, gardens and greenery within the city limits."),
    "rodzina": ("Family and active", "A zoo, a park railway, swimming pools and a ski slope all year round."),
    "wspolczesny": ("Contemporary Poznań", "Street art and an old brewery turned into an arts centre."),
    "wycieczki": ("Day trips", "Castles, palaces and the cradle of Poland within a day's reach."),
}

EN = {
    "stary-rynek": dict(
        see_also=["Christmas markets in Poznań: Betlejem and the fairgrounds market"],
        name="Old Market Square and Town Hall",
        img_alt="Colourful townhouses and the town hall on the Old Market Square in Poznań",
        short="The heart of the city since the 13th century. A Renaissance town hall and two goats butting heads at 12:00 and 15:00.",
        badge="Free",
        status="The museum in the Town Hall is closed to visitors because of conservation and renovation works. Reopening of all the spaces is planned for 2028. The date may change, so check the museum's current notice. The goats are shown daily at 12:00 and 15:00.",
        lead="Stary Rynek (Old Market Square) is the main square of Poznań's Old Town. In its middle stands the town hall, first mentioned in 1310.",
        sections=[
            ("About the place", [
                "The square was the centre of the chartered town, founded between the castle and the Warta river. Townhouses surround the open space, and a block of buildings fills its middle.",
                "The town hall was most probably built around the turn of the 13th and 14th centuries. In the mid-16th century, after a fire in the town, it was extended by the Italian architect Jan Baptysta Quadro from Lugano. The façade gained the form of a three-storey loggia, and on the east side an attic was added that resembles a town wall with three towers. On the north façade there is a plaque with the architect's name.",
                "The Great Hall on the first floor, also called the Hall of the Renaissance, is considered one of the most beautiful Renaissance interiors in Poland. One of the coffers of its ceiling shows the arms of Poznań, and there are also the arms of Poland and Lithuania. It is currently closed to visitors because of the renovation of the museum.",
            ]),
            ("What to see", [
                "The Poznań Goats on the town hall tower: every day at 12:00 and 15:00 they appear above the clock and butt heads. The first clock mechanism was installed in 1551, made by the clockmaker Bartłomiej from Gubin on commission from the town council. At noon a crowd gathers under the town hall, so it is worth coming a few minutes early.",
                "The bugle call (hejnał) is played live every day at noon, and the chime plays a tune every hour. The façade has reliefs of virtues (among them Patience, Prudence, Love, Justice, Faith, Hope, Fortitude, Temperance), and the attic has paintings of the Jagiellonian rulers.",
                "The pillory with the figure of the executioner, holding up a sword, a symbol of the right to impose the death penalty. It was made after 1535 from fines paid by servants who dressed too showily. The original is in the museum, and a replica stands in its place.",
                "The Bamberka: a well founded in 1915 by the Goldenring family, known for the wine trade. It commemorates the settlers from the area of Bamberg who came to Poznań at the beginning of the 18th century. The figure is by Joseph Wackerle.",
                "The little merchants' houses (Domki Budnicze) on the south side of the town hall, a relic of the former market stalls. Herrings, salt, ropes, torches and candles were traded here.",
                "The central block of buildings: besides the town hall, it holds the Weigh House, the neoclassical Guardhouse (now the Museum of the Greater Poland Uprising) and the little merchants' houses.",
                "Four fountains: Proserpina, Apollo, Neptune and Mars.",
            ]),
            ("The legend of the goats", [
                "During a feast in honour of the new clock, a young kitchen boy burned a roe deer's haunch. He stole two goats grazing in a meadow and ran up the tower, where the goats appeared on the ledge above the clock. This is a legend, not confirmed history, but this is how the townspeople tell it.",
            ]),
            ("Good to know", [
                "The Tourist Information Point is in the townhouse at Stary Rynek 59/60. You can get maps and buy the Poznań Tourist Card there.",
                "Within a few hundred metres are: the Rogal Museum of Poznań (Rogalowe Muzeum), the Poznań Parish Church, the Archaeological Museum and the Museum of the Greater Poland Uprising.",
            ]),
        ],
        hours=[("Square", "open 24 hours"), ("Poznań Goats", "daily at 12:00 and 15:00"), ("Museum in the Town Hall", "closed; reopening planned for 2028")],
        tickets=[("Square and goats", "free")],
    ),
    "ostrow-tumski": dict(
        name="Ostrów Tumski and the Archcathedral",
        img_alt="The twin-towered façade of the Archcathedral on Ostrów Tumski seen from above, among greenery and townhouses",
        short="The oldest cathedral in Poland. The remains of the first rulers' tombs and the Golden Chapel.",
        badge="Crypts and tower paid",
        status=None,
        lead="Ostrów Tumski (Cathedral Island) lies between the Warta and the Cybina rivers. In the 10th century it was the site of a stronghold of the first Piast rulers. A bishopric has existed here since 968, and the Archcathedral of St Peter and St Paul is the oldest cathedral in Poland.",
        sections=[
            ("About the place", [
                "Construction of the first cathedral church began here around 968. A Romanesque basilica stood here in 1039–1058, and the present building has Gothic forms from the 14th and 15th centuries. After the destruction of the Second World War it was partly rebuilt and its Gothic character was restored.",
                "In the cathedral's crypts survive the remains of tombs, most probably those of Mieszko I and Bolesław the Brave.",
            ]),
            ("What to see", [
                "The Golden Chapel (the Royal Chapel) in the Byzantine style, fitted out in 1835–1841 to a design by Franciszek Maria Lanci as the Royal Mausoleum of Poland's first rulers. It holds a bronze monument to the first rulers, made by Christian Rauch and installed in 1841.",
                "The cathedral crypts: fragments of the pre-Romanesque and Romanesque cathedrals, the remains of tombs, the remains of a 10th-century baptismal font, and in the second crypt a lapidary exhibition of stones found during the rebuilding of the cathedral after the Second World War.",
                "The viewing tower, open seasonally (in 2026 from 1 June).",
            ]),
            ("Good to know", [
                "The cathedral is a working church. It cannot be visited during Mass, services or concerts, and you are asked to dress modestly and keep quiet. Tour guides may not use loudspeakers or amplifiers.",
                "Across the Cybina, connected by a footbridge, stands the Gate of Poznań (Brama Poznania). It offers a combined ticket for visiting Ostrów Tumski.",
            ]),
        ],
        hours=[
            ("Sightseeing (1 Mar–15 Nov)", "weekdays 9:00–16:00"),
            ("Sightseeing (16 Nov–end of Feb)", "weekdays 9:00–16:00"),
            ("Crypts", "1 Mar–15 Nov: weekdays 9:00–16:00, Sundays 14:00–18:00 (if there is no additional service)"),
            ("Viewing tower", "from 1 Jun 2026; during the season (1 Mar–15 Nov) same as the crypts: weekdays 9:00–16:00, Sundays 14:00–18:00 (if there is no additional service)"),
            ("Crypts and tower after 15 Nov", "the archdiocese publishes hours only for 1 Mar–15 Nov; there are no sightseeing hours in winter"),
        ],
        tickets=[("Visiting the cathedral and crypts", "ticket bought on site at the tourist service point in the cathedral"), ("Crypts", "PLN 10, reduced PLN 8, family PLN 25"),
                 ("Viewing tower", "PLN 14, reduced PLN 12, family PLN 40")],
        see_also=["Viewpoints in Poznań: all towers and terraces (in Polish)"],
    ),
    "centrum-szyfrow-enigma": dict(
        name="Enigma Cipher Centre",
        img_alt="Inside the Enigma Cipher Centre exhibition: a chandelier of glowing letters and visitors at the interactive stations",
        short="How three mathematicians from Poznań broke the Enigma code. A multimedia exhibition with an audio guide.",
        badge="Closed Mon",
        status=None,
        lead="The Enigma Cipher Centre, opened in 2021, tells how three Polish mathematicians, Marian Rejewski, Henryk Zygalski and Jerzy Różycki, broke the ciphers of the German Enigma machine. It is run by the Poznań Heritage Centre.",
        sections=[
            ("What to see", [
                "A modern, multimedia exhibition about the breaking of Enigma, about the fate of the three mathematicians in exile, and about how their work changed the course of the war and influenced the development of digital technology.",
                "The exhibition also traces the history of ciphers from antiquity to the present day, and describes the secret cryptology course held in Poznań that the Polish mathematicians attended.",
            ]),
            ("How to visit", [
                "Tickets are for a specific time slot. Groups of up to 15 people enter every 15 minutes. The last entry is one hour before closing.",
                "Allow about 2 hours for your visit.",
                "In 2027 the Centre is also closed on 1 January, 27–29 March, 4 May, 6–10 September, 1 November, 24–26 December and 31 December. In 2026 there were quiet hours from 16:00 to 18:00 on the first Thursday of each month; the website has not yet published the schedule for 2027.",
                "An audio guide is included in the ticket price, in five languages. Versions are also available with Polish Sign Language interpretation, with audio description, and in Easy Read text.",
            ]),
        ],
        hours=[("Monday", "closed"), ("Tuesday–Friday", "9:00–18:00"), ("Saturday–Sunday", "10:00–19:00")],
        tickets=[("Standard", "PLN 35"), ("Reduced", "PLN 29"), ("Family", "PLN 75"), ("Children under 6", "free")],
    ),
    "rogalowe-muzeum": dict(
        name="St Martin's Croissant Museum",
        img_alt="St Martin's croissants and ingredients (almonds, raisins, candied peel) around a heart drawn in flour with the words ROGA-LOVE",
        short="A live show about the St Martin's croissant, just off the Old Market Square. Buy tickets in advance.",
        desc="St Martin's croissant show by the Old Market Square. In English Sat–Sun 14:00 (daily in July and August), PLN 47. Book ahead: shows often sell out.",
        badge="Book ahead",
        status=None,
        lead="The Croissant Museum (Rogalowe Muzeum Poznania) is an interactive show near the Old Market Square. Visitors learn the history of the rogal świętomarciński (St Martin's croissant) and see how it is made following the traditional recipe.",
        sections=[
            ("The shows", [
                "The croissant show lasts 55–60 minutes; the croissant-and-goats show lasts 65 minutes. In the croissant-and-goats show, besides everything in the standard show, you watch the Poznań goats (koziołki) from the museum windows (at 12:00 for the show starting at 11:00 and at 15:00 for the show starting at 14:00) and learn the history of their mechanism.",
                "Shows in English take place on Saturdays and Sundays at 14:00, and every day at 14:00 in July and August. Sometimes there is an extra show at 15:30, without the goats, at the same price. At least a basic knowledge of English is recommended.",
                "Shows often sell out, so it is best to buy a ticket in advance.",
            ]),
            ("What the show includes", [
                "The live shows are led by the Croissant Master with his assistant. The programme includes the legend of the croissants and the origin of the name, the recipe and ingredients of the St Martin's croissant, preparing croissants together with traditional tools, elements of the Poznań dialect, a multimedia presentation on the history of Poznań, journeyman certificates and a tasting of certified croissants (to take away).",
                "The show is interactive, combining a performance, a presentation, a talk and a workshop. At the start volunteers are chosen from the audience, who put on costumes and help with the successive activities. The show is for all age groups and works best for those over 3.",
            ]),
            ("Good to know", [
                "The museum is open 7 days a week, except on selected days (check the news on the museum's website). The schedule of hours does not mean that every time slot is available to individual visitors, because some shows are exclusive to groups.",
                "You can buy tickets online up to 30 minutes before the show (payment by bank transfer, Visa or Mastercard card, or BLIK) or at the museum's ticket desk about 20 minutes before the open shows, subject to availability. Buying online is recommended, because shows do sell out.",
                "A reduced ticket is available to people aged 3–25, people aged 65+, retirees, pensioners, people with disabilities and their carers, and holders of the Large Family Card and the Personal Poznań Card.",
            ]),
        ],
        address="Stary Rynek 41/2 (entrance from ul. Klasztorna 23), 61-772 Poznań",
        hours=[("Shows every day", "11:00 (with the goats), 12:30, 14:00 (with the goats), 15:30"),
               ("Extra show on Saturdays", "17:00"), ("In English", "Sat–Sun 14:00; daily in July and August")],
        tickets=[("Croissant show", "PLN 41, reduced PLN 37"), ("Croissant-and-goats show", "PLN 47, reduced PLN 43"), ("Show in English", "PLN 47, reduced ticket at the same price"),
                 ("Family ticket (2 adults and 2 children aged 3–18)", "PLN 37 per person for the croissant show, PLN 43 for the croissant-and-goats show"), ("Children under 3", "PLN 1")],
    ),
    "jezioro-maltanskie": dict(
        name="Lake Malta",
        img_alt="Lake Malta from the air: the regatta course with buoys and the shore with a footbridge",
        short="An artificial lake with a regatta course, with a ski slope, thermal baths, a railway and an ice rink next to it.",
        badge="Free",
        status=None,
        lead="Lake Malta (Jezioro Maltańskie) was created in 1952 by damming the waters of the Cybina. It covers 64 hectares, and its regatta course is 2,190 m long and 170–400 m wide. The name comes from the Knights of Malta, that is the Knights Hospitaller, who had their seat here.",
        sections=[
            ("What to see", [
                "The regatta course, where canoe and rowing regattas are held. In 1979 it was decided to modernise the lake, and in August 1990 the 23rd Canoe Sprint World Championships were held on it. The general designer of the reconstruction was the architect Klemens Mikuła.",
                "In the western part of the lake is the largest fountain in Poznań, funded to commemorate the 750th anniversary of the city's founding.",
                "Along the northern shore of the lake runs the Maltanka narrow-gauge park railway, whose terminus, Zwierzyniec, is near the entrance to the New Zoo. On the southern shore, on Freedom Mound (Kopiec Wolności), are a year-round ski slope and a summer toboggan run, and at its foot a golf practice area and a minigolf course. There is also a bathing area by the lake, and nearby the Malta Thermal Baths, which use underground hot springs.",
            ]),
            ("Good to know", [
                "In summer, performances of the Malta International Theatre Festival take place by the lake, and in winter an ice rink operates on the western shore.",
            ]),
        ],
        hours=[("Area around the lake", "open 24 hours")],
        tickets=[("Admission", "free")],
        see_also=["Malta Ice Rink: the seasonal rink", "Malta Ski: slope, summer toboggan run, roller coaster",
                  "Malta Thermal Baths", "Maltanka Park Railway"],
    ),
}


from data_en_batch2 import EN_BATCH2  # noqa: E402  (partia 2, 14.10.2026)
EN.update(EN_BATCH2)

from data_en_batch3 import EN_BATCH3  # noqa: E402  (partia 3, 15.10.2026)
EN.update(EN_BATCH3)

from data_en_batch4 import EN_BATCH4  # noqa: E402  (partia 4, 15.10.2026)
EN.update(EN_BATCH4)

from data_en_batch5 import EN_BATCH5  # noqa: E402  (partia 5, 14.10.2026)
EN.update(EN_BATCH5)


from data_en_batch6 import EN_BATCH6  # noqa: E402  (partia 6, 14.10.2026)
EN.update(EN_BATCH6)


from data_en_batch7 import EN_BATCH7  # noqa: E402  (partia 7, 14.10.2026)
EN.update(EN_BATCH7)


from data_en_batch8 import EN_BATCH8  # noqa: E402  (partia 8, 14.10.2026)
EN.update(EN_BATCH8)


from data_en_batch9 import EN_BATCH9  # noqa: E402  (partia 9, 14.10.2026)
EN.update(EN_BATCH9)


from data_en_batch10 import EN_BATCH10  # noqa: E402  (partia 10, 14.10.2026)
EN.update(EN_BATCH10)


from data_en_batch11 import EN_BATCH11  # noqa: E402  (partia 11, 14.10.2026)
EN.update(EN_BATCH11)


from data_en_batch12 import EN_BATCH12  # noqa: E402  (partia 12, 14.10.2026)
EN.update(EN_BATCH12)


from data_en_batch13 import EN_BATCH13  # noqa: E402  (partia 13, 14.10.2026; ostatnia)
EN.update(EN_BATCH13)


from data_en_batch14 import EN_BATCH14  # noqa: E402  (partia 14, 19.10.2026: Lodowisko Malta)
EN.update(EN_BATCH14)
