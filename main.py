# ==========================================
# IMPORTUL LIBRĂRIILOR
# ==========================================

import pandas as pd  # Importă librăria Pandas (pentru tabele) și îi dă numele 'pd'
import plotly.express as px  # Importă modulul Express din Plotly (pentru grafice) și îi dă numele 'px'

# ==========================================
# CERINȚA 1: Citirea datelor și statistici
# ==========================================

# Încarcă fișierul CSV de pe disc și îl salvează în variabila 'date' ca un tabel (DataFrame)
date = pd.read_csv('date_emisii.csv')

# Afișează în fereastra de consolă un text pentru claritate
print("--- Primele 5 rânduri din tabel ---")

# Extrage și printează primele 5 rânduri din tabel pentru a verifica structura coloanelor
print(date.head(5))

# Afișează un text pe o linie nouă
print("\n--- Statistica generală a datelor ---")

# Calculează și printează indicatori statistici (medie, minim, maxim, count) pentru coloanele numerice
print(date.describe())

# ==========================================
# PREGĂTIRE DATE (Transformarea structurii tabelului)
# ==========================================

# Generează o listă cu anii de la 2000 la 2020 sub formă de text: ['2000', '2001', ..., '2020']
# Folosește 'range(2000, 2021)' deoarece în Python limita superioară nu se include (se oprește la 2020)
ani = [str(an) for an in range(2000, 2021)]

# Transformă tabelul din format de pe orizontală pe verticală
date_tabel = pd.melt(
    date,  # Specifică tabelul sursă care urmează să fie reorganizat
    id_vars=['Area', 'Item', 'Element', 'Unit'],  # Coloanele care rămân fixe, ca identificatori
    value_vars=ani,  # Coloanele cu ani care vor fi mutate de pe orizontală pe verticală
    var_name='An',  # Coloană nouă pentru ani (2000, 2001 etc.)
    value_name='Emisii'  # Coloană nouă pentru emisii
)

# Convertește valorile din coloana 'Emisii' în numere int/float, deoarece inițial pot fi citite ca text
# Parametrul errors='coerce' transformă automat orice celulă cu text greșit sau goală în NaN (valoare nulă), prevenind blocarea codului
date_tabel['Emisii'] = pd.to_numeric(date_tabel['Emisii'], errors='coerce')

# ==========================================
# CERINȚA 2: Harta cu emisiile pe ani
# ==========================================

# Printează un mesaj în terminal pentru generarea hărții
print("\nSe generează harta... vă rugăm așteptați.")

# Construiește harta geografică interactivă de tip Choropleth (țări colorate în funcție de o valoare)
harta = px.choropleth(
    date_tabel,  # Indică tabelul din care se extrag informațiile pentru hartă
    locations="Area",  # Parametru fix: arată coloana din tabel care conține denumirile geografice ('Area')
    locationmode="country names",  # Parametru fix: îi spune lui Plotly că locațiile sunt scrise ca nume întregi de țări în engleză
    color="Emisii",  # Parametru fix: intensitatea culorii de pe hartă se modifică în funcție de valoarea din coloana 'Emisii'
    hover_name="Area",  # Parametru fix: setează numele țării din coloana 'Area' ca titlu în căsuța pop-up la trecerea mouse-ului
    animation_frame="An",  # Parametru fix: creează bara de animație cu buton de Play bazată pe valorile din coloana 'An'
    title="Evoluția emisiilor pe țări (2000-2020)",  # Setează titlul principal care apare deasupra hărții
    color_continuous_scale="Oranges"  # Setează paleta cromatică a hărții
)

# Deschide automat o filă nouă în browserul de internet și ne arată harta realizată
harta.show()

# ==========================================
# CERINȚA 3: Grafic în ordine descrescătoare
# ==========================================

# Printează un mesaj în terminal pentru cel de-al doilea grafic
print("\nSe generează graficul descrescător...")

# Grupează toate rândurile din tabel după coloana 'Area' și calculează suma (.sum()) emisiilor istorice globale
# .reset_index() transformă rezultatul înapoi într-un tabel cu coloane standard, nu doar un index simplu
date_sortate = date_tabel.groupby('Area')['Emisii'].sum().reset_index()

# Sortează tabelul în funcție de valorile din coloana 'Emisii'
# ascending=False ordonează descrescător
# .head(15) păstrează în final doar primele 15 rânduri din top (cele mai poluante 15 zone)
date_sortate = date_sortate.sort_values(by='Emisii', ascending=False).head(15)

# Construiește un grafic interactiv cu bare (Bar Chart)
grafic = px.bar(
    date_sortate,  # Specifică tabelul sortat de unde se preiau datele pentru cele 15 bare
    x='Area',  # Pune numele regiunilor/țărilor din coloana 'Area' pe axa orizontală X
    y='Emisii',  # Pune valorile numerice din coloana 'Emisii' pe axa verticală Y
    title='Top 15 regiuni/țări după volumul de emisii (Ordine Descrescătoare)',  # Setează titlul graficului cu bare
    color='Emisii',  # Colorează diferit fiecare bară în funcție axa Y
    color_continuous_scale="Viridis"  # Aplică paleta profesională Viridis (nuanțe de la violet închis la galben aprins)
)

# Deschide o a doua filă în browserul de internet pentru a afișa graficul cu bare
grafic.show()

# Afișează un mesaj final în terminal care confirmă că toate liniile de cod s-au executat
print("\nProgramele s-au rulat complet!")

#