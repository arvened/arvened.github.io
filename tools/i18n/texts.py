# Texts for tools/i18n/build.py. Edit here, then run the build. {BRANDS} and {SAMPLE} become localized links.
LANGS = ['en', 'de', 'fr', 'es', 'it', 'pl']

MAIL = 'mailto:partners@eupriceindex.com?subject=Free%20brand%20report'

T = {
 'en': dict(nav_menu='Menu', nav_plans='Plans &amp; prices', nav_brands='For brands', nav_sample='Sample report', nav_choc='Chocolate', nav_coffee='Coffee', nav_pet='Pet food', nav_beauty='Beauty', nav_check='Check your brand', nav_method='Method',
            nav_partners='Partners', foot_method='Method &amp; editorial policy', foot_bot='Our crawler', foot_privacy='Privacy', foot_en_only='',
            js=dict(live='Live · daily', soon='Collecting · page soon', paused='Paused', upd='Updated', n={})),
 'de': dict(nav_menu='Menü', nav_plans='Tarife &amp; Preise', nav_brands='Für Marken', nav_sample='Beispielbericht', nav_choc='Schokolade', nav_coffee='Kaffee', nav_pet='Tiernahrung', nav_beauty='Kosmetik', nav_check='Marke prüfen', nav_method='Methode',
            nav_partners='Partner', foot_method='Methode &amp; Redaktionsrichtlinie', foot_bot='Unser Crawler', foot_privacy='Datenschutz',
            foot_en_only='Methode, Datenschutz, Crawler und die Preisindizes sind auf Englisch.',
            js=dict(live='Live · täglich', soon='Wird erfasst · Seite folgt', paused='Pausiert', upd='Aktualisiert',
                    n={'Chocolate': ['Schokolade', 'Median €/kg aus Onlineshops + Eurostat-Inflation für Schokolade'],
                       'Coffee': ['Kaffee', 'Spezialitätenkaffee €/kg nach Land und Herkunft + Eurostat-Inflation für Kaffee'],
                       'Tea': ['Tee', 'Preise täglich in der EU erfasst. Öffentliche Seite in Vorbereitung.'],
                       'Cheese': ['Käse', 'Dieselben Produkte in Deutschland, Frankreich, Italien und Spanien: Preisniveau nach Land, Futterart und Marke'],
                       'Beauty & perfume': ['Kosmetik & Parfum', 'Dieselben Parfums und Pflegeprodukte in Polen, Deutschland, Frankreich, Italien und Spanien: Preisniveau nach Land, Kategorie und Marke'],
                       'Pet food': ['Tiernahrung', 'Dieselben Produkte in Deutschland, Frankreich, Italien und Spanien: Preisniveau nach Land, Futterart und Marke']})),
 'fr': dict(nav_menu='Menu', nav_plans='Offres et tarifs', nav_brands='Pour les marques', nav_sample='Exemple de rapport', nav_choc='Chocolat', nav_coffee='Café', nav_pet='Animaux', nav_beauty='Beauté', nav_check='Tester ma marque', nav_method='Méthode',
            nav_partners='Partenaires', foot_method='Méthode et charte éditoriale', foot_bot='Notre robot', foot_privacy='Confidentialité',
            foot_en_only='La méthode, la confidentialité, le robot et les indices de prix sont en anglais.',
            js=dict(live='En direct · quotidien', soon='Collecte en cours · page bientôt', paused='En pause', upd='Mis à jour le',
                    n={'Chocolate': ['Chocolat', 'Prix médian €/kg en ligne + inflation Eurostat du chocolat'],
                       'Coffee': ['Café', 'Café de spécialité €/kg par pays et origine + inflation Eurostat du café'],
                       'Tea': ['Thé', 'Prix relevés chaque jour dans l’UE. Page publique en préparation.'],
                       'Cheese': ['Fromage', 'Les mêmes produits en Allemagne, France, Italie et Espagne : niveau de prix par pays, type d’aliment et marque'],
                       'Beauty & perfume': ['Beauté & parfums', 'Les mêmes parfums et soins en Pologne, Allemagne, France, Italie et Espagne : niveau de prix par pays, catégorie et marque'],
                       'Pet food': ['Alimentation animale', 'Les mêmes produits en Allemagne, France, Italie et Espagne : niveau de prix par pays, type d’aliment et marque']})),
 'es': dict(nav_menu='Menú', nav_plans='Planes y precios', nav_brands='Para marcas', nav_sample='Informe de ejemplo', nav_choc='Chocolate', nav_coffee='Café', nav_pet='Mascotas', nav_beauty='Belleza', nav_check='Comprobar mi marca', nav_method='Método',
            nav_partners='Socios', foot_method='Método y política editorial', foot_bot='Nuestro rastreador', foot_privacy='Privacidad',
            foot_en_only='El método, la privacidad, el rastreador y los índices de precios están en inglés.',
            js=dict(live='En directo · diario', soon='Recogiendo datos · página pronto', paused='En pausa', upd='Actualizado',
                    n={'Chocolate': ['Chocolate', 'Precio mediano €/kg en tiendas online + inflación de Eurostat del chocolate'],
                       'Coffee': ['Café', 'Café de especialidad €/kg por país y origen + inflación de Eurostat del café'],
                       'Tea': ['Té', 'Precios recogidos a diario en la UE. Página pública en preparación.'],
                       'Cheese': ['Queso', 'Los mismos productos en Alemania, Francia, Italia y España: nivel de precios por país, tipo de comida y marca'],
                       'Beauty & perfume': ['Belleza y perfumes', 'Los mismos perfumes y cosméticos en Polonia, Alemania, Francia, Italia y España: nivel de precios por país, categoría y marca'],
                       'Pet food': ['Comida para mascotas', 'Los mismos productos en Alemania, Francia, Italia y España: nivel de precios por país, tipo de comida y marca']})),
 'it': dict(nav_menu='Menu', nav_plans='Piani e prezzi', nav_brands='Per i marchi', nav_sample='Report di esempio', nav_choc='Cioccolato', nav_coffee='Caffè', nav_pet='Animali', nav_beauty='Bellezza', nav_check='Verifica il marchio', nav_method='Metodo',
            nav_partners='Partner', foot_method='Metodo e linee editoriali', foot_bot='Il nostro crawler', foot_privacy='Privacy',
            foot_en_only='Metodo, privacy, crawler e indici dei prezzi sono in inglese.',
            js=dict(live='Attivo · ogni giorno', soon='Raccolta in corso · pagina in arrivo', paused='In pausa', upd='Aggiornato',
                    n={'Chocolate': ['Cioccolato', 'Prezzo mediano €/kg online + inflazione Eurostat del cioccolato'],
                       'Coffee': ['Caffè', 'Caffè specialty €/kg per paese e origine + inflazione Eurostat del caffè'],
                       'Tea': ['Tè', 'Prezzi raccolti ogni giorno nell’UE. Pagina pubblica in preparazione.'],
                       'Cheese': ['Formaggio', 'Gli stessi prodotti in Germania, Francia, Italia e Spagna: livello dei prezzi per paese, tipo di alimento e marca'],
                       'Beauty & perfume': ['Bellezza e profumi', 'Gli stessi profumi e prodotti di cura in Polonia, Germania, Francia, Italia e Spagna: livello dei prezzi per paese, categoria e marca'],
                       'Pet food': ['Alimenti per animali', 'Gli stessi prodotti in Germania, Francia, Italia e Spagna: livello dei prezzi per paese, tipo di alimento e marca']})),
 'pl': dict(nav_menu='Menu', nav_plans='Cennik', nav_brands='Dla marek', nav_sample='Przykładowy raport', nav_choc='Czekolada', nav_coffee='Kawa', nav_pet='Karma', nav_beauty='Kosmetyki', nav_check='Sprawdź markę', nav_method='Metoda',
            nav_partners='Partnerzy', foot_method='Metoda i zasady redakcyjne', foot_bot='Nasz robot', foot_privacy='Prywatność',
            foot_en_only='Metoda, prywatność, robot i indeksy cen są po angielsku.',
            js=dict(live='Na żywo · codziennie', soon='Zbieramy dane · strona wkrótce', paused='Wstrzymane', upd='Aktualizacja',
                    n={'Chocolate': ['Czekolada', 'Mediana €/kg w sklepach internetowych + inflacja czekolady wg Eurostatu'],
                       'Coffee': ['Kawa', 'Kawa specialty €/kg według kraju i pochodzenia + inflacja kawy wg Eurostatu'],
                       'Tea': ['Herbata', 'Ceny zbierane codziennie w UE. Strona publiczna w przygotowaniu.'],
                       'Cheese': ['Ser', 'Te same produkty w Niemczech, Francji, we Włoszech i w Hiszpanii: poziom cen według kraju, rodzaju karmy i marki'],
                       'Beauty & perfume': ['Kosmetyki i perfumy', 'Te same perfumy i kosmetyki w Polsce, Niemczech, Francji, we Włoszech i w Hiszpanii: poziom cen według kraju, kategorii i marki'],
                       'Pet food': ['Karma dla zwierząt', 'Te same produkty w Niemczech, Francji, we Włoszech i w Hiszpanii: poziom cen według kraju, rodzaju karmy i marki']})),
}

