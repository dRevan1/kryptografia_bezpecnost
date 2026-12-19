from hashlib import md5
from base64 import b64encode
from itertools import product
from string import ascii_lowercase, ascii_letters, digits
from concurrent.futures import ProcessPoolExecutor, as_completed
import os
#--------------------------------------
# zoznam mien z kalendára + zdrobneniny
#--------------------------------------
mena = """
alexandra,sandra,alexandrička,sandrička,karina,karinka,
daniela,danka,danielka,
drahoslav,drahoško,
andrea,andrejka,andi,artur,arturko,
antónia,tonka,tonička,
bohuslava,bohuslavka,atila,atilko,
severín,severinko,
alexej,alex,alexko,alexia,
daša,daška,dáša,dáška,
malvína,malvínka,
ernest,ernestko,ernestína,
rastislav,rasto,rastík,
radovan,radko,radovanček,radovana,
dobroslav,dobroško,dobroslava,
kristína,kristínka,kika,kris,
nataša,nataška,
bohdana,bohdanka,
mário,máro,mároško,
sára,sárka,zara,zarinka,
dalibor,dali,dálibor,
sebastián,sebo,sebi,sebinko,
fabián,fabko,
vincent,vincko,
zora,zorka,zoran,auróra,aurorka,
miloš,milko,
timotej,timo,timko,timon,tímea,timea,timejka,
gejza,gejzko,
tamara,tami,tamarka,
bohuš,bohusko,
alfonz,alfonzek,
gašpar,gaško,
ema,emka,emka,
emil,emko,emilka,
tatiana,táňa,tatiana,
erich,erik,eriko,erika,
blažej,blažko,
veronika,veronka,verča,
agáta,agatka,
dorota,dorka,dorotka,
vanda,vandka,
zoja,zojka,
zdeno,zdenko,ronald,rony,
gabriela,gabka,gabika,gabri,
dezider,dezi,
perla,perlička,
arpád,arpádko,
valentín,valentinko,valentino,
pravoslav,pravoško,
ida,idka,liana,lianka,
miloslava,mila,milka,
jaromír,jarko,jaromíra,
vlasta,vlastička,
livia,livi,lívka,aladár,
eleonóra,ela,eli,nora,
etela,etka,
roman,romanko,romana,romanka,
matej,matko,matúško,matiáš,matias,
frederik,fredo,freďo,frederika,
viktor,viki,viktorko,
alexander,alex,alexko,
zlatica,zlata,zlatka,
radomír,radko,
albín,albinko,
anežka,anezka,
bohumil,bohumilko,bohumila,
kazimír,kazko,
fridrich,friďo,
radoslav,rado,radko,radoslava,
tomáš,tomko,tomi,tomino,
alan,alanko,alana,
františka,francka,
branislav,brano,branko,bronislav,bruno,brunko,
angela,angelika,angie,
gregor,gregorko,
vlastimil,vlasto,letícia,letka,
matilda,matildka,
svetlana,svetluška,
boleslav,bolko,
ľubica,ľubka,
eduard,edo,edko,
jozef,jozko,jožko,
víťazoslav,víťo,
blahoslav,blahoslavko,
beňadik,benedikt,benko,
adrián,adko,adrianko,
gabriel,gabo,gabko,
marián,majo,majko,
emanuel,emko,manu,
alena,alenka,
soňa,soňka,
miroslav,miro,mirko,
vieroslava,viera,vierka,
benjamín,benko,benji,
hugo,hugko,
zita,zitka,
richard,rišo,richi,
izidor,izko,
miroslava,mirka,
irena,irenka,
zoltán,zoli,
albert,albertko,
milena,milka,milenka,
igor,igorko,
július,julo,julko,
estera,esterka,
aleš,aleško,
justín,justinko,justína,
fedor,fedko,
dana,danka,danuška,danica,
rudolf,rudo,rudko,
valér,valko,
jela,jelka,
marcel,marcelko,
ervín,ervinko,
slavomír,slavo,slavko,
vojtech,vojto,vojtko,
juraj,juro,jurko,
marek,marko,markoško,markus,
jaroslava,jarka,
jaroslav,jaro,jarko,
jarmila,jarka,milka,
leo,leonko,lea,leuška,
anastázia,stázka,stázia,
žigmund,žigo,
galina,galinka,
florián,florianko,
lesana,lesanka,lesia,
hermína,hermi,
monika,monča,moni,
ingrida,ingridka,
roland,rolko,
viktória,viki,viktorka,
blažena,blaženka,
pankrác,panko,
servác,servácko,
bonifác,bonifko,
žofia,sofia,sofinka,žofka,
svetozár,sveto,
gizela,gizelka,
viola,violka,
gertrúda,gertrúdka,
bernard,berni,
zina,zinka,
júlia,julča,julinka,juliána,juli,
rita,ritka,
želmíra,želmírka,
ela,elka,vanesa,vany,
urban,urbanko,
dušan,duško,
iveta,ivetka,
viliam,vilo,vilko,
vilma,vilmuška,
ferdinand,ferko,
petrana,petra,petruška,petronela,nela,nelka,
žaneta,žanetka,
oxana,oxi,xénia,xénka,
karolína,kája,karolka,kaja,
kevin,kevinko,
lenka,lenka,
laura,laurika,
norbert,noro,norko,
róbert,robo,robko,
medard,medko,
stanislava,stanka,
margaréta,margita,grétka,gréta,
jesika,jesi,
zlatko,zlatuško,
anton,tonko,tony,
vasil,vasko,
vít,vitko,
bianka,blanka,blanči,
adolf,adolko,
vratislav,vrato,
alfred,fredo,alfredko,
valéria,valka,
alojz,aloško,
paulína,paula,paulinka,pauli,pavla,pavlínka,
sidónia,sidónka,
ján,janko,
olívia,olivka,oli,tadeáš,tadeško,
adriána,adrianka,
ladislav,laco,ladko,ladislava,
beáta,bea,beatka,
peter,peťo,petko,petrík,
pavol,pali,palko,
petra,petka,
melánia,mela,
diana,didi,dianka,
berta,bertka,
miloslav,miloško,
prokop,prokopko,
cyril,cyrko,
metod,metodko,
patrik,paťo,patko,patrícia,patka,
oliver,oli,olivko,
ivan,ivanko,
lujza,lujzka,
amália,amálka,
milota,milka,
nina,ninka,
margita,margitka,
kamil,kamko,kamila,kamilka,
lara,larinka,
henrich,henry,henko,
drahomír,draho,drahomíra,
bohuslav,bohuslavko,
šarlota,šarlotka,
dušana,dušanka,
eliáš,eli,elko,
iľja,iľjko,
eliána,elianka,
daniel,danko,dany,
magdaléna,magda,magduška,lenka,
oľga,oľga,olinka,
vladimír,vlado,vladoško,
jakub,jakubko,kubo,kubko,
timur,timurko,
anna,anka,anička,anninka,
hana,hanka,hanička,
aneta,anetka,
božena,božka,
krištof,kiko,krištofko,
marta,martička,
libuša,libuška,
ignác,ignácko,
božidara,božka,
gustáv,gusto,gustík,
jerguš,jerguško,
dominik,domčo,domko,dominik,dominika,
hortenzia,hortenzka,
jozefína,jožka,fína,
štefánia,štefka,
oskar,osko,
ľubomíra,ľubka,
vavrinec,vavro,
zuzana,zuzka,zuzanka,
darina,darka,darinka,
dárius,dáriško,dária,darka,
ľubomír,ľubo,ľubko,
mojmír,mojko,
marcela,marcelka,
leonard,leo,leonko,
milica,milka,
elena,elenka,helena,helka,
lýdia,lýdka,
anabela,ana,bela,belka,
jana,janka,janička,jana,janka,
johana,johanka,
noema,noemka,
tichomír,ticho,
filip,filipko,filipko,
bartolomej,barto,
ľudovít,ľudo,ľudko,
samuel,samo,samko,
silvia,silvinka,
augustín,august,augustko,
nikola,niki,nikolka,nikolaj,niko,nikoleta,
ružena,ružka,
nora,norka,
drahoslava,drahuška,
linda,linduška,
rebeka,rebi,rebeka,
belo,belko,
rozália,rozálka,
regína,reginka,
alica,alička,
marianna,marianka,
miriama,mirka,miriam,
martina,martinka,marti,
oleg,oleško,
bystrík,bystrík,
mária,marianka,marika,mia,
ctibor,ctiborko,
tobiáš,tobi,tobinko,tobias,
ľudomil,ľudko,
radka,radunka,
jolana,jolka,
ľudmila,ľudka,
olympia,olympka,
melisa,meliska,
eugénia,eugenka,
konštantín,kostko,
ľuboslav,ľuboslava,
matúš,matúško,
móric,mórik,
zdenka,zdenka,
ľubor,ľuboško,
ľuboš,
vladislav,vlado,vladoško,
edita,editka,
cyprián,cypro,
damián,dami,damianko,
václav,václavko,
michal,miško,michalko,
michael,michaela,micha,
jarolím,jarko,
arnold,arnoldko,
levoslav,levko,
stela,stelka,
františek,fero,ferko,
viera,vierka,
natália,natálka,naty,
eliška,eli,elka,
elisa,eliska,
brigita,
dionýz,dino,
slavomíra,slávka,
valentína,valentínka,
maximilián,maxo,maxim,max,
koloman,kolo,
boris,borko,
terézia,terezka,tereza,terka,
vladimíra,vlada,
hedviga,heda,
lukáš,luky,lukáško,
kristián,kristianko,
vendelín,vendo,
uršuľa,urška,
sergej,sergejko,
alojzia,alojzka,
kvetoslava,kvetka,
aurel,aurelko,
demeter,deme,
sabína,sabinka,
dobromila,dobromilka,
klára,klárka,kiara,kiarka,
šimon,šimi,šimko,simon,simona,
aurélia,aura,
denis,denisko,denisa,deniska,
hubert,hubko,
karol,kajo,karolko,
imrich,imro,
renáta,renka,
rené,renko,
bohumír,bohumírko,
teodor,teo,teodorik,
tibor,tibko,
martin,maťo,martinko,
maroš,maroško,
svätopluk,sväťo,
jonáš,jonáško,
stanislav,stano,stanko,
irma,irmička,
leopold,leo,
agnesa,agneska,
klaudia,klaudinka,
eugen,eugenko,
alžbeta,betka,betuška,elizabeth,líza,
liliana,lili,lilka,
félix,felixko,
elvíra,elvirka,
cecília,cecilka,
klement,klemko,
emília,emilka,
katarína,katka,katuška,katarínka,
kornel,kornelko,
milan,milanko,
henrieta,henrietka,
vratko,vratko,
andrej,andi,andrejko,ondrej,ondrík,andreas,
edmund,edko,
bibiána,bibi,bibka,
viviána,vivi,
oldrich,oldro,
barbora,babka,barborka,barča,barbara,
oto,otko,
mikuláš,miki,mikinko,nikolas,
ambróz,ambrózko,
marína,marínka,
izabela,iza,izabelka,
radúz,radko,
hilda,hildka,
otília,otka,
lucia,lucka,luci,lucinka,
branislava,branka,bronislava,
ivica,ivka,
albína,albínka,
kornélia,kornelka,
sláva,slávka,
judita,juditka,
dagmara,daga,dagmarka,
bohdan,bohdanko,noel,noelko,
adela,adelka,
nadežda,naďa,nadka,
adam,adamko,adko,
eva,evka,evička,
štefan,štefko,števo,
filoména,filoménka,
ivana,ivanka,ivonka,ivona,
milada,milka,
nátan,nátanko,
dávid,dávidko,dáďo,
silvester,silvo
""".lower().replace("\n", "").split(",")
mena = list(dict.fromkeys(m.strip() for m in mena if m.strip()))
#------------------------------------
# zašifrovanie hesla cez MD5 a Base64
#------------------------------------
def crypt(passwd, salt):
    m = md5()
    m.update(passwd.encode('utf-8'))
    m.update(salt.encode('utf-8'))
    return b64encode(m.digest()).decode('ascii')
