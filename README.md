# Akula Chat

## Projekta apraksts

**Čats** ir personīgs tīmekļa lietotnes projekts, kura galvenais mērķis ir izveidot savu tiešsaistes tērzēšanas sistēmu.

Projektā tiek izstrādāta sistēma, kurā lietotāji varēs sazināties, izmantojot tīmekļa pārlūkprogrammu. Galvenā uzmanība tiek pievērsta reāllaika saziņai, servera puses izstrādei, datu glabāšanai un projekta izvietošanai uz sava servera.

Projekts tiek veidots mācību un personīgu interešu nolūkam.


## Projekta mērķis

Projekta mērķis ir izveidot savu tīmekļa tērzēšanas lietotni un nodrošināt pilnīgu kontroli pār tās infrastruktūru.

Lietotnei jānodrošina šādas galvenās funkcijas:
- Apmainīties ar ziņām starp lietotājiem reāllaikā.
- Saglabāt nosūtītās ziņas MariaDB datubāzē.
- Ielādēt un attēlot pēdējās 100 ziņas.
- Nodrošināt vienkāršu un ērtu lietotāja saskarni.


## Funkcionalitāte

- Ziņojumu nosūtīšana un saņemšana.
- Ziņojumu saglabāšana MariaDB datubāzē.
- Jaunu ziņojumu saņemšana reāllaikā.
- Pēdējo 100 ziņojumu vēstures ielāde.
- Lietotāja nickname saglabāšana pārlūkprogrammā.
- Adaptīvs lietotāja interfeiss datoriem un mobilajām ierīcēm.
- Nickname un ziņojuma ievades lauku validācija.
- Brīdinājums par tukšiem ievades laukiem.
- Nickname un ziņojuma garuma ierobežojumu pārbaude.
- Automātiska ritināšana līdz pēdējam ziņojumam.
- Kļūdu apstrāde ziņojumu nosūtīšanas laikā.
- Lietotāja ievadītā teksta droša attēlošana.

## Projekta tehnoloģijas


| Tehnoloģija       | Izmantojums                                             |
|-------------------|---------------------------------------------------------|
| Python            | Servera puses izstrāde (Backend)                        |
| HTML              | Lietotāja saskarnes struktūra                           |
| CSS               | Lietotāja saskarnes noformēšana                         |
| JavaScript        | Klienta puses funkcionalitāte (Frontend)                |
| Flask             | Tīmekļa lietotnes izstrāde un API                       |
| MariaDB           | Ziņojumu datu glabāšana                                 |
| Socket.IO         | Reāllaika komunikācijas protokols                       |
| Flask-SocketIO    | Socket.IO integrācija Flask lietotnē                    |
| Nginx             | Tīmekļa serveris un reversais starpniekserveris (Reverse Proxy) |
| Cloudflare        | DNS pārvaldība un tīkla infrastruktūra                  |
| Cloudflare Tunnel | Droša savienojuma izveide starp serveri un Cloudflare   |
| SSH               | Attālināta servera administrēšana                       |


## Projekta struktūra

```text
Akula-Chat/
│
├── backend/
│   ├── main.py
│   ├── database.py
│   ├── test_db.py
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── app.js
│
├── database/
│   └── init.sql
│
├── .env.example
├── .gitignore
└── README.md
```


## Servera infrastruktūra

Projekta serveris ir izveidots no vecāka datora komponentēm un atrodas mājas tīklā. Serveris tiek izmantots projekta failu, tīmekļa servisu un turpmāk arī pašas tērzēšanas lietotnes izvietošanai.


### Servera tehniskie parametri

| Komponents        | Parametri                                                  |
| ----------------- | ---------------------------------------------------------- |
| Procesors         | Intel Xeon E5-2630 v4, 10 kodoli / 20 pavedieni            |
| Operatīvā atmiņa  | 32 GB DDR4 ECC                                             |
| Datu glabāšana    | NVMe SSD                                                   |
| Grafiskā karte    | NVIDIA GeForce GTX 660                                     |
| Operētājsistēma   | Ubuntu Server 24.04.4 LTS                                  |
| Tīkla savienojums | Mājas interneta pieslēgums ar dinamisku publisko IP adresi |

Serveris darbojas mājas tīklā, tāpēc publiskā IP adrese var mainīties. Lai nodrošinātu stabilu piekļuvi projektam no interneta, tiek izmantots Cloudflare Tunnel.