# ---------------- home ----------------
HOME = {
 'en': dict(title='EU Price Index — how your brand is priced across Europe',
   desc='Daily online prices from 400+ EU shops in 13 countries. Brands see how every shop prices their products, country by country. First report free.',
   h1='How is your brand priced across Europe?',
   intro='Every day we read the public prices of 400+ online shops in 13 EU countries. For a brand we show, product by product, which shop sells cheapest and dearest, where it is discounted, and how price levels differ by country. Every price shows the date it was checked.',
   h_brands='For brands', card_t='Weekly EU Brand Price Report',
   card_d='Your products in every shop we track · price gap between shops for the same product · discounts · country-by-country levels · table to download.',
   free='<b>First report free.</b> Then from €199/month. Nothing to set up — the data is already collected.',
   l_how='How it works and pricing →', l_sample='See a sample report →', l_ask='Ask for a free report →',
   h_track='What we track',
   cats='Skincare &amp; K-beauty · perfume · supplements &amp; sports nutrition · pet food &amp; pet health · coffee &amp; capsules · chocolate · OTC pharmacy · baby care · toys · trading cards · sneakers · gadgets · contact lenses · printer ink · balcony solar.',
   countries='Countries: Germany, France, Netherlands, Belgium, Austria, Spain, Italy, Poland, Czechia, Sweden, Denmark, Finland, Romania.',
   h_idx='Public indexes', h_how='How it works',
   how='We collect publicly listed prices from online stores in the EU on a regular schedule and calculate them the same way for every store. Sponsors never change our numbers — see the <a href="/editorial-policy/">editorial policy</a>.'),
 'de': dict(title='EU Price Index — wie Ihre Marke in Europa bepreist wird',
   desc='Tägliche Onlinepreise aus über 400 Shops in 13 EU-Ländern. Marken sehen, wie jeder Shop ihre Produkte bepreist – Land für Land. Erster Bericht kostenlos.',
   h1='Wie wird Ihre Marke in Europa bepreist?',
   intro='Jeden Tag lesen wir die öffentlichen Preise von über 400 Onlineshops in 13 EU-Ländern. Für eine Marke zeigen wir Produkt für Produkt, welcher Shop am günstigsten und welcher am teuersten ist, wo rabattiert wird und wie sich das Preisniveau zwischen den Ländern unterscheidet. Zu jedem Preis steht das Prüfdatum.',
   h_brands='Für Marken', card_t='Wöchentlicher EU-Markenpreisbericht',
   card_d='Ihre Produkte in jedem erfassten Shop · Preisabstand zwischen Shops für dasselbe Produkt · Rabatte · Preisniveau nach Land · Tabelle zum Download.',
   free='<b>Erster Bericht kostenlos.</b> Danach ab 199 €/Monat. Nichts einzurichten – die Daten sind bereits erfasst.',
   l_how='So funktioniert es, Preise →', l_sample='Beispielbericht ansehen →', l_ask='Kostenlosen Bericht anfordern →',
   h_track='Was wir erfassen',
   cats='Hautpflege &amp; K-Beauty · Parfum · Nahrungsergänzung &amp; Sportnahrung · Tiernahrung &amp; Tiergesundheit · Kaffee &amp; Kapseln · Schokolade · rezeptfreie Apothekenprodukte · Babypflege · Spielzeug · Sammelkarten · Sneaker · Gadgets · Kontaktlinsen · Druckertinte · Balkonkraftwerke.',
   countries='Länder: Deutschland, Frankreich, Niederlande, Belgien, Österreich, Spanien, Italien, Polen, Tschechien, Schweden, Dänemark, Finnland, Rumänien.',
   h_idx='Öffentliche Preisindizes', h_how='So arbeiten wir',
   how='Wir erfassen öffentlich angezeigte Preise von Onlineshops in der EU in festen Abständen und berechnen sie für jeden Shop gleich. Sponsoren ändern unsere Zahlen nie – siehe <a href="/editorial-policy/">Redaktionsrichtlinie</a> (Englisch).'),
 'fr': dict(title='EU Price Index — comment votre marque est vendue en Europe',
   desc='Prix en ligne quotidiens de plus de 400 boutiques dans 13 pays de l’UE. Les marques voient comment chaque boutique affiche leurs produits, pays par pays. Premier rapport gratuit.',
   h1='À quel prix votre marque est-elle vendue en Europe ?',
   intro='Chaque jour, nous relevons les prix publics de plus de 400 boutiques en ligne dans 13 pays de l’UE. Pour une marque, nous montrons produit par produit la boutique la moins chère et la plus chère, les remises et les écarts de prix entre pays. Chaque prix indique sa date de relevé.',
   h_brands='Pour les marques', card_t='Rapport hebdomadaire des prix de la marque en Europe',
   card_d='Vos produits dans chaque boutique suivie · écart de prix entre boutiques pour un même produit · remises · niveaux de prix par pays · tableau à télécharger.',
   free='<b>Premier rapport gratuit.</b> Ensuite à partir de 199 €/mois. Rien à installer : les données sont déjà collectées.',
   l_how='Fonctionnement et tarifs →', l_sample='Voir un exemple de rapport →', l_ask='Demander un rapport gratuit →',
   h_track='Ce que nous suivons',
   cats='Soins de la peau &amp; K-beauty · parfum · compléments &amp; nutrition sportive · alimentation &amp; santé animales · café &amp; capsules · chocolat · parapharmacie · puériculture · jouets · cartes à collectionner · sneakers · gadgets · lentilles de contact · encre d’imprimante · panneaux solaires de balcon.',
   countries='Pays : Allemagne, France, Pays-Bas, Belgique, Autriche, Espagne, Italie, Pologne, Tchéquie, Suède, Danemark, Finlande, Roumanie.',
   h_idx='Indices publics', h_how='Notre méthode',
   how='Nous relevons à intervalles réguliers les prix affichés publiquement par les boutiques en ligne de l’UE et les calculons de la même façon pour toutes. Les sponsors ne modifient jamais nos chiffres : voir la <a href="/editorial-policy/">charte éditoriale</a> (en anglais).'),
 'es': dict(title='EU Price Index — cómo se vende su marca en Europa',
   desc='Precios online diarios de más de 400 tiendas en 13 países de la UE. Las marcas ven cómo cada tienda pone precio a sus productos, país por país. Primer informe gratis.',
   h1='¿A qué precio se vende su marca en Europa?',
   intro='Cada día leemos los precios públicos de más de 400 tiendas online en 13 países de la UE. Para una marca mostramos, producto a producto, qué tienda vende más barato y más caro, dónde hay descuentos y cómo cambia el nivel de precios entre países. Cada precio indica la fecha en que se comprobó.',
   h_brands='Para marcas', card_t='Informe semanal de precios de la marca en la UE',
   card_d='Sus productos en cada tienda que seguimos · diferencia de precio entre tiendas para el mismo producto · descuentos · niveles por país · tabla descargable.',
   free='<b>Primer informe gratis.</b> Después desde 199 €/mes. No hay nada que configurar: los datos ya están recogidos.',
   l_how='Cómo funciona y precios →', l_sample='Ver un informe de ejemplo →', l_ask='Pedir un informe gratis →',
   h_track='Qué seguimos',
   cats='Cuidado de la piel &amp; K-beauty · perfume · suplementos &amp; nutrición deportiva · comida &amp; salud para mascotas · café &amp; cápsulas · chocolate · parafarmacia · cuidado del bebé · juguetes · cartas coleccionables · zapatillas · gadgets · lentillas · tinta de impresora · placas solares de balcón.',
   countries='Países: Alemania, Francia, Países Bajos, Bélgica, Austria, España, Italia, Polonia, Chequia, Suecia, Dinamarca, Finlandia, Rumanía.',
   h_idx='Índices públicos', h_how='Cómo trabajamos',
   how='Recogemos con regularidad los precios publicados por tiendas online de la UE y los calculamos igual para todas. Los patrocinadores nunca cambian nuestras cifras: vea la <a href="/editorial-policy/">política editorial</a> (en inglés).'),
 'it': dict(title='EU Price Index — come viene prezzato il tuo marchio in Europa',
   desc='Prezzi online giornalieri da oltre 400 negozi in 13 paesi UE. I marchi vedono come ogni negozio prezza i loro prodotti, paese per paese. Primo report gratuito.',
   h1='A che prezzo viene venduto il tuo marchio in Europa?',
   intro='Ogni giorno leggiamo i prezzi pubblici di oltre 400 negozi online in 13 paesi UE. Per un marchio mostriamo, prodotto per prodotto, il negozio più economico e il più caro, dove ci sono sconti e come cambia il livello dei prezzi tra i paesi. Ogni prezzo riporta la data di rilevazione.',
   h_brands='Per i marchi', card_t='Report settimanale dei prezzi del marchio nell’UE',
   card_d='I tuoi prodotti in ogni negozio monitorato · differenza di prezzo tra negozi per lo stesso prodotto · sconti · livelli per paese · tabella scaricabile.',
   free='<b>Primo report gratuito.</b> Poi da 199 €/mese. Niente da configurare: i dati sono già raccolti.',
   l_how='Come funziona e prezzi →', l_sample='Vedi un report di esempio →', l_ask='Richiedi un report gratuito →',
   h_track='Cosa monitoriamo',
   cats='Skincare &amp; K-beauty · profumi · integratori &amp; nutrizione sportiva · alimenti &amp; salute per animali · caffè &amp; capsule · cioccolato · parafarmacia · prima infanzia · giocattoli · carte collezionabili · sneaker · gadget · lenti a contatto · inchiostro per stampanti · fotovoltaico da balcone.',
   countries='Paesi: Germania, Francia, Paesi Bassi, Belgio, Austria, Spagna, Italia, Polonia, Cechia, Svezia, Danimarca, Finlandia, Romania.',
   h_idx='Indici pubblici', h_how='Come lavoriamo',
   how='Raccogliamo a intervalli regolari i prezzi pubblicati dai negozi online dell’UE e li calcoliamo allo stesso modo per tutti. Gli sponsor non cambiano mai i nostri numeri: vedi le <a href="/editorial-policy/">linee editoriali</a> (in inglese).'),
 'pl': dict(title='EU Price Index — jak wyceniana jest Twoja marka w Europie',
   desc='Codzienne ceny online z ponad 400 sklepów w 13 krajach UE. Marki widzą, jak każdy sklep wycenia ich produkty, kraj po kraju. Pierwszy raport za darmo.',
   h1='Za ile sprzedawana jest Twoja marka w Europie?',
   intro='Codziennie odczytujemy publiczne ceny ponad 400 sklepów internetowych w 13 krajach UE. Dla marki pokazujemy, produkt po produkcie, który sklep sprzedaje najtaniej i najdrożej, gdzie są rabaty i jak różni się poziom cen między krajami. Przy każdej cenie podajemy datę sprawdzenia.',
   h_brands='Dla marek', card_t='Cotygodniowy raport cen marki w UE',
   card_d='Twoje produkty w każdym śledzonym sklepie · różnica cen między sklepami dla tego samego produktu · rabaty · poziom cen według krajów · tabela do pobrania.',
   free='<b>Pierwszy raport za darmo.</b> Potem od 199 €/miesiąc. Nic nie trzeba konfigurować — dane są już zebrane.',
   l_how='Jak to działa i cennik →', l_sample='Zobacz przykładowy raport →', l_ask='Poproś o darmowy raport →',
   h_track='Co śledzimy',
   cats='Pielęgnacja skóry &amp; K-beauty · perfumy · suplementy &amp; odżywki sportowe · karma &amp; zdrowie zwierząt · kawa &amp; kapsułki · czekolada · apteka bez recepty · artykuły dla niemowląt · zabawki · karty kolekcjonerskie · sneakersy · gadżety · soczewki kontaktowe · tusze do drukarek · balkonowe elektrownie słoneczne.',
   countries='Kraje: Niemcy, Francja, Holandia, Belgia, Austria, Hiszpania, Włochy, Polska, Czechy, Szwecja, Dania, Finlandia, Rumunia.',
   h_idx='Publiczne indeksy', h_how='Jak pracujemy',
   how='Regularnie zbieramy publicznie wyświetlane ceny sklepów internetowych w UE i liczymy je tak samo dla każdego sklepu. Sponsorzy nigdy nie zmieniają naszych liczb — zobacz <a href="/editorial-policy/">zasady redakcyjne</a> (po angielsku).'),
}


# ---------------- home: «Guess the gap» game + Europe map ----------------
# Real prices only. Brands and shops are never named: each round has a plain product description.
# kind='countries': lo/hi are the typical price (median of the shops) of the same product in two countries,
#   from the "examples" of the public index on the date given. kind='shops': cheapest and dearest shop
#   from the sample report (/sample-report/), same date as that report.
# To refresh: copy new prices and the date from the index JSON, keep the descriptions brand-free, rebuild.
ROUNDS = [
 dict(ni='beauty', kind='countries', date='2026-12-16', n=7, lo=('DE', 72.45), hi=('FR', 124.90),
      label=dict(en="Women's eau de parfum, 80 ml", de='Damen-Eau-de-Parfum, 80 ml', fr='Eau de parfum femme, 80 ml',
                 es='Eau de parfum de mujer, 80 ml', it='Eau de parfum donna, 80 ml', pl='Woda perfumowana damska, 80 ml')),
 dict(ni='pet', kind='shops', date='2026-12-07', n=3, lo=('DE', 19.49), hi=('FR', 35.49), label='SR0'),
 dict(ni='beauty', kind='countries', date='2026-12-16', n=7, lo=('FR', 14.37), hi=('DK', 27.02),
      label=dict(en='Face toner, 210 ml', de='Gesichtswasser, 210 ml', fr='Lotion tonique visage, 210 ml',
                 es='Tónico facial, 210 ml', it='Tonico viso, 210 ml', pl='Tonik do twarzy, 210 ml')),
 dict(ni='pet', kind='countries', date='2026-12-16', n=2, lo=('PL', 28.64), hi=('DE', 37.24),
      label=dict(en='Light dry dog food, 12.5 kg', de='Hunde-Trockenfutter light, 12,5 kg', fr='Croquettes chien light, 12,5 kg',
                 es='Pienso light para perros, 12,5 kg', it='Crocchette light per cani, 12,5 kg', pl='Sucha karma light dla psa, 12,5 kg')),
 dict(ni='beauty', kind='countries', date='2026-12-16', n=7, lo=('NL', 58.59), hi=('BE', 105.20),
      label=dict(en="Men's parfum, 50 ml", de='Herren-Parfum, 50 ml', fr='Parfum homme, 50 ml',
                 es='Perfume de hombre, 50 ml', it='Profumo uomo, 50 ml', pl='Perfumy męskie, 50 ml')),
 dict(ni='pet', kind='countries', date='2026-12-16', n=3, lo=('ES', 74.99), hi=('FR', 78.07),
      label=dict(en='Dry food for neutered cats, 10 kg', de='Trockenfutter für kastrierte Katzen, 10 kg', fr='Croquettes chat stérilisé, 10 kg',
                 es='Pienso para gatos esterilizados, 10 kg', it='Crocchette per gatti sterilizzati, 10 kg', pl='Sucha karma dla kotów sterylizowanych, 10 kg')),
 dict(ni='beauty', kind='countries', date='2026-12-16', n=7, lo=('DE', 53.87), hi=('IE', 82.00),
      label=dict(en="Women's eau de parfum, 30 ml", de='Damen-Eau-de-Parfum, 30 ml', fr='Eau de parfum femme, 30 ml',
                 es='Eau de parfum de mujer, 30 ml', it='Eau de parfum donna, 30 ml', pl='Woda perfumowana damska, 30 ml')),
 dict(ni='pet', kind='shops', date='2026-12-07', n=3, lo=('DE', 54.99), hi=('FR', 78.99), label='SR5'),
 dict(ni='pet', kind='countries', date='2026-12-16', n=2, lo=('PL', 27.98), hi=('DE', 33.49),
      label=dict(en='Wet dog food with chicken, 12 × 800 g', de='Hunde-Nassfutter mit Huhn, 12 × 800 g', fr='Pâtée chien au poulet, 12 × 800 g',
                 es='Comida húmeda para perros con pollo, 12 × 800 g', it='Umido per cani al pollo, 12 × 800 g', pl='Mokra karma dla psa z kurczakiem, 12 × 800 g')),
]