#------------------------
# načíta riadky zo súboru
#------------------------
def load_file(filename):
    with open(filename, "r", encoding="utf-8") as f:
        return [line.strip() for line in f.readlines()]
#--------------------------------------------------------------------------------------
# vyskúša pre jedného používateľa nájsť heslo dĺžky 6 alebo 7 - použije sa pre 1 proces
#--------------------------------------------------------------------------------------
def try_lower_67_user(row):
    login, salt, hash_value = row
    for length in (6, 7):
        for password in generate_passwords(length, ascii_lowercase):
            if crypt(password, salt) == hash_value:
                return (login, password)

    return None
#--------------------------------------------------------------------------------------
# vyskúša pre jedného používateľa nájsť heslo dĺžky 4 alebo 5 - použije sa pre 1 proces
#--------------------------------------------------------------------------------------
def try_45_user(row):
    login, salt, hash_value = row
    for length in (4, 4):
        for password in generate_passwords(length, (ascii_letters + digits)):
            if crypt(password, salt) == hash_value:
                return (login, password)

    return None
#------------------------------------
# vyskúša nájsť heslo cez zoznam mien
#------------------------------------
def try_names(table_rows):
    found_passwords = []
    for row in table_rows:
        row_parts = row.split(":")
        for name in mena:
            if crypt(name, row_parts[1]) == row_parts[2]:
                found_passwords.append((row_parts[0], name))
                break
            # každé písmeno sa postupne skúsi ako veľké
            for i in range(len(name)):
                name_u = name[:i] + name[i].upper() + name[i+1:]
                if crypt(name_u, row_parts[1]) == row_parts[2]:
                    found_passwords.append((row_parts[0], name_u))
                    break
                
    return found_passwords