Servera administrēšanai tiek izmantots SSH

Serveris tiek izmantots gan projekta izstrādei, gan tā turpmākai izvietošanai.


## Prasības

Lai palaistu projektu, nepieciešams:

- Python 3.10 vai jaunāka versija.
- MariaDB 10.11 vai jaunāka versija.
- pip pakotņu pārvaldnieks.
- Tīmekļa pārlūkprogramma.
- Interneta pieslēgums, ja projektam piekļūst attālināti.
- Konfigurēts domēns un Cloudflare Tunnel, ja projekts tiek publicēts internetā.
- Python virtuālā vide (venv) projekta atkarību pārvaldībai.
- Instalētas projekta bibliotēkas no requirements.txt faila.


## Instalēšana

### 1. Projekta lejupielāde

Lejupielādējiet projektu (failus) un atveriet tā galveno direktoriju.

### 2. Virtuālās vides izveide

Izveidojiet Python virtuālo vidi:

```bash
python -m venv venv
```

Aktivizējiet virtuālo vidi.

Windows:

```bash
venv\Scripts\activate
```

Linux:

```bash
source venv/bin/activate
```


### 3. Bibliotēku instalēšana

Instalējiet visas projektam nepieciešamās Python bibliotēkas, izmantojot `requirements.txt` failu:

```bash
pip install -r backend/requirements.txt
```


### 4. Datubāzes konfigurēšana

Palaidiet MariaDB serveri.

```bash
sudo systemctl start mariadb
```

Pārbaudiet, vai MariaDB darbojas:

```bash
sudo systemctl status mariadb
```

Pirms SQL faila izpildes atveriet database/init.sql un nomainiet CHANGE_THIS_PASSWORD uz savu paroli.

Atveriet termināli projekta galvenajā mapē un izpildiet SQL failu:

```bash
sudo mariadb < database/init.sql
```

Pārbaudiet, vai datubāze ir izveidota:

```bash
sudo mariadb
```

MariaDB terminālī izpildiet:

```bash
SHOW DATABASES;
USE akula_chat;
SHOW TABLES;
```

Pārliecinieties, ka .env failā norādītā DB_PASSWORD vērtība sakrīt ar SQL failā izmantoto paroli.


### 5. Vides mainīgo konfigurēšana

Projekta galvenajā direktorijā izveidojiet `.env` failu.

Pievienojiet datubāzes savienojuma iestatījumus:

```env
DB_HOST=localhost
DB_PORT=3306
DB_NAME=akula_chat
DB_USER=akula_user
DB_PASSWORD=CHANGE_THIS_PASSWORD
```

Nomainiet `CHANGE_THIS_PASSWORD` uz iepriekš konfigurēto datubāzes lietotāja paroli.

### 6. Servera lokālā instalēšana un palaišana

No projekta galvenās direktorijas palaidiet:

```bash
python backend/main.py
```

Pēc veiksmīgas palaišanas serveris būs pieejams:

```text
http://127.0.0.1:8000
```

Atveriet šo adresi tīmekļa pārlūkprogrammā.


## Lietotāja instrukcija

1. Atveriet Akula Chat tīmekļa pārlūkprogrammā.
2. Ievadiet savu segvārdu.
3. Ievadiet ziņojuma tekstu.
4. Nospiediet pogu Send.
5. Nosūtītais ziņojums tiek saglabāts datubāzē un izplatīts citiem pieslēgtajiem lietotājiem.
6. Atverot lietotni atkārtoti, tiek ielādēti pēdējie 100 ziņojumi.

## Datubāzes struktūra

Projektā tiek izmantota MariaDB datubāze `akula_chat`.

Tajā ir tabula `messages`, kas satur šādus laukus:

| Lauks | Tips | Apraksts |
|---|---|---|
| id | BIGINT | Ziņojuma unikālais identifikators |
| nickname | VARCHAR(20) | Lietotāja segvārds |
| message | VARCHAR(1000) | Ziņojuma teksts |
| created_at | TIMESTAMP | Ziņojuma izveides datums un laiks |



## Drošība