# Country level of the same products vs the average of the countries shown (public indexes, 16 Dec 2026).
# Only countries with 5+ shops (the indexes publish nothing below that). The page refreshes these live.
# tot = shops read and countries in the beauty index on that date (all countries, before the 5-shop filter).
MAP_SNAP = {
 'beauty': dict(updated='2026-12-16', tot=(378, 20), data='https://beauty.eupriceindex.com/index.json', page='https://beauty.eupriceindex.com/',
                c=[('DE', -0.2, 42), ('IT', 0.0, 37), ('PL', -4.4, 21), ('FR', 0.0, 16), ('NL', 0.0, 21), ('ES', -0.9, 8), ('BE', 8.2, 5),
                   ('RO', -10.8, 6), ('LT', 2.8, 9), ('DK', 14.9, 9), ('IE', 8.4, 7), ('CZ', 1.0, 5)]),
 'petfood': dict(updated='2026-12-16', data='https://petfood.eupriceindex.com/index.json', page='https://petfood.eupriceindex.com/',
                 c=[('DE', -3.0, 10), ('FR', 9.9, 7), ('ES', 5.3, 6), ('PL', -6.0, 5)]),
}

GAME = {
 'en': dict(e_c="Top: the country where the product's typical price is highest. Bottom: the country where it is lowest. Guess how many % more it costs at the top.", e_s='Top: the dearest of the {n} shops we compared. Bottom: the cheapest. Guess how many % more it costs at the top.', m_def='Dearest: {hc} ({hp}). Cheapest: {lc} ({lp}). Tap a country for its figure.', s_h='Shop owner?', s_p="We read only the prices your shop shows to any visitor, and we never name shops on public pages. To correct or remove your shop's data, write to {mail}. You can also block our crawler in robots.txt: {bot}.", s_bot='how our crawler works', i_hi="Hi, I'm Priscilla. Move the slider and make your guess.", i_next="Next product. What's your guess?", i_alt='Priscilla, the EU Price Index hostess',
   d_line='No competitor list to set up. We already read public prices in online shops across the EU and match the same product by barcode or by name and pack size, so you see the shops that sell it, including ones you did not know about.', d_count='Beauty alone, {date}: {s} shops in {c} EU countries.',
   title='Guess the price gap — EU Price Index',
   desc='The same product, different shops across the EU. Guess how far apart the prices are, on real prices with the date checked. Brands: first report free.',
   kicker='Game · real prices', h1='Guess the price gap',
   q='The same product in online shops across the EU. How much dearer is it at the top than at the bottom?',
   hint_c='Typical price compared in {n} countries', hint_s='Sold by {n} shops we compared',
   check='Show the answer', next='Next product', of='{i} of {n}', you='Your guess', real='Real gap',
   close='Spot on.', more='The gap is bigger than you thought.', less='Smaller than you thought this time.',
   ans_c='Typical price {lo} in {lc}, {hi} in {hc} (median of the shops in each country).',
   ans_s='Cheapest shop {lo} ({lc}), dearest shop {hi} ({hc}).', checked='Prices checked {date}.',
   b_h='And your brand?', b_p='Your products may have gaps like this too. See where they sell cheapest and dearest, shop by shop.',
   b_btn='Check my brand', b_free='First report free', b_tiers='Then €199, €399 or €599 a month.', b_more='Plans and sample report',
   m_h='Where Europe is dearer and cheaper', m_p='The same products, country by country, compared with the average of the countries shown. A country appears only when 5 or more shops back its figure.',
   m_beauty='Beauty', m_pet='Pet food', m_lo='cheaper', m_hi='dearer', m_tap='Tap a country.',
   m_info='{c}: {p} vs the average · {n} shops', m_info0='{c}: {p} vs the average', m_upd='Data from {date}.', m_src='Full index'),
 'de': dict(e_c='Teuerster Ort: das Land mit dem höchsten typischen Preis. Günstigster: das Land mit dem niedrigsten. Schätzen Sie, wie viel Prozent mehr es dort kostet.', e_s='Teuerster Ort: der teuerste der {n} verglichenen Shops. Günstigster: der billigste. Schätzen Sie, wie viel Prozent mehr es dort kostet.', m_def='Am teuersten: {hc} ({hp}). Am günstigsten: {lc} ({lp}). Tippen Sie auf ein Land für seinen Wert.', s_h='Sie betreiben einen Shop?', s_p='Wir lesen nur die Preise, die Ihr Shop jedem Besucher zeigt, und nennen auf öffentlichen Seiten keine Shops. Um die Daten Ihres Shops korrigieren oder entfernen zu lassen, schreiben Sie an {mail}. Sie können unseren Crawler auch per robots.txt sperren: {bot}.', s_bot='so arbeitet unser Crawler', i_hi='Hallo, ich bin Priscilla. Schieben Sie den Regler und raten Sie.', i_next='Nächstes Produkt. Was schätzen Sie?', i_alt='Priscilla, die Gastgeberin von EU Price Index',
   d_line='Keine Wettbewerberliste nötig. Wir lesen bereits öffentliche Preise von Onlineshops in der ganzen EU und ordnen dasselbe Produkt über den Barcode oder Namen und Packungsgröße zu. So sehen Sie die Shops, die es verkaufen, auch die, die Sie nicht kannten.', d_count='Allein Kosmetik, {date}: {s} Shops in {c} EU-Ländern.',
   title='Preisabstand raten — EU Price Index',
   desc='Dasselbe Produkt, verschiedene Shops in der EU. Raten Sie, wie weit die Preise auseinanderliegen – echte Preise mit Prüfdatum. Für Marken: erster Bericht kostenlos.',
   kicker='Spiel · echte Preise', h1='Raten Sie den Preisabstand',
   q='Dasselbe Produkt in Onlineshops der EU. Um wie viel ist es am teuersten Ort teurer als am günstigsten?',
   hint_c='Typischer Preis in {n} Ländern verglichen', hint_s='Von {n} verglichenen Shops geführt',
   check='Antwort zeigen', next='Nächstes Produkt', of='{i} von {n}', you='Ihr Tipp', real='Echter Abstand',
   close='Genau getroffen.', more='Der Abstand ist größer als gedacht.', less='Diesmal kleiner als gedacht.',
   ans_c='Typischer Preis {lo} in {lc}, {hi} in {hc} (Median der Shops im jeweiligen Land).',
   ans_s='Günstigster Shop {lo} ({lc}), teuerster Shop {hi} ({hc}).', checked='Preise geprüft am {date}.',
   b_h='Und Ihre Marke?', b_p='Solche Abstände kann es auch bei Ihren Produkten geben. Sehen Sie, wo sie am günstigsten und am teuersten verkauft werden – Shop für Shop.',
   b_btn='Meine Marke prüfen', b_free='Erster Bericht kostenlos', b_tiers='Danach 199 €, 399 € oder 599 € im Monat.', b_more='Tarife und Beispielbericht',
   m_h='Wo Europa teurer und günstiger ist', m_p='Dieselben Produkte, Land für Land, im Vergleich zum Durchschnitt der gezeigten Länder. Ein Land erscheint nur, wenn 5 oder mehr Shops seinen Wert stützen.',
   m_beauty='Kosmetik', m_pet='Tiernahrung', m_lo='günstiger', m_hi='teurer', m_tap='Tippen Sie auf ein Land.',
   m_info='{c}: {p} zum Durchschnitt · {n} Shops', m_info0='{c}: {p} zum Durchschnitt', m_upd='Daten vom {date}.', m_src='Ganzer Index'),
 'fr': dict(e_c='Le plus haut : le pays où le prix habituel est le plus élevé. Le plus bas : celui où il est le plus faible. Devinez de combien de % il est plus cher en haut.', e_s='Le plus haut : la boutique la plus chère des {n} comparées. Le plus bas : la moins chère. Devinez de combien de % il est plus cher en haut.', m_def='Le plus cher : {hc} ({hp}). Le moins cher : {lc} ({lp}). Touchez un pays pour voir son chiffre.', s_h='Vous gérez une boutique ?', s_p='Nous lisons seulement les prix que votre boutique montre à tout visiteur, et nous ne citons aucune boutique sur nos pages publiques. Pour faire corriger ou retirer les données de votre boutique, écrivez à {mail}. Vous pouvez aussi bloquer notre robot dans robots.txt : {bot}.', s_bot='comment fonctionne notre robot', i_hi='Bonjour, je suis Priscilla. Déplacez le curseur et faites votre pronostic.', i_next='Produit suivant. Votre pronostic ?', i_alt='Priscilla, l’hôtesse d’EU Price Index',
   d_line='Aucune liste de concurrents à saisir. Nous relevons déjà les prix publics des boutiques en ligne de toute l’UE et rapprochons le même produit par code-barres ou par nom et contenance : vous voyez les boutiques qui le vendent, même celles que vous ne connaissiez pas.', d_count='Rien qu’en beauté, le {date} : {s} boutiques dans {c} pays de l’UE.',
   title='Devinez l’écart de prix — EU Price Index',
   desc='Le même produit, différentes boutiques de l’UE. Devinez l’écart entre les prix, sur des prix réels datés. Pour les marques : premier rapport gratuit.',
   kicker='Jeu · prix réels', h1='Devinez l’écart de prix',
   q='Le même produit dans les boutiques en ligne de l’UE. De combien est-il plus cher au plus haut qu’au plus bas ?',
   hint_c='Prix habituel comparé dans {n} pays', hint_s='Vendu par {n} boutiques comparées',
   check='Voir la réponse', next='Produit suivant', of='{i} sur {n}', you='Votre estimation', real='Écart réel',
   close='Dans le mille.', more='L’écart est plus grand que vous ne pensiez.', less='Plus petit que prévu cette fois.',
   ans_c='Prix habituel {lo} en {lc}, {hi} en {hc} (médiane des boutiques de chaque pays).',
   ans_s='Boutique la moins chère {lo} ({lc}), la plus chère {hi} ({hc}).', checked='Prix relevés le {date}.',
   b_h='Et votre marque ?', b_p='Vos produits peuvent aussi avoir de tels écarts. Voyez où ils sont vendus le moins cher et le plus cher, boutique par boutique.',
   b_btn='Tester ma marque', b_free='Premier rapport gratuit', b_tiers='Ensuite 199 €, 399 € ou 599 € par mois.', b_more='Tarifs et exemple de rapport',
   m_h='Où l’Europe est plus chère ou moins chère', m_p='Les mêmes produits, pays par pays, comparés à la moyenne des pays affichés. Un pays n’apparaît que si 5 boutiques ou plus appuient son chiffre.',
   m_beauty='Beauté', m_pet='Animaux', m_lo='moins cher', m_hi='plus cher', m_tap='Touchez un pays.',
   m_info='{c} : {p} par rapport à la moyenne · {n} boutiques', m_info0='{c} : {p} par rapport à la moyenne', m_upd='Données du {date}.', m_src='Indice complet'),
 'es': dict(e_c='Punto más alto: el país con el precio habitual más alto. Más bajo: el país con el más bajo. Adivina cuánto % más cuesta en el más alto.', e_s='Punto más alto: la tienda más cara de las {n} comparadas. Más bajo: la más barata. Adivina cuánto % más cuesta en el más alto.', m_def='Más caro: {hc} ({hp}). Más barato: {lc} ({lp}). Toque un país para ver su cifra.', s_h='¿Tiene una tienda online?', s_p='Solo leemos los precios que su tienda muestra a cualquier visitante y nunca nombramos tiendas en páginas públicas. Para corregir o retirar los datos de su tienda, escriba a {mail}. También puede bloquear nuestro rastreador en robots.txt: {bot}.', s_bot='cómo funciona nuestro rastreador', i_hi='Hola, soy Priscilla. Mueve el control y haz tu apuesta.', i_next='Siguiente producto. ¿Qué apuestas?', i_alt='Priscilla, la anfitriona de EU Price Index',
   d_line='Sin lista de competidores que configurar. Ya leemos los precios públicos de tiendas online de toda la UE y emparejamos el mismo producto por código de barras o por nombre y tamaño: verá las tiendas que lo venden, también las que no conocía.', d_count='Solo en belleza, {date}: {s} tiendas en {c} países de la UE.',
   title='Adivine la diferencia de precio — EU Price Index',
   desc='El mismo producto, distintas tiendas de la UE. Adivine cuánto se separan los precios, con precios reales y fecha de comprobación. Para marcas: primer informe gratis.',
   kicker='Juego · precios reales', h1='Adivine la diferencia de precio',
   q='El mismo producto en tiendas online de la UE. ¿Cuánto más caro es en el punto más alto que en el más bajo?',
   hint_c='Precio habitual comparado en {n} países', hint_s='Lo venden {n} tiendas comparadas',
   check='Ver la respuesta', next='Siguiente producto', of='{i} de {n}', you='Su estimación', real='Diferencia real',
   close='¡Exacto!', more='La diferencia es mayor de lo que pensaba.', less='Esta vez, menor de lo que pensaba.',
   ans_c='Precio habitual {lo} en {lc}, {hi} en {hc} (mediana de las tiendas de cada país).',
   ans_s='Tienda más barata {lo} ({lc}), más cara {hi} ({hc}).', checked='Precios comprobados el {date}.',
   b_h='¿Y su marca?', b_p='Sus productos también pueden tener diferencias así. Vea dónde se venden más baratos y más caros, tienda por tienda.',
   b_btn='Comprobar mi marca', b_free='Primer informe gratis', b_tiers='Después 199 €, 399 € o 599 € al mes.', b_more='Planes e informe de ejemplo',
   m_h='Dónde Europa es más cara y más barata', m_p='Los mismos productos, país por país, comparados con la media de los países mostrados. Un país aparece solo si 5 o más tiendas respaldan su cifra.',
   m_beauty='Belleza', m_pet='Mascotas', m_lo='más barato', m_hi='más caro', m_tap='Toque un país.',
   m_info='{c}: {p} frente a la media · {n} tiendas', m_info0='{c}: {p} frente a la media', m_upd='Datos del {date}.', m_src='Índice completo'),
 'it': dict(e_c='Punto più caro: il paese con il prezzo tipico più alto. Più economico: quello con il più basso. Indovina quanto costa in più, in %.', e_s='Punto più caro: il negozio più caro dei {n} confrontati. Più economico: il meno caro. Indovina quanto costa in più, in %.', m_def='Più caro: {hc} ({hp}). Più economico: {lc} ({lp}). Tocca un paese per vedere il suo valore.', s_h='Hai un negozio online?', s_p='Leggiamo solo i prezzi che il tuo negozio mostra a qualsiasi visitatore e non nominiamo mai i negozi nelle pagine pubbliche. Per correggere o rimuovere i dati del tuo negozio scrivi a {mail}. Puoi anche bloccare il nostro crawler in robots.txt: {bot}.', s_bot='come funziona il nostro crawler', i_hi='Ciao, sono Priscilla. Sposta il cursore e prova a indovinare.', i_next='Prossimo prodotto. Quanto dici?', i_alt='Priscilla, la padrona di casa di EU Price Index',
   d_line='Nessuna lista di concorrenti da impostare. Leggiamo già i prezzi pubblici dei negozi online in tutta l’UE e abbiniamo lo stesso prodotto tramite codice a barre o nome e formato: vedi i negozi che lo vendono, anche quelli che non conoscevi.', d_count='Solo nella bellezza, {date}: {s} negozi in {c} paesi UE.',
   title='Indovina la differenza di prezzo — EU Price Index',
   desc='Lo stesso prodotto, negozi diversi nell’UE. Indovina quanto distano i prezzi, su prezzi reali con data di rilevazione. Per i marchi: primo report gratuito.',
   kicker='Gioco · prezzi reali', h1='Indovina la differenza di prezzo',
   q='Lo stesso prodotto nei negozi online dell’UE. Quanto costa di più nel punto più caro rispetto al più economico?',
   hint_c='Prezzo tipico confrontato in {n} paesi', hint_s='Venduto da {n} negozi confrontati',
   check='Mostra la risposta', next='Prossimo prodotto', of='{i} di {n}', you='La tua stima', real='Differenza reale',
   close='Centrato.', more='La differenza è più grande di quanto pensavi.', less='Stavolta più piccola di quanto pensavi.',
   ans_c='Prezzo tipico {lo} in {lc}, {hi} in {hc} (mediana dei negozi di ogni paese).',
   ans_s='Negozio più economico {lo} ({lc}), più caro {hi} ({hc}).', checked='Prezzi rilevati il {date}.',
   b_h='E il tuo marchio?', b_p='Anche i tuoi prodotti possono avere differenze così. Scopri dove costano meno e di più, negozio per negozio.',
   b_btn='Verifica il mio marchio', b_free='Primo report gratuito', b_tiers='Poi 199 €, 399 € o 599 € al mese.', b_more='Piani e report di esempio',
   m_h='Dove l’Europa è più cara e più economica', m_p='Gli stessi prodotti, paese per paese, rispetto alla media dei paesi mostrati. Un paese compare solo se almeno 5 negozi sostengono il suo dato.',
   m_beauty='Bellezza', m_pet='Animali', m_lo='più economico', m_hi='più caro', m_tap='Tocca un paese.',
   m_info='{c}: {p} rispetto alla media · {n} negozi', m_info0='{c}: {p} rispetto alla media', m_upd='Dati del {date}.', m_src='Indice completo'),
 'pl': dict(e_c='Najdroższe miejsce: kraj z najwyższą typową ceną. Najtańsze: kraj z najniższą. Zgadnij, o ile procent drożej jest w najdroższym.', e_s='Najdroższe miejsce: najdroższy z {n} porównanych sklepów. Najtańsze: najtańszy. Zgadnij, o ile procent drożej jest w najdroższym.', m_def='Najdrożej: {hc} ({hp}). Najtaniej: {lc} ({lp}). Dotknij kraju, by zobaczyć jego wynik.', s_h='Prowadzisz sklep?', s_p='Czytamy tylko ceny, które Twój sklep pokazuje każdemu odwiedzającemu, i nigdy nie podajemy nazw sklepów na stronach publicznych. Aby poprawić lub usunąć dane swojego sklepu, napisz na {mail}. Możesz też zablokować naszego robota w robots.txt: {bot}.', s_bot='jak działa nasz robot', i_hi='Cześć, jestem Priscilla. Przesuń suwak i zgadnij.', i_next='Następny produkt. Jak myślisz?', i_alt='Priscilla, gospodyni EU Price Index',
   d_line='Nie trzeba podawać listy konkurentów. Już odczytujemy publiczne ceny sklepów internetowych w całej UE i łączymy ten sam produkt po kodzie kreskowym albo nazwie i wielkości opakowania, więc widzisz sklepy, które go sprzedają, także te, o których nie wiedziałeś.', d_count='Same kosmetyki, {date}: {s} sklepów w {c} krajach UE.',
   title='Zgadnij różnicę w cenie — EU Price Index',
   desc='Ten sam produkt, różne sklepy w UE. Zgadnij, jak bardzo różnią się ceny — prawdziwe ceny z datą sprawdzenia. Dla marek: pierwszy raport za darmo.',
   kicker='Gra · prawdziwe ceny', h1='Zgadnij różnicę w cenie',
   q='Ten sam produkt w sklepach internetowych w UE. O ile jest droższy w najdroższym miejscu niż w najtańszym?',
   hint_c='Typowa cena porównana w {n} krajach', hint_s='Sprzedaje go {n} porównanych sklepów',
   check='Pokaż odpowiedź', next='Następny produkt', of='{i} z {n}', you='Twój typ', real='Prawdziwa różnica',
   close='W punkt.', more='Różnica jest większa, niż myślisz.', less='Tym razem mniejsza, niż myślisz.',
   ans_c='Typowa cena: {lo} ({lc}) i {hi} ({hc}), mediana sklepów w każdym kraju.',
   ans_s='Najtańszy sklep {lo} ({lc}), najdroższy {hi} ({hc}).', checked='Ceny sprawdzone {date}.',
   b_h='A Twoja marka?', b_p='Twoje produkty też mogą mieć takie różnice. Zobacz, gdzie są najtańsze i najdroższe, sklep po sklepie.',
   b_btn='Sprawdź moją markę', b_free='Pierwszy raport za darmo', b_tiers='Potem 199 €, 399 € lub 599 € miesięcznie.', b_more='Cennik i przykładowy raport',
   m_h='Gdzie Europa jest droższa, a gdzie tańsza', m_p='Te same produkty, kraj po kraju, w porównaniu ze średnią pokazanych krajów. Kraj pojawia się tylko wtedy, gdy jego wynik potwierdza 5 lub więcej sklepów.',
   m_beauty='Kosmetyki', m_pet='Karma', m_lo='taniej', m_hi='drożej', m_tap='Dotknij kraju.',
   m_info='{c}: {p} względem średniej · {n} sklepów', m_info0='{c}: {p} względem średniej', m_upd='Dane z {date}.', m_src='Cały indeks'),
}


