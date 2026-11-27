ADS = {
 "Außenanlagen / GaLaBau → /aussenanlagen-galabau/": {
  "H": ["Garten- & Landschaftsbau","GaLaBau aus Bad Berka","Außenanlagen aus einer Hand",
        "Pflaster, Terrasse & Mauern","Mit eigenem Bagger & Team","Für Erfurt, Weimar & Jena",
        "Komplette Außenanlagen","Besichtigung vor Ort","Transparentes Angebot",
        "Ein fester Ansprechpartner","Einfahrten & Stützwände","Bauservice Craig",
        "Jetzt Projekt anfragen","Vom Aushub bis zur Fläche","Eigenes Team statt Subs"],
  "D": ["Pflaster, Terrassen, Stützwände und Erdarbeiten mit eigenem Team und eigenem Bagger.",
        "Ihre komplette Außenanlage aus einer Hand. Besichtigung vor Ort, transparentes Angebot.",
        "Bauunternehmen aus Bad Berka mit DEKRA-zertifiziertem Sachverständigen im Team.",
        "Für Erfurt, Weimar, Jena und Umgebung. Jetzt Projekt anfragen."]},
 "Außenanlagen / Pflaster & Terrasse → /aussenanlagen-galabau/": {
  "H": ["Pflasterarbeiten vom Profi","Einfahrt pflastern lassen","Terrassen aus Stein & WPC",
        "Pflaster & Terrassen","Mit eigenem Bagger & Team","Für Erfurt, Weimar & Jena",
        "Sauberer Unterbau","Richtiges Gefälle & Abfluss","Besichtigung vor Ort",
        "Transparentes Angebot","Ein fester Ansprechpartner","Bauservice Craig",
        "Jetzt Projekt anfragen","Höfe, Wege & Stellplätze","Terrasse bauen lassen"],
  "D": ["Einfahrten, Höfe und Terrassen mit tragfähigem Unterbau und sauberer Entwässerung.",
        "Terrassen aus Keramik, Naturstein, Betonplatten oder WPC, passend zu Haus und Garten.",
        "Eigenes Team, eigener Bagger, ein Ansprechpartner. Besichtigung vor Ort.",
        "Bauunternehmen aus Bad Berka für Erfurt, Weimar, Jena und Umgebung."]},
 "Poolbau → /poolbau/": {
  "H": ["Poolbau in Thüringen","Pool bauen lassen","Massivpool aus einer Hand",
        "Vom Aushub bis zum Becken","Poolbau aus Bad Berka","Für Erfurt, Weimar & Jena",
        "Mit eigenem Bagger","Solider Poolrohbau","Technik über Fachpartner",
        "Ein fester Ansprechpartner","Besichtigung vor Ort","Bauservice Craig",
        "Jetzt Pool anfragen","Pool inkl. Poolumfeld","Planung bis Übergabe"],
  "D": ["Aushub, Bodenplatte, Becken und Drainage mit eigenem Team. Technik über Fachpartner.",
        "Ihr Pool aus einer Hand: ein Ansprechpartner vom ersten Spatenstich bis zur Übergabe.",
        "Ein Pool ist nur so gut wie sein Rohbau. Wir bauen ihn solide und sauber gegründet.",
        "Jetzt für die Saison planen. Besichtigung vor Ort in Erfurt, Weimar, Jena."]},
 "Sanierung → /sanierung-modernisierung/": {
  "H": ["Sanierung in Thüringen","Altbausanierung","Kernsanierung aus einer Hand",
        "Haus komplett sanieren","Fassadensanierung","Für Erfurt, Weimar & Jena",
        "Erst Ursache, dann Fläche","DEKRA-Sachverständiger","Ein fester Ansprechpartner",
        "Besichtigung vor Ort","Transparentes Angebot","Bauservice Craig",
        "Jetzt Sanierung anfragen","Eigenes Team statt Subs","Innen und außen saniert"],
  "D": ["Komplettsanierung, Fassade, Innenausbau und Bäder aus einer Hand. Mit eigenem Team.",
        "Marvin Craig ist DEKRA-zertifizierter Sachverständiger für Bauschäden.",
        "Wir beheben erst die Ursache, dann die Oberfläche. Für ein dauerhaftes Ergebnis.",
        "Bauunternehmen aus Bad Berka für Erfurt, Weimar, Jena. Besichtigung vor Ort."]},
 "Badsanierung → /badsanierung/": {
  "H": ["Badsanierung aus einer Hand","Bad komplett sanieren","Badsanierung in Thüringen",
        "Ein Ansprechpartner","Statt fünf Firmen","Für Erfurt, Weimar & Jena",
        "Vom Rückbau bis zur Fuge","Barrierearm planen","Sanitär koordiniert",
        "Besichtigung vor Ort","Transparentes Angebot","Bauservice Craig",
        "Jetzt Bad anfragen","Abdichtung & Fliesen","Ihr neues Bad"],
  "D": ["Rückbau, Trockenbau, Abdichtung und Fliesen. Sanitär und Elektro koordinieren wir.",
        "Ein Ansprechpartner statt fünf Firmen. Wir planen und steuern Ihr neues Bad.",
        "Auch barrierearm. Was in Ihrem Bad möglich ist, prüfen wir vor Ort.",
        "Bauunternehmen aus Bad Berka für Erfurt, Weimar, Jena und Umgebung."]},
 "Firmenname → Startseite": {
  "H": ["Bauservice Craig","Bauservice Craig Bad Berka","Offizielle Website",
        "Bauen. Begleiten. Bewerten.","Ihr Bauunternehmen","Jetzt Projekt anfragen",
        "Außenanlagen, Pool, Sanierung","Mo bis Fr 8 bis 18 Uhr"],
  "D": ["Bauunternehmen aus Bad Berka: Außenanlagen, Poolbau, Sanierung und Badsanierung.",
        "Mit DEKRA-zertifiziertem Sachverständigen. Für Erfurt, Weimar, Jena und Thüringen."]},
}
import re
bad=False
for g,a in ADS.items():
    for k,lim in (("H",30),("D",90)):
        for t in a[k]:
            if len(t)>lim or re.search('[–—]',t): print("!!",g,k,len(t),t); bad=True
print("OK" if not bad else "FIX")