#--------------------------------------------------
# vráti zoznam kombinácii malých písmen danej dĺžky
#--------------------------------------------------
def generate_passwords(length, char_set):
    for chars in product(char_set, repeat=length):
        yield ''.join(chars)
#-------------------------------------------------------------------------------------------------------------------
# vyskúša nájsť heslo ako string malých písmen dĺžky 6 alebo 7, alebo písmen a čísel dĺžky 4/5 podľa zadanej funkcie
#-------------------------------------------------------------------------------------------------------------------
def try_search_function(table_rows, search_function, early_stop=False):
    rows = [row.split(":") for row in table_rows]
    results = []

    with ProcessPoolExecutor(max_workers=os.cpu_count()) as executor:
        rows = [row.split(":") for row in table_rows]
        executor = ProcessPoolExecutor(max_workers=os.cpu_count())
        completed = 0
        
        try:
            futures = [executor.submit(search_function, row) for row in rows]
            for future in as_completed(futures):
                result = future.result()
                if result is not None:
                    results.append(result)    

                completed += 1
                print(f"Dokončených používateľov: {completed}/{len(rows)}")

                if early_stop and result is not None:
                    for future in futures:
                        future.cancel()
                    for process in executor._processes.values():
                        process.terminate()

                    return results

            return results

        finally:
            executor.shutdown(wait=True, cancel_futures=True)


def main():
    table_rows = load_file("5_MD5/shadow4.txt")
    found_passwords_names = try_names(table_rows)
    print("Heslá podľa mien:")
    print(found_passwords_names)
    for username in found_passwords_names:
        for user in table_rows:
            if user.split(":")[0] == username[0]:
                table_rows.remove(user)
                break
    
    print(len(table_rows))
    found_passwords_45 = try_search_function(table_rows, try_45_user)
    print("Heslá dĺžky 4 alebo 5 (písmená a čísla):")
    print(found_passwords_45)
    


if __name__ == "__main__":
    main()