# Free monthly price review: email signup (Brevo form, double opt-in). Linked, not embedded, so our pages keep no third-party code or cookies.
SUB_FORM = "https://4edd1410.sibforms.com/v2/serve/MUIFAFm-QbyUBP0hfX8Z4xPUtJlXYVhzRTvTvevjpYLoylvsL14mGLFfZO5FuzwgvIaMVe9QGa1SHcD0DJ4xtdSPkz3IDRi6T82vnLmRYdUktlD3xEH0NeTSEcSiQ70yvpvQY-kodxVkbnhaDvCvZ2WKyR5WLtbRkVFJMZ604THX86BD7Cq4pGE5JKtGzLukLEhgMiHBB3STX1IpiA=="
SUB = {
 'en': dict(h="Free monthly price review", p="Once a month: online retail price trends in Europe for coffee, chocolate, pet food and beauty, sent to your inbox. Free. You confirm by email and can unsubscribe any time.", b="Subscribe free"),
 'de': dict(h="Kostenloser monatlicher Preisüberblick", p="Einmal im Monat: wie sich die Online-Verkaufspreise in Europa für Kaffee, Schokolade, Tierfutter und Kosmetik entwickeln, direkt in Ihr Postfach. Kostenlos. Sie bestätigen per E-Mail und können jederzeit abbestellen. Formular auf Englisch.", b="Kostenlos abonnieren"),
 'fr': dict(h="Revue mensuelle des prix, gratuite", p="Une fois par mois : l'évolution des prix de vente en ligne en Europe pour le café, le chocolat, l'alimentation animale et la beauté, dans votre boîte mail. Gratuit. Vous confirmez par e-mail et pouvez vous désinscrire à tout moment. Formulaire en anglais.", b="S'abonner gratuitement"),
 'es': dict(h="Resumen mensual de precios gratuito", p="Una vez al mes: cómo evolucionan los precios de venta online en Europa de café, chocolate, comida para mascotas y belleza, en tu correo. Gratis. Confirmas por email y puedes darte de baja cuando quieras. Formulario en inglés.", b="Suscribirme gratis"),
 'it': dict(h="Rassegna mensile dei prezzi, gratuita", p="Una volta al mese: l'andamento dei prezzi di vendita online in Europa per caffè, cioccolato, cibo per animali e bellezza, nella tua casella email. Gratis. Confermi via email e puoi annullare l'iscrizione in qualsiasi momento. Modulo in inglese.", b="Iscriviti gratis"),
 'pl': dict(h="Bezpłatny miesięczny przegląd cen", p="Raz w miesiącu: jak zmieniają się ceny sprzedaży online w Europie dla kawy, czekolady, karmy dla zwierząt i kosmetyków, prosto na Twoją skrzynkę. Za darmo. Potwierdzasz e-mailem i możesz zrezygnować w każdej chwili. Formularz po angielsku.", b="Zapisz się za darmo"),
}