- Datubāzes piekļuves dati tiek glabāti `.env` failā, kas netiek pievienots Git repozitorijam.
- SQL pieprasījumos tiek izmantoti parametri, lai samazinātu SQL injekciju risku.
- Serveris pārbauda ievadīto datu garumu un tukšās vērtības.
- Lietotāja ievadītais teksts tiek attēlots, izmantojot JavaScript `textContent`, lai novērstu HTML koda interpretēšanu.


## Izstrādes statuss

### Pabeigts

- [x] Domēna `akula.love` iegāde
- [x] Cloudflare konfigurēšana
- [x] Cloudflare Tunnel konfigurēšana
- [x] Apakšdomēnu izveide
- [x] SSH piekļuves konfigurēšana
- [x] SSH atslēgu autentifikācijas konfigurēšana
- [x] Nginx uzstādīšana un konfigurēšana
- [x] Python backend izstrāde
- [x] MariaDB datubāzes izveide un konfigurēšana
- [x] Socket.IO komunikācijas ieviešana
- [x] REST API izveide
- [x] Frontend izstrāde
- [x] Tērzēšanas funkcionalitātes izstrāde
- [x] Ziņojumu saglabāšana datubāzē
- [x] Iepriekšējo ziņojumu ielāde
- [x] Jaunu ziņojumu automātiska saņemšana bez lapas pārlādēšanas
- [x] Lietotāja vārda ievadīšana
- [x] Ievadīto datu validācija
- [x] Adaptīva lietotāja saskarne
- [x] Pamata funkcionalitātes testēšana

### Izstrādes procesā

- [ ] Lietotāju reģistrācija
- [ ] Lietotāju autentifikācija
- [ ] Droša paroļu glabāšana
- [ ] Privātas sarunas starp lietotājiem
- [ ] Vairāku tērzēšanas istabu izveide
- [ ] Attēlu un failu nosūtīšana
- [ ] Ziņojumu dzēšana un rediģēšana
- [ ] Zīmēšanas funkcionalitātes izstrāde


## Projekta dokumentācija

Projekta tehniskā dokumentācija tiek sagatavota atsevišķi no šī README faila. Tajā detalizēti tiks aprakstīta projekta izstrāde, izmantotās tehnoloģijas, sistēmas darbības principi un konfigurācija.

Dokumentācijā tiks iekļautas šādas tēmas:

- Projekta mērķis, uzdevumi un risināmās problēmas apraksts.
- Funkcionālās, nefunkcionālās un sistēmas tehniskās prasības.
- Izmantotās tehnoloģijas un to izvēles pamatojums.
- Sistēmas arhitektūra un projekta failu struktūra.
- Datubāzes un lietotāja saskarnes projektējums.
- Datu apmaiņas process un ziņojumu nosūtīšanas un saņemšanas shēma.
- Backend un frontend realizācija.
- Savienojums ar MariaDB datubāzi.
- Lietotāja saskarnes izstrāde.
- Sistēmas testēšana un iegūtie rezultāti.
- Sistēmas sagatavošana un palaišana serverī.
- Domēna, Cloudflare Tunnel un SSH savienojuma konfigurācija.
- Lietotnes lietošana un turpmākās attīstības iespējas.
- Secinājumi, izmantotie avoti un pielikumi.


## Projekta attīstība

Projekts tiek izstrādāts pakāpeniski, sadalot darbu vairākos posmos.

Sākotnēji tika izveidota servera un tīkla infrastruktūra, tostarp domēna konfigurācija, Cloudflare Tunnel, SSH piekļuve un Nginx tīmekļa serveris.

Nākamajā posmā tika izstrādāta tīmekļa lietotne, izveidots Python backend, frontend un MariaDB datubāzes savienojums. Tika ieviesta ziņojumu saglabāšana datubāzē un WebSocket komunikācija, kas nodrošina jaunu ziņojumu saņemšanu reāllaikā.

Turpmākā projekta attīstība paredz:

- Lietotāju reģistrācijas un autentifikācijas ieviešanu.
- Privāto sarunu funkcionalitātes izveidi.
- Vairāku tērzēšanas istabu izveidi.
- Attēlu un failu nosūtīšanas iespēju.
- Ziņojumu rediģēšanas un dzēšanas iespēju.
- Esošās sistēmas drošības un veiktspējas uzlabošanu.

Projekta mērķis ir pakāpeniski izveidot daudzfunkcionālu tīmekļa platformu personīgai lietošanai, kuru iespējams turpināt paplašināt ar jaunām funkcijām.


## Autors

Sad Drama