def home(lang):
    import json, re
    h, g, j = HOME[lang], GAME[lang], T[lang]['js']
    n = lambda en: (j['n'].get(en) or [en, ''])
    cards = (f'<a class="card nc n-choc" href="/chocolate/"><span class="badge">{j["live"]}</span><h3>{n("Chocolate")[0]}</h3></a>'
             f'<a class="card nc n-coffee" href="https://coffee.eupriceindex.com/"><span class="badge">{j["live"]}</span><h3>{n("Coffee")[0]}</h3></a>')
    prods = SR[lang]['prods']
    rounds = [dict(ni=r['ni'], k=r['kind'], d=r['date'], n=r['n'], lc=r['lo'][0], lo=r['lo'][1], hc=r['hi'][0], hi=r['hi'][1],
                   t=re.sub(r' (?=(ml|kg|g)\b)', '\u00a0', prods[int(r['label'][2:])] if isinstance(r['label'], str) else r['label'][lang])) for r in ROUNDS]
    data = dict(lang=lang, r=rounds, m={k: dict(u=v['updated'], data=v['data'], page=v['page'], c=v['c'], tot=v.get('tot')) for k, v in MAP_SNAP.items()},
                s={k: g[k] for k in ('hint_c', 'hint_s', 'check', 'next', 'of', 'close', 'more', 'less', 'ans_c', 'ans_s', 'checked',
                                     'm_tap', 'm_info', 'm_info0', 'm_upd', 'd_count', 'i_hi', 'i_next', 'e_c', 'e_s', 'm_def')}, nl=dict(beauty=T[lang]['nav_beauty'], pet=T[lang]['nav_pet']))
    mail = MAIL.replace('&', '&amp;')
    body = f'''<section class="game" id="game" aria-labelledby="gh">
<span class="kick">{g["kicker"]}</span>
<h1 id="gh">{g["h1"]}</h1>
<p class="q">{g["q"]}</p>
<div class="gcard nc n-beauty" id="gc">
 <div class="indy" id="iy"><img src="/assets/priscilla.webp" width="52" height="52" alt="{g["i_alt"]}" id="ii"><p class="bub" id="ib" aria-live="polite">{g["i_hi"]}</p></div>
 <div class="gtop"><span id="gi" class="mut"></span><span id="gn" class="mut"></span></div>
 <span id="gk" class="nk"></span>
 <p class="prod" id="gp"></p>
 <p class="mut ex" id="ge"></p>
 <label class="sl" id="gl"><span class="mut">{g["you"]}</span><output id="go">+25%</output>
 <input type="range" id="gs" min="0" max="150" step="1" value="25" aria-describedby="gp"></label>
 <div class="res" id="gr" aria-live="polite" hidden>
  <div class="bars"><div><span class="mut">{g["you"]}</span><b id="gy"></b><i id="gby"></i></div><div><span class="mut">{g["real"]}</span><b id="gx" class="big"></b><i id="gbx"></i></div></div>
  <p id="gv" class="verdict"></p><p id="ga"></p><p class="mut" id="gd"></p>
 </div>
 <button type="button" class="cta" id="gb">{g["check"]}</button>
</div>
</section>
<section class="brand" id="brand" aria-labelledby="bh">
<h2 id="bh">{g["b_h"]}</h2>
<p>{g["b_p"]}</p>
<p class="diff">{g["d_line"]}</p>
<p class="cnt" id="bc"></p>
<p><a class="cta" href="https://check.eupriceindex.com/">{T[lang]["nav_check"]}</a></p>
<p class="free"><b><a href="{mail}">{g["b_free"]}</a></b> · {g["b_tiers"]} <a href="{{BRANDS}}">{g["b_more"]} →</a></p>
</section>
<section aria-labelledby="mh">
<h2 id="mh">{g["m_h"]}</h2>
<p class="mut">{g["m_p"]}</p>
<div class="tabs" role="tablist"><button type="button" role="tab" class="nc n-beauty" data-n="beauty" aria-selected="true">{g["m_beauty"]}</button><button type="button" role="tab" class="nc n-pet" data-n="petfood" aria-selected="false">{g["m_pet"]}</button></div>
<div class="map"><svg id="map" viewBox="0 0 352 400" role="img" aria-labelledby="mh"></svg>
<div class="leg"><span class="lo">−&#8239;{g["m_lo"]}</span><span class="bar"></span><span class="hi">{g["m_hi"]}&#8239;+</span></div></div>
<p id="mi" aria-live="polite">{g["m_tap"]}</p>
<p class="mut"><span id="mu"></span> <a id="ms" href="https://beauty.eupriceindex.com/">{g["m_src"]} →</a></p>
</section>
<h2>{h["h_idx"]}</h2><div class="grid" id="niches">{cards}</div>
<section class="card" aria-labelledby="subh"><h2 id="subh" style="margin-top:0">{SUB[lang]["h"]}</h2><p>{SUB[lang]["p"]}</p><p style="margin-bottom:0"><a class="cta" href="{SUB_FORM}" rel="noopener">{SUB[lang]["b"]}</a></p></section>
<section class="shop card" aria-labelledby="sh"><h2 id="sh">{g["s_h"]}</h2><p>{g["s_p"].format(mail='<a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a>', bot='<a href="/bot/">'+g["s_bot"]+'</a>')}</p></section>
<h2>{h["h_how"]}</h2><p>{h["how"]}</p>
<script id="gdata" type="application/json">{json.dumps(data, ensure_ascii=False).replace("</", "<\\/")}</script>'''
    return g['title'], g['desc'], body


# ---------------- brands ----------------
BR = {
 'en': ('For brands — EU Price Index', 'See how every online shop in the EU prices your products: weekly brand price report, first report free, from €199/month.', '''<h1>See how Europe prices your brand</h1>
<p><b>Every week: your products in every online shop we track, the price gap between shops for the same product, discounts, and price levels by country.</b></p>
<p>We read the public prices of online shops across the EU and match the same product by barcode or by name and pack size. Beauty alone, 16 December 2026: 378 shops in 20 EU countries. Nothing to set up — the data is already collected. <a href="{SAMPLE}">See a sample report →</a></p>
<p><a class="cta" href="MAIL">Get a free report for your brand</a></p>
<h2>What is in the report</h2><ul>
<li><b>Coverage</b> — how many shops and countries sell your products, and how many offers are in stock.</li>
<li><b>Same product, different price</b> — the cheapest and the most expensive shop for each product sold by 3+ shops, and the gap between them.</li>
<li><b>Country levels</b> — the typical price of the same product in each country.</li>
<li><b>Discounting</b> — share of offers shown "on sale" and the usual discount.</li>
<li><b>Changes</b> — what moved since last week (from week 2).</li>
<li><b>Table to download</b> — every offer with shop, country, price, old price, stock and date checked.</li></ul>
<h2>Pricing</h2>
<div class="tiers">
<div class="card"><h3>Brand</h3><div class="p">€199<span class="mut"> /month</span></div><span class="mut">1 brand · all our EU countries · weekly report + table</span></div>
<div class="card"><h3>Portfolio</h3><div class="p">€399<span class="mut"> /month</span></div><span class="mut">Up to 3 brands · weekly · email alert when a product drops more than 20%</span></div>
<div class="card"><h3>Distributor</h3><div class="p">€599<span class="mut"> /month</span></div><span class="mut">Up to 10 brands · everything above · full export of all offers</span></div>
</div>
<p class="mut">The first report is free. Monthly, cancel any time.</p>
<h2>How it works</h2><ol>
<li>Email us your brand name and the countries you care about.</li>
<li>Within 2 working days you get a free report from the data we already hold.</li>
<li>If it is useful, choose a plan; the report then arrives every week.</li></ol>
<h2>Good to know</h2><ul>
<li><b>Public prices only.</b> We read what any visitor sees. We never log in, never bypass bot protection and respect robots.txt. <a href="/bot/">About our crawler</a>.</li>
<li><b>Visibility, not price-fixing.</b> EU competition law does not allow brands to dictate resale prices. The report shows where your products stand; what you do with it stays within the law.</li>
<li><b>Your category is missing?</b> Ask us — we add categories on request.</li></ul>'''),
 'de': ('Für Marken — EU Price Index', 'Sehen Sie, wie jeder Onlineshop in der EU Ihre Produkte bepreist: wöchentlicher Markenpreisbericht, erster Bericht kostenlos, ab 199 €/Monat.', '''<h1>Sehen Sie, wie Europa Ihre Marke bepreist</h1>
<p><b>Jede Woche: Ihre Produkte in jedem erfassten Onlineshop, der Preisabstand zwischen Shops für dasselbe Produkt, Rabatte und das Preisniveau nach Land.</b></p>
<p>Wir lesen die öffentlichen Preise von Onlineshops in der ganzen EU und ordnen dasselbe Produkt über den Barcode oder Namen und Packungsgröße zu. Allein Kosmetik, 16. Dezember 2026: 378 Shops in 20 EU-Ländern. Nichts einzurichten – die Daten sind bereits erfasst. <a href="{SAMPLE}">Beispielbericht ansehen →</a></p>
<p><a class="cta" href="MAIL">Kostenlosen Bericht für Ihre Marke anfordern</a></p>
<h2>Was der Bericht enthält</h2><ul>
<li><b>Abdeckung</b> – wie viele Shops und Länder Ihre Produkte verkaufen und wie viele Angebote lieferbar sind.</li>
<li><b>Gleiches Produkt, anderer Preis</b> – der günstigste und der teuerste Shop für jedes Produkt, das 3+ Shops führen, und der Abstand dazwischen.</li>
<li><b>Preisniveau nach Land</b> – der typische Preis desselben Produkts in jedem Land.</li>
<li><b>Rabatte</b> – Anteil der Angebote mit Streichpreis und der übliche Nachlass.</li>
<li><b>Veränderungen</b> – was sich seit letzter Woche bewegt hat (ab Woche 2).</li>
<li><b>Tabelle zum Download</b> – jedes Angebot mit Shop, Land, Preis, Streichpreis, Verfügbarkeit und Prüfdatum.</li></ul>
<h2>Preise</h2>
<div class="tiers">
<div class="card"><h3>Marke</h3><div class="p">199 €<span class="mut"> /Monat</span></div><span class="mut">1 Marke · alle unsere EU-Länder · wöchentlicher Bericht + Tabelle</span></div>
<div class="card"><h3>Portfolio</h3><div class="p">399 €<span class="mut"> /Monat</span></div><span class="mut">Bis zu 3 Marken · wöchentlich · E-Mail-Hinweis, wenn ein Produkt um mehr als 20 % fällt</span></div>
<div class="card"><h3>Distributor</h3><div class="p">599 €<span class="mut"> /Monat</span></div><span class="mut">Bis zu 10 Marken · alles oben · vollständiger Export aller Angebote</span></div>
</div>
<p class="mut">Der erste Bericht ist kostenlos. Monatlich, jederzeit kündbar.</p>
<h2>So funktioniert es</h2><ol>
<li>Senden Sie uns Ihren Markennamen und die Länder, die Sie interessieren.</li>
<li>Innerhalb von 2 Werktagen erhalten Sie einen kostenlosen Bericht aus unseren vorhandenen Daten.</li>
<li>Wenn er nützlich ist, wählen Sie einen Tarif – der Bericht kommt dann jede Woche.</li></ol>
<h2>Gut zu wissen</h2><ul>
<li><b>Nur öffentliche Preise.</b> Wir lesen, was jeder Besucher sieht. Wir melden uns nie an, umgehen keinen Bot-Schutz und beachten robots.txt. <a href="/bot/">Über unseren Crawler</a> (Englisch).</li>
<li><b>Transparenz, keine Preisbindung.</b> Das EU-Wettbewerbsrecht erlaubt Marken nicht, Wiederverkaufspreise vorzuschreiben. Der Bericht zeigt, wo Ihre Produkte stehen; was Sie damit tun, bleibt im Rahmen des Gesetzes.</li>
<li><b>Ihre Kategorie fehlt?</b> Schreiben Sie uns – wir nehmen Kategorien auf Anfrage auf.</li></ul>'''),
 'fr': ('Pour les marques — EU Price Index', 'Voyez comment chaque boutique en ligne de l’UE affiche vos produits : rapport hebdomadaire, premier rapport gratuit, à partir de 199 €/mois.', '''<h1>Voyez à quel prix l’Europe vend votre marque</h1>
<p><b>Chaque semaine : vos produits dans chaque boutique en ligne suivie, l’écart de prix entre boutiques pour un même produit, les remises et les niveaux de prix par pays.</b></p>
<p>Nous relevons les prix publics des boutiques en ligne de toute l’UE et rapprochons le même produit par code-barres ou par nom et contenance. Rien qu’en beauté, le 16 décembre 2026 : 378 boutiques dans 20 pays de l’UE. Rien à installer : les données sont déjà collectées. <a href="{SAMPLE}">Voir un exemple de rapport →</a></p>
<p><a class="cta" href="MAIL">Recevoir un rapport gratuit pour votre marque</a></p>
<h2>Contenu du rapport</h2><ul>
<li><b>Couverture</b> — combien de boutiques et de pays vendent vos produits, et combien d’offres sont en stock.</li>
<li><b>Même produit, prix différent</b> — la boutique la moins chère et la plus chère pour chaque produit vendu par 3 boutiques ou plus, et l’écart entre elles.</li>
<li><b>Niveaux par pays</b> — le prix habituel d’un même produit dans chaque pays.</li>
<li><b>Remises</b> — part des offres affichées « en promotion » et remise habituelle.</li>
<li><b>Évolutions</b> — ce qui a changé depuis la semaine dernière (à partir de la 2e semaine).</li>
<li><b>Tableau à télécharger</b> — chaque offre avec boutique, pays, prix, ancien prix, stock et date de relevé.</li></ul>
<h2>Tarifs</h2>
<div class="tiers">
<div class="card"><h3>Marque</h3><div class="p">199 €<span class="mut"> /mois</span></div><span class="mut">1 marque · tous nos pays de l’UE · rapport hebdomadaire + tableau</span></div>
<div class="card"><h3>Portefeuille</h3><div class="p">399 €<span class="mut"> /mois</span></div><span class="mut">Jusqu’à 3 marques · hebdomadaire · alerte e-mail quand un produit baisse de plus de 20 %</span></div>
<div class="card"><h3>Distributeur</h3><div class="p">599 €<span class="mut"> /mois</span></div><span class="mut">Jusqu’à 10 marques · tout ce qui précède · export complet de toutes les offres</span></div>
</div>
<p class="mut">Le premier rapport est gratuit. Mensuel, résiliable à tout moment.</p>
<h2>Comment ça marche</h2><ol>
<li>Envoyez-nous le nom de votre marque et les pays qui vous intéressent.</li>
<li>Sous 2 jours ouvrés, vous recevez un rapport gratuit établi à partir des données déjà collectées.</li>
<li>S’il vous est utile, choisissez une formule : le rapport arrive alors chaque semaine.</li></ol>
<h2>Bon à savoir</h2><ul>
<li><b>Uniquement des prix publics.</b> Nous lisons ce que voit tout visiteur. Nous ne nous connectons jamais, ne contournons aucune protection anti-robots et respectons robots.txt. <a href="/bot/">À propos de notre robot</a> (en anglais).</li>
<li><b>De la visibilité, pas de prix imposés.</b> Le droit européen de la concurrence interdit aux marques d’imposer les prix de revente. Le rapport montre où en sont vos produits ; ce que vous en faites reste dans le cadre de la loi.</li>
<li><b>Votre catégorie manque ?</b> Écrivez-nous : nous ajoutons des catégories sur demande.</li></ul>'''),
 'es': ('Para marcas — EU Price Index', 'Vea cómo cada tienda online de la UE pone precio a sus productos: informe semanal, primer informe gratis, desde 199 €/mes.', '''<h1>Vea a qué precio vende Europa su marca</h1>
<p><b>Cada semana: sus productos en cada tienda online que seguimos, la diferencia de precio entre tiendas para el mismo producto, los descuentos y el nivel de precios por país.</b></p>
<p>Leemos los precios públicos de tiendas online de toda la UE y emparejamos el mismo producto por código de barras o por nombre y tamaño. Solo en belleza, 16 de diciembre de 2026: 378 tiendas en 20 países de la UE. No hay nada que configurar: los datos ya están recogidos. <a href="{SAMPLE}">Ver un informe de ejemplo →</a></p>
<p><a class="cta" href="MAIL">Pedir un informe gratis para su marca</a></p>
<h2>Qué incluye el informe</h2><ul>
<li><b>Cobertura</b>: cuántas tiendas y países venden sus productos y cuántas ofertas hay en stock.</li>
<li><b>Mismo producto, distinto precio</b>: la tienda más barata y la más cara para cada producto vendido por 3 o más tiendas, y la diferencia entre ellas.</li>
<li><b>Niveles por país</b>: el precio habitual del mismo producto en cada país.</li>
<li><b>Descuentos</b>: porcentaje de ofertas mostradas «en oferta» y el descuento habitual.</li>
<li><b>Cambios</b>: qué se ha movido desde la semana pasada (a partir de la semana 2).</li>
<li><b>Tabla descargable</b>: cada oferta con tienda, país, precio, precio anterior, stock y fecha de comprobación.</li></ul>
<h2>Precios</h2>
<div class="tiers">
<div class="card"><h3>Marca</h3><div class="p">199 €<span class="mut"> /mes</span></div><span class="mut">1 marca · todos nuestros países de la UE · informe semanal + tabla</span></div>
<div class="card"><h3>Cartera</h3><div class="p">399 €<span class="mut"> /mes</span></div><span class="mut">Hasta 3 marcas · semanal · aviso por e-mail si un producto baja más de un 20 %</span></div>
<div class="card"><h3>Distribuidor</h3><div class="p">599 €<span class="mut"> /mes</span></div><span class="mut">Hasta 10 marcas · todo lo anterior · exportación completa de todas las ofertas</span></div>
</div>
<p class="mut">El primer informe es gratis. Mensual, cancelable en cualquier momento.</p>
<h2>Cómo funciona</h2><ol>
<li>Envíenos el nombre de su marca y los países que le interesan.</li>
<li>En 2 días laborables recibe un informe gratuito con los datos que ya tenemos.</li>
<li>Si le resulta útil, elija un plan: el informe llegará cada semana.</li></ol>
<h2>Conviene saber</h2><ul>
<li><b>Solo precios públicos.</b> Leemos lo que ve cualquier visitante. Nunca iniciamos sesión, nunca eludimos protecciones anti-bots y respetamos robots.txt. <a href="/bot/">Sobre nuestro rastreador</a> (en inglés).</li>
<li><b>Visibilidad, no fijación de precios.</b> El derecho de la competencia de la UE no permite a las marcas imponer precios de reventa. El informe muestra dónde están sus productos; lo que haga con él queda dentro de la ley.</li>
<li><b>¿Falta su categoría?</b> Escríbanos: añadimos categorías a petición.</li></ul>'''),
 'it': ('Per i marchi — EU Price Index', 'Scopri come ogni negozio online dell’UE prezza i tuoi prodotti: report settimanale, primo report gratuito, da 199 €/mese.', '''<h1>Scopri a che prezzo l’Europa vende il tuo marchio</h1>
<p><b>Ogni settimana: i tuoi prodotti in ogni negozio online che monitoriamo, la differenza di prezzo tra negozi per lo stesso prodotto, gli sconti e il livello dei prezzi per paese.</b></p>
<p>Leggiamo i prezzi pubblici dei negozi online in tutta l’UE e abbiniamo lo stesso prodotto tramite codice a barre o nome e formato. Solo nella bellezza, 16 dicembre 2026: 378 negozi in 20 paesi UE. Niente da configurare: i dati sono già raccolti. <a href="{SAMPLE}">Vedi un report di esempio →</a></p>
<p><a class="cta" href="MAIL">Richiedi un report gratuito per il tuo marchio</a></p>
<h2>Cosa contiene il report</h2><ul>
<li><b>Copertura</b>: quanti negozi e paesi vendono i tuoi prodotti e quante offerte sono disponibili.</li>
<li><b>Stesso prodotto, prezzo diverso</b>: il negozio più economico e quello più caro per ogni prodotto venduto da 3 o più negozi, e la differenza tra loro.</li>
<li><b>Livelli per paese</b>: il prezzo tipico dello stesso prodotto in ogni paese.</li>
<li><b>Sconti</b>: quota di offerte mostrate «in saldo» e sconto abituale.</li>
<li><b>Variazioni</b>: cosa è cambiato rispetto alla settimana scorsa (dalla seconda settimana).</li>
<li><b>Tabella scaricabile</b>: ogni offerta con negozio, paese, prezzo, prezzo precedente, disponibilità e data di rilevazione.</li></ul>
<h2>Prezzi</h2>
<div class="tiers">
<div class="card"><h3>Marchio</h3><div class="p">199 €<span class="mut"> /mese</span></div><span class="mut">1 marchio · tutti i nostri paesi UE · report settimanale + tabella</span></div>
<div class="card"><h3>Portafoglio</h3><div class="p">399 €<span class="mut"> /mese</span></div><span class="mut">Fino a 3 marchi · settimanale · avviso e-mail se un prodotto scende di oltre il 20%</span></div>
<div class="card"><h3>Distributore</h3><div class="p">599 €<span class="mut"> /mese</span></div><span class="mut">Fino a 10 marchi · tutto quanto sopra · esportazione completa di tutte le offerte</span></div>
</div>
<p class="mut">Il primo report è gratuito. Mensile, disdicibile in qualsiasi momento.</p>
<h2>Come funziona</h2><ol>
<li>Inviaci il nome del tuo marchio e i paesi che ti interessano.</li>
<li>Entro 2 giorni lavorativi ricevi un report gratuito basato sui dati che abbiamo già.</li>
<li>Se ti è utile, scegli un piano: il report arriverà ogni settimana.</li></ol>
<h2>Da sapere</h2><ul>
<li><b>Solo prezzi pubblici.</b> Leggiamo ciò che vede qualsiasi visitatore. Non accediamo mai con un account, non aggiriamo protezioni anti-bot e rispettiamo robots.txt. <a href="/bot/">Il nostro crawler</a> (in inglese).</li>
<li><b>Visibilità, non prezzi imposti.</b> Il diritto della concorrenza UE non consente ai marchi di imporre i prezzi di rivendita. Il report mostra dove si trovano i tuoi prodotti; ciò che ne fai resta nei limiti della legge.</li>
<li><b>Manca la tua categoria?</b> Scrivici: aggiungiamo categorie su richiesta.</li></ul>'''),
 'pl': ('Dla marek — EU Price Index', 'Zobacz, jak każdy sklep internetowy w UE wycenia Twoje produkty: cotygodniowy raport, pierwszy raport za darmo, od 199 €/miesiąc.', '''<h1>Zobacz, jak Europa wycenia Twoją markę</h1>
<p><b>Co tydzień: Twoje produkty w każdym śledzonym sklepie internetowym, różnica cen między sklepami dla tego samego produktu, rabaty i poziom cen według krajów.</b></p>
<p>Odczytujemy publiczne ceny sklepów internetowych w całej UE i łączymy ten sam produkt po kodzie kreskowym albo nazwie i wielkości opakowania. Same kosmetyki, 16 grudnia 2026: 378 sklepów w 20 krajach UE. Nic nie trzeba konfigurować — dane są już zebrane. <a href="{SAMPLE}">Zobacz przykładowy raport →</a></p>
<p><a class="cta" href="MAIL">Odbierz darmowy raport dla swojej marki</a></p>
<h2>Co zawiera raport</h2><ul>
<li><b>Zasięg</b> — ile sklepów i krajów sprzedaje Twoje produkty i ile ofert jest dostępnych.</li>
<li><b>Ten sam produkt, inna cena</b> — najtańszy i najdroższy sklep dla każdego produktu sprzedawanego przez 3+ sklepy oraz różnica między nimi.</li>
<li><b>Poziom cen w krajach</b> — typowa cena tego samego produktu w każdym kraju.</li>
<li><b>Rabaty</b> — udział ofert pokazanych jako „promocja” i typowy rabat.</li>
<li><b>Zmiany</b> — co się zmieniło od zeszłego tygodnia (od 2. tygodnia).</li>
<li><b>Tabela do pobrania</b> — każda oferta ze sklepem, krajem, ceną, ceną przed obniżką, dostępnością i datą sprawdzenia.</li></ul>
<h2>Cennik</h2>
<div class="tiers">
<div class="card"><h3>Marka</h3><div class="p">199 €<span class="mut"> /miesiąc</span></div><span class="mut">1 marka · wszystkie nasze kraje UE · raport tygodniowy + tabela</span></div>
<div class="card"><h3>Portfel</h3><div class="p">399 €<span class="mut"> /miesiąc</span></div><span class="mut">Do 3 marek · co tydzień · powiadomienie e-mail, gdy cena produktu spadnie o ponad 20%</span></div>
<div class="card"><h3>Dystrybutor</h3><div class="p">599 €<span class="mut"> /miesiąc</span></div><span class="mut">Do 10 marek · wszystko powyżej · pełny eksport wszystkich ofert</span></div>
</div>
<p class="mut">Pierwszy raport jest darmowy. Rozliczenie miesięczne, rezygnacja w każdej chwili.</p>
<h2>Jak to działa</h2><ol>
<li>Wyślij nam nazwę marki i kraje, które Cię interesują.</li>
<li>W ciągu 2 dni roboczych otrzymasz darmowy raport z danych, które już mamy.</li>
<li>Jeśli się przyda, wybierz plan — raport będzie przychodził co tydzień.</li></ol>
<h2>Warto wiedzieć</h2><ul>
<li><b>Tylko publiczne ceny.</b> Odczytujemy to, co widzi każdy odwiedzający. Nigdy się nie logujemy, nie obchodzimy zabezpieczeń przed botami i przestrzegamy robots.txt. <a href="/bot/">O naszym robocie</a> (po angielsku).</li>
<li><b>Przejrzystość, nie narzucanie cen.</b> Prawo konkurencji UE nie pozwala markom narzucać cen odsprzedaży. Raport pokazuje, gdzie są Twoje produkty; to, co z nim zrobisz, pozostaje w granicach prawa.</li>
<li><b>Brakuje Twojej kategorii?</b> Napisz do nas — dodajemy kategorie na życzenie.</li></ul>'''),
}

# ---------------- sample report ----------------
def _sample(L):
    rows = ''.join(f'<tr><td>{p}</td><td class="n">{s}</td><td class="n">{lo}</td><td class="n">{hi}</td><td class="n">{g}</td></tr>'
                   for p, s, lo, hi, g in zip(L['prods'], [3, 3, 3, 3, 5, 3],
                                              ['19.49 (DE)', '5.14 (DE)', '28.49 (DE)', '23.19 (DE)', '21.49 (DE)', '54.99 (DE)'],
                                              ['35.49 (FR)', '8.49 (FR)', '46.99 (FR)', '37.29 (FR)', '32.99 (FR)', '78.99 (FR)'],
                                              ['+82%', '+65%', '+65%', '+61%', '+54%', '+44%']))
    return f'''<h1>{L["h1"]}</h1>
<p class="mut">{L["meta"]}</p>
<p><b>{L["lead"]}</b></p>
<h2>{L["h_cov"]}</h2><p>{L["cov"]}</p>
<h2>{L["h_gap"]}</h2><p>{L["gap"]}</p>
<div class="wrap"><table><tr>{"".join(("<th>" if i == 0 else "<th class=n>") + c + "</th>" for i, c in enumerate(L["cols"]))}</tr>{rows}</table></div>
<h2>{L["h_cc"]}</h2><p>{L["cc"]}</p>
<h2>{L["h_disc"]}</h2><p>{L["disc"]}</p>
<h2>{L["h_match"]}</h2><p>{L["match"]}</p>
<p><a class="cta" href="{{BRANDS}}">{L["cta"]}</a></p>'''

SR = {
 'en': dict(title='Sample brand report — EU Price Index', desc='An anonymised example of the weekly EU brand price report: shops, countries, price gaps and discounts for one pet-food brand.',
   h1='Sample report: a European pet-food brand', meta='Anonymised example · data collected 7 December 2026 · in-stock offers only · shops are not named.',
   lead='The same product is typically 29% dearer in the most expensive shop than in the cheapest, and 20% dearer in France than in Germany.',
   h_cov='1. Coverage', cov='1,318 in-stock offers · 11 online pet shops · 4 countries (Germany 4 shops, France 2, Italy 2, Poland 3). 43 products are sold by 3+ euro shops — enough to compare like for like.',
   h_gap='2. Same product, different price', gap='For 47% of these products the gap between the cheapest and the most expensive shop is above 30%.',
   cols=['Product', 'Shops', 'Cheapest €', 'Dearest €', 'Gap'],
   prods=['Senior outdoor-cat food, 2 kg', 'Neutered-cat food, 400 g', 'Senior indoor-cat food, 3.5 kg', 'Breed cat food (adult), 2 kg', 'Sensitive cat food, 2 kg', 'Giant-breed dog food (adult), 12 kg'],
   h_cc='3. Country levels', cc='Cheapest offer of the same product in each country, compared with Germany: France +20% (121 products), Italy −2% (15 products). Polish shops price in złoty and are compared only with each other.',
   h_disc='4. Discounting', disc='8% of offers show a crossed-out "was" price; the usual shown discount is 12%.',
   h_match='How products are matched', match='By barcode where the shop publishes it; otherwise by product line, pack size and flavour words in 8 languages. A random sample of matches is checked by hand.',
   cta='Get this report for your brand — first one free'),
 'de': dict(title='Beispielbericht — EU Price Index', desc='Anonymisiertes Beispiel des wöchentlichen EU-Markenpreisberichts: Shops, Länder, Preisabstände und Rabatte einer Tiernahrungsmarke.',
   h1='Beispielbericht: eine europäische Tiernahrungsmarke', meta='Anonymisiertes Beispiel · Daten vom 7. Dezember 2026 · nur lieferbare Angebote · Shops werden nicht genannt.',
   lead='Dasselbe Produkt ist im teuersten Shop typischerweise 29 % teurer als im günstigsten – und in Frankreich 20 % teurer als in Deutschland.',
   h_cov='1. Abdeckung', cov='1.318 lieferbare Angebote · 11 Onlineshops für Tierbedarf · 4 Länder (Deutschland 4 Shops, Frankreich 2, Italien 2, Polen 3). 43 Produkte werden von 3+ Euro-Shops geführt – genug für einen direkten Vergleich.',
   h_gap='2. Gleiches Produkt, anderer Preis', gap='Bei 47 % dieser Produkte liegt der Abstand zwischen günstigstem und teuerstem Shop über 30 %.',
   cols=['Produkt', 'Shops', 'Günstigster €', 'Teuerster €', 'Abstand'],
   prods=['Katzenfutter Senior Freigänger, 2 kg', 'Futter für kastrierte Katzen, 400 g', 'Katzenfutter Senior Wohnung, 3,5 kg', 'Rassekatzenfutter (adult), 2 kg', 'Katzenfutter sensitiv, 2 kg', 'Hundefutter Riesenrassen (adult), 12 kg'],
   h_cc='3. Preisniveau nach Land', cc='Günstigstes Angebot desselben Produkts je Land im Vergleich zu Deutschland: Frankreich +20 % (121 Produkte), Italien −2 % (15 Produkte). Polnische Shops preisen in Złoty und werden nur untereinander verglichen.',
   h_disc='4. Rabatte', disc='8 % der Angebote zeigen einen Streichpreis; der übliche angezeigte Nachlass beträgt 12 %.',
   h_match='Wie Produkte zugeordnet werden', match='Über den Barcode, wo der Shop ihn veröffentlicht; sonst über Produktlinie, Packungsgröße und Sortenbezeichnung in 8 Sprachen. Eine Stichprobe der Zuordnungen wird von Hand geprüft.',
   cta='Diesen Bericht für Ihre Marke – der erste ist kostenlos'),
 'fr': dict(title='Exemple de rapport — EU Price Index', desc='Exemple anonymisé du rapport hebdomadaire des prix d’une marque d’alimentation animale : boutiques, pays, écarts de prix et remises.',
   h1='Exemple de rapport : une marque européenne d’alimentation animale', meta='Exemple anonymisé · données du 7 décembre 2026 · offres en stock uniquement · les boutiques ne sont pas nommées.',
   lead='Un même produit coûte en général 29 % de plus dans la boutique la plus chère que dans la moins chère, et 20 % de plus en France qu’en Allemagne.',
   h_cov='1. Couverture', cov='1 318 offres en stock · 11 animaleries en ligne · 4 pays (Allemagne 4 boutiques, France 2, Italie 2, Pologne 3). 43 produits sont vendus par 3 boutiques en euros ou plus — assez pour comparer à l’identique.',
   h_gap='2. Même produit, prix différent', gap='Pour 47 % de ces produits, l’écart entre la boutique la moins chère et la plus chère dépasse 30 %.',
   cols=['Produit', 'Boutiques', 'Moins cher €', 'Plus cher €', 'Écart'],
   prods=['Croquettes chat senior d’extérieur, 2 kg', 'Croquettes chat stérilisé, 400 g', 'Croquettes chat senior d’intérieur, 3,5 kg', 'Croquettes chat de race (adulte), 2 kg', 'Croquettes chat sensible, 2 kg', 'Croquettes chien géant (adulte), 12 kg'],
   h_cc='3. Niveaux par pays', cc='Offre la moins chère d’un même produit dans chaque pays, comparée à l’Allemagne : France +20 % (121 produits), Italie −2 % (15 produits). Les boutiques polonaises affichent leurs prix en złotys et ne sont comparées qu’entre elles.',
   h_disc='4. Remises', disc='8 % des offres affichent un prix barré ; la remise habituelle affichée est de 12 %.',
   h_match='Comment les produits sont rapprochés', match='Par code-barres lorsque la boutique le publie ; sinon par gamme, contenance et saveur, en 8 langues. Un échantillon aléatoire des rapprochements est vérifié à la main.',
   cta='Recevoir ce rapport pour votre marque — le premier est gratuit'),
 'es': dict(title='Informe de ejemplo — EU Price Index', desc='Ejemplo anónimo del informe semanal de precios de una marca de comida para mascotas: tiendas, países, diferencias de precio y descuentos.',
   h1='Informe de ejemplo: una marca europea de comida para mascotas', meta='Ejemplo anónimo · datos del 7 de diciembre de 2026 · solo ofertas en stock · no se nombran las tiendas.',
   lead='El mismo producto suele costar un 29 % más en la tienda más cara que en la más barata, y un 20 % más en Francia que en Alemania.',
   h_cov='1. Cobertura', cov='1.318 ofertas en stock · 11 tiendas online de mascotas · 4 países (Alemania 4 tiendas, Francia 2, Italia 2, Polonia 3). 43 productos se venden en 3 o más tiendas en euros: suficiente para comparar el mismo producto.',
   h_gap='2. Mismo producto, distinto precio', gap='En el 47 % de estos productos la diferencia entre la tienda más barata y la más cara supera el 30 %.',
   cols=['Producto', 'Tiendas', 'Más barata €', 'Más cara €', 'Diferencia'],
   prods=['Pienso gato sénior de exterior, 2 kg', 'Pienso gato esterilizado, 400 g', 'Pienso gato sénior de interior, 3,5 kg', 'Pienso gato de raza (adulto), 2 kg', 'Pienso gato sensible, 2 kg', 'Pienso perro raza gigante (adulto), 12 kg'],
   h_cc='3. Niveles por país', cc='Oferta más barata del mismo producto en cada país, comparada con Alemania: Francia +20 % (121 productos), Italia −2 % (15 productos). Las tiendas polacas venden en esloti y solo se comparan entre sí.',
   h_disc='4. Descuentos', disc='El 8 % de las ofertas muestra un precio tachado; el descuento habitual mostrado es del 12 %.',
   h_match='Cómo se emparejan los productos', match='Por código de barras cuando la tienda lo publica; si no, por línea de producto, tamaño del envase y sabor en 8 idiomas. Una muestra aleatoria de emparejamientos se revisa a mano.',
   cta='Obtenga este informe para su marca: el primero es gratis'),
 'it': dict(title='Report di esempio — EU Price Index', desc='Esempio anonimo del report settimanale dei prezzi di un marchio di alimenti per animali: negozi, paesi, differenze di prezzo e sconti.',
   h1='Report di esempio: un marchio europeo di alimenti per animali', meta='Esempio anonimo · dati del 7 dicembre 2026 · solo offerte disponibili · i negozi non sono indicati.',
   lead='Lo stesso prodotto costa di solito il 29% in più nel negozio più caro rispetto al più economico, e il 20% in più in Francia che in Germania.',
   h_cov='1. Copertura', cov='1.318 offerte disponibili · 11 negozi online per animali · 4 paesi (Germania 4 negozi, Francia 2, Italia 2, Polonia 3). 43 prodotti sono venduti da 3 o più negozi in euro: abbastanza per un confronto diretto.',
   h_gap='2. Stesso prodotto, prezzo diverso', gap='Per il 47% di questi prodotti la differenza tra il negozio più economico e il più caro supera il 30%.',
   cols=['Prodotto', 'Negozi', 'Più economico €', 'Più caro €', 'Differenza'],
   prods=['Crocchette gatto senior outdoor, 2 kg', 'Crocchette gatto sterilizzato, 400 g', 'Crocchette gatto senior indoor, 3,5 kg', 'Crocchette gatto di razza (adulto), 2 kg', 'Crocchette gatto sensibile, 2 kg', 'Crocchette cane taglia gigante (adulto), 12 kg'],
   h_cc='3. Livelli per paese', cc='Offerta più economica dello stesso prodotto in ogni paese, rispetto alla Germania: Francia +20% (121 prodotti), Italia −2% (15 prodotti). I negozi polacchi vendono in złoty e sono confrontati solo tra loro.',
   h_disc='4. Sconti', disc='L’8% delle offerte mostra un prezzo barrato; lo sconto abituale mostrato è del 12%.',
   h_match='Come vengono abbinati i prodotti', match='Tramite codice a barre quando il negozio lo pubblica; altrimenti per linea di prodotto, formato e gusto in 8 lingue. Un campione casuale degli abbinamenti viene controllato a mano.',
   cta='Ricevi questo report per il tuo marchio: il primo è gratuito'),
 'pl': dict(title='Przykładowy raport — EU Price Index', desc='Zanonimizowany przykład cotygodniowego raportu cen marki karmy dla zwierząt: sklepy, kraje, różnice cen i rabaty.',
   h1='Przykładowy raport: europejska marka karmy dla zwierząt', meta='Zanonimizowany przykład · dane z 7 grudnia 2026 · tylko dostępne oferty · sklepy nie są wymienione.',
   lead='Ten sam produkt jest zwykle o 29% droższy w najdroższym sklepie niż w najtańszym i o 20% droższy we Francji niż w Niemczech.',
   h_cov='1. Zasięg', cov='1318 dostępnych ofert · 11 sklepów zoologicznych online · 4 kraje (Niemcy 4 sklepy, Francja 2, Włochy 2, Polska 3). 43 produkty sprzedają co najmniej 3 sklepy w euro — wystarczy do porównania tego samego produktu.',
   h_gap='2. Ten sam produkt, inna cena', gap='Dla 47% tych produktów różnica między najtańszym a najdroższym sklepem przekracza 30%.',
   cols=['Produkt', 'Sklepy', 'Najtaniej €', 'Najdrożej €', 'Różnica'],
   prods=['Karma dla starszych kotów wychodzących, 2 kg', 'Karma dla kotów kastrowanych, 400 g', 'Karma dla starszych kotów domowych, 3,5 kg', 'Karma dla kotów rasowych (dorosłe), 2 kg', 'Karma dla kotów wrażliwych, 2 kg', 'Karma dla psów ras olbrzymich (dorosłe), 12 kg'],
   h_cc='3. Poziom cen w krajach', cc='Najtańsza oferta tego samego produktu w każdym kraju w porównaniu z Niemcami: Francja +20% (121 produktów), Włochy −2% (15 produktów). Polskie sklepy podają ceny w złotych i są porównywane tylko między sobą.',
   h_disc='4. Rabaty', disc='8% ofert pokazuje przekreśloną cenę; typowy pokazywany rabat to 12%.',
   h_match='Jak dopasowujemy produkty', match='Po kodzie kreskowym, gdy sklep go publikuje; w przeciwnym razie po linii produktu, gramaturze i smaku w 8 językach. Losowa próbka dopasowań jest sprawdzana ręcznie.',
   cta='Odbierz taki raport dla swojej marki — pierwszy za darmo'),
}

# ---------------- partners ----------------
PA = {
 'en': ('Partner with us — EU Price Index', 'Work with EU Price Index: brand price reports, data partnerships and clearly labelled sponsorship. Sponsors never change our numbers.',
        ['Partner with us', 'Three ways to work with EU Price Index.', 'Brands and distributors',
         'A weekly report on how online shops across the EU price your products. First report free, then from €199/month.', 'Details', 'Sample report',
         'Shops and data partners', 'Share a product feed or API access and we read your catalogue in the way you prefer, instead of crawling pages. Our crawler is listed at <a href="/bot/">/bot/</a>; you can limit or block it in robots.txt.',
         'Sponsors', 'A highlighted card for your shop on a public index page, or a guide on our site — always labelled "Sponsored". Sponsors never change our numbers: prices and rankings are calculated the same way for every shop. See the <a href="/editorial-policy/">editorial policy</a>.',
         'Contact', 'Email <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a> — we reply within 2 working days.']),
 'de': ('Partner werden — EU Price Index', 'Zusammenarbeit mit EU Price Index: Markenpreisberichte, Datenpartnerschaften und klar gekennzeichnetes Sponsoring.',
        ['Partner werden', 'Drei Wege der Zusammenarbeit mit EU Price Index.', 'Marken und Distributoren',
         'Ein wöchentlicher Bericht darüber, wie Onlineshops in der EU Ihre Produkte bepreisen. Erster Bericht kostenlos, danach ab 199 €/Monat.', 'Details', 'Beispielbericht',
         'Shops und Datenpartner', 'Stellen Sie einen Produktfeed oder API-Zugang bereit – dann lesen wir Ihren Katalog auf die von Ihnen gewünschte Weise statt Seiten zu crawlen. Unser Crawler ist unter <a href="/bot/">/bot/</a> beschrieben; Sie können ihn per robots.txt begrenzen oder sperren.',
         'Sponsoren', 'Eine hervorgehobene Karte für Ihren Shop auf einer öffentlichen Indexseite oder ein Ratgeber auf unserer Website – immer als „Sponsored“ gekennzeichnet. Sponsoren ändern unsere Zahlen nie: Preise und Rangfolgen werden für jeden Shop gleich berechnet. Siehe <a href="/editorial-policy/">Redaktionsrichtlinie</a> (Englisch).',
         'Kontakt', 'E-Mail an <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a> – wir antworten innerhalb von 2 Werktagen.']),
 'fr': ('Devenir partenaire — EU Price Index', 'Travailler avec EU Price Index : rapports de prix pour les marques, partenariats de données et sponsoring clairement signalé.',
        ['Devenir partenaire', 'Trois façons de travailler avec EU Price Index.', 'Marques et distributeurs',
         'Un rapport hebdomadaire sur les prix de vos produits dans les boutiques en ligne de l’UE. Premier rapport gratuit, puis à partir de 199 €/mois.', 'Détails', 'Exemple de rapport',
         'Boutiques et partenaires de données', 'Partagez un flux produits ou un accès API : nous lisons votre catalogue de la façon qui vous convient, au lieu de parcourir les pages. Notre robot est décrit sur <a href="/bot/">/bot/</a> ; vous pouvez le limiter ou le bloquer dans robots.txt.',
         'Sponsors', 'Une carte mise en avant pour votre boutique sur une page d’indice publique, ou un guide sur notre site — toujours signalés « Sponsorisé ». Les sponsors ne modifient jamais nos chiffres : prix et classements sont calculés de la même façon pour toutes les boutiques. Voir la <a href="/editorial-policy/">charte éditoriale</a> (en anglais).',
         'Contact', 'Écrivez à <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a> — réponse sous 2 jours ouvrés.']),
 'es': ('Colabore con nosotros — EU Price Index', 'Trabaje con EU Price Index: informes de precios para marcas, acuerdos de datos y patrocinio claramente señalado.',
        ['Colabore con nosotros', 'Tres formas de trabajar con EU Price Index.', 'Marcas y distribuidores',
         'Un informe semanal sobre cómo las tiendas online de la UE ponen precio a sus productos. Primer informe gratis, después desde 199 €/mes.', 'Detalles', 'Informe de ejemplo',
         'Tiendas y socios de datos', 'Comparta un feed de productos o acceso por API y leeremos su catálogo como usted prefiera, en lugar de rastrear páginas. Nuestro rastreador se describe en <a href="/bot/">/bot/</a>; puede limitarlo o bloquearlo en robots.txt.',
         'Patrocinadores', 'Una tarjeta destacada para su tienda en una página de índice pública o una guía en nuestro sitio, siempre marcadas como «Patrocinado». Los patrocinadores nunca cambian nuestras cifras: precios y clasificaciones se calculan igual para todas las tiendas. Vea la <a href="/editorial-policy/">política editorial</a> (en inglés).',
         'Contacto', 'Escriba a <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a>: respondemos en 2 días laborables.']),
 'it': ('Collabora con noi — EU Price Index', 'Lavora con EU Price Index: report sui prezzi per i marchi, partnership sui dati e sponsorizzazioni chiaramente indicate.',
        ['Collabora con noi', 'Tre modi per lavorare con EU Price Index.', 'Marchi e distributori',
         'Un report settimanale su come i negozi online dell’UE prezzano i tuoi prodotti. Primo report gratuito, poi da 199 €/mese.', 'Dettagli', 'Report di esempio',
         'Negozi e partner per i dati', 'Condividi un feed prodotti o un accesso API e leggeremo il tuo catalogo nel modo che preferisci, invece di scansionare le pagine. Il nostro crawler è descritto su <a href="/bot/">/bot/</a>; puoi limitarlo o bloccarlo in robots.txt.',
         'Sponsor', 'Una scheda in evidenza per il tuo negozio su una pagina di indice pubblica, o una guida sul nostro sito, sempre indicate come «Sponsorizzato». Gli sponsor non cambiano mai i nostri numeri: prezzi e classifiche sono calcolati allo stesso modo per ogni negozio. Vedi le <a href="/editorial-policy/">linee editoriali</a> (in inglese).',
         'Contatti', 'Scrivi a <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a>: rispondiamo entro 2 giorni lavorativi.']),
 'pl': ('Współpraca — EU Price Index', 'Współpraca z EU Price Index: raporty cen dla marek, partnerstwa danych i wyraźnie oznaczony sponsoring.',
        ['Współpraca', 'Trzy sposoby współpracy z EU Price Index.', 'Marki i dystrybutorzy',
         'Cotygodniowy raport o tym, jak sklepy internetowe w UE wyceniają Twoje produkty. Pierwszy raport za darmo, potem od 199 €/miesiąc.', 'Szczegóły', 'Przykładowy raport',
         'Sklepy i partnerzy danych', 'Udostępnij feed produktowy lub dostęp do API, a będziemy odczytywać Twój katalog w preferowany przez Ciebie sposób zamiast przeglądać strony. Nasz robot jest opisany na <a href="/bot/">/bot/</a>; możesz go ograniczyć lub zablokować w robots.txt.',
         'Sponsorzy', 'Wyróżniona karta Twojego sklepu na publicznej stronie indeksu lub poradnik na naszej stronie — zawsze oznaczone jako „Sponsorowane”. Sponsorzy nigdy nie zmieniają naszych liczb: ceny i rankingi liczymy tak samo dla każdego sklepu. Zobacz <a href="/editorial-policy/">zasady redakcyjne</a> (po angielsku).',
         'Kontakt', 'Napisz na <a href="mailto:partners@eupriceindex.com">partners@eupriceindex.com</a> — odpowiadamy w ciągu 2 dni roboczych.']),
}


def partners(lang):
    t, d, s = PA[lang]
    body = (f'<h1>{s[0]}</h1>\n<p><b>{s[1]}</b></p>\n<h2>{s[2]}</h2>\n<p>{s[3]} <a href="{{BRANDS}}">{s[4]}</a> · <a href="{{SAMPLE}}">{s[5]}</a>.</p>\n'
            f'<h2>{s[6]}</h2>\n<p>{s[7]}</p>\n<h2>{s[8]}</h2>\n<p>{s[9]}</p>\n<h2>{s[10]}</h2>\n<p>{s[11]}</p>')
    return t, d, body


PAGES = {
    'home': home,
    'brands': lambda l: (BR[l][0], BR[l][1], BR[l][2].replace('MAIL', MAIL.replace('&', '&amp;'))),
    'sample-report': lambda l: (SR[l]['title'], SR[l]['desc'], _sample(SR[l])),
    'partners': partners,
}
