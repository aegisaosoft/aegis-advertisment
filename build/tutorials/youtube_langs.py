# -*- coding: utf-8 -*-
"""YouTube metadata for the languages beyond English and Spanish.

youtube.py builds the titles and descriptions from these, publish.py takes the caption /
default-language code and the tags. A language here gets its own series playlist, created
by publish.py the first time a video of that language is published (mp4/playlists.json,
group "series"). The topic playlists stay English and Spanish only.

The playlist description names only the episodes that exist in the language; widen it when
a new batch of episodes is translated (langs/<lang>_<range>.py).
"""

META = {
    'tr': {
        'yt': 'tr',
        'language': 'Turkish',
        'series': 'MyEZToll Filo Sahibi Portalı',
        'partner': 'MyEZToll İş Ortağı Rehberi',
        'blurb': ('MyEZToll filo sahibi portalı, ekran ekran. Bu seri portalın her sayfasını '
                  'anlatır: ne işe yaradığını, her alanın ne yaptığını ve filo sahiplerine '
                  'para kaybettiren hataları.'),
        'footer': ('Her ekranın her alanını anlatan yazılı rehber: myeztoll.com\n'
                   'Portal: owner.myeztoll.com\n\n'
                   'Bu videoda altyazı var: CC düğmesiyle açın.'),
        'tags': ['myeztoll', 'filo yönetimi', 'araç kiralama yazılımı', 'geçiş ücreti yönetimi',
                 'kiralık filo', 'köprü otoyol geçiş ücreti', 'araç paylaşımı', 'turo', 'filo sahibi',
                 'eğitim'],
        'playlist_title': 'MyEZToll Filo Sahibi Portalı — Eğitim serisi',
        'playlist_description': (
            'MyEZToll filo sahibi portalı, sırayla, ilk girişinizden itibaren.\n\n'
            '1–8. bölümler ilk haftanız: portal turu, ayarlarınız, geçiş ücreti kurumlarını '
            'bağlamak, araç listesi, filoyu sisteme almak, transponderlar, fiyatlar ve '
            'rezervasyonlar. Yeni bölümler eklenecek.\n\n'
            'Tüm videolarda altyazı var. Yazılı rehber: myeztoll.com\n'
            'Portal: owner.myeztoll.com'),
    },
    'uk': {
        'yt': 'uk',
        'language': 'Ukrainian',
        'series': 'Портал власника MyEZToll',
        'partner': 'Посібник партнера MyEZToll',
        'blurb': ('Портал власника MyEZToll, екран за екраном. Ця серія проходить кожну сторінку '
                  'порталу: для чого вона, що робить кожне поле, і помилки, які коштують власникам '
                  'автопарків грошей.'),
        'footer': ('Письмовий посібник описує кожне поле на кожному екрані: myeztoll.com\n'
                   'Портал: owner.myeztoll.com\n\n'
                   'У цьому відео є субтитри — увімкніть їх кнопкою CC.'),
        'tags': ['myeztoll', 'управління автопарком', 'програма для прокату авто',
                 'платні дороги', 'автопарк для оренди', 'каршеринг', 'turo', 'власник автопарку',
                 'інструкція'],
        'playlist_title': 'Портал власника MyEZToll — серія уроків',
        'playlist_description': (
            'Портал власника MyEZToll по порядку, від першого входу.\n\n'
            'Епізоди 1–8 — ваш перший тиждень: огляд порталу, налаштування, підключення органів '
            'платних доріг, список автомобілів, додавання автопарку, транспондери, ціни та '
            'бронювання. Нові епізоди з’являться згодом.\n\n'
            'Субтитри в кожному відео. Письмовий посібник: myeztoll.com\n'
            'Портал: owner.myeztoll.com'),
    },
    'uz': {
        'yt': 'uz',
        'language': 'Uzbek',
        'series': 'MyEZToll avtopark egasi portali',
        'partner': "MyEZToll hamkorlar qo'llanmasi",
        'blurb': ("MyEZToll avtopark egasi portali, ekranma-ekran. Bu seriya portalning har bir "
                  "sahifasini ko'rsatadi: u nima uchun kerak, har bir maydon nima qiladi va "
                  "avtopark egalariga pul yo'qotadigan xatolar."),
        'footer': ("Har bir ekrandagi har bir maydon haqida yozma qo'llanma: myeztoll.com\n"
                   'Portal: owner.myeztoll.com\n\n'
                   "Bu videoda subtitrlar bor — ularni CC tugmasi bilan yoqing."),
        'tags': ['myeztoll', 'avtopark boshqaruvi', 'avtomobil ijarasi dasturi',
                 "yo'l to'lovlari", 'ijara avtoparki', 'karshering', 'turo', 'avtopark egasi',
                 "qo'llanma"],
        'playlist_title': "MyEZToll avtopark egasi portali — darslar seriyasi",
        'playlist_description': (
            "MyEZToll avtopark egasi portali, tartib bilan, birinchi kirishingizdan boshlab.\n\n"
            "1–8-qismlar — birinchi haftangiz: portal bo'ylab sayohat, sozlamalar, yo'l to'lovi "
            "agentliklarini ulash, avtomobillar ro'yxati, avtoparkni kiritish, transponderlar, "
            "narxlar va bronlar. Yangi qismlar qo'shiladi.\n\n"
            "Har bir videoda subtitrlar bor. Yozma qo'llanma: myeztoll.com\n"
            'Portal: owner.myeztoll.com'),
    },
    'ka': {
        'yt': 'ka',
        'language': 'Georgian',
        'series': 'MyEZToll-ის მფლობელის პორტალი',
        'partner': 'MyEZToll-ის პარტნიორის სახელმძღვანელო',
        'blurb': ('MyEZToll-ის მფლობელის პორტალი, ეკრან-ეკრან. ეს სერია გადის პორტალის ყველა '
                  'გვერდს: რისთვის არის, რას აკეთებს თითოეული ველი და რა შეცდომები უჯდება '
                  'ავტოპარკის მფლობელებს ფული.'),
        'footer': ('წერილობითი სახელმძღვანელო ყველა ეკრანის ყველა ველზე: myeztoll.com\n'
                   'პორტალი: owner.myeztoll.com\n\n'
                   'ამ ვიდეოს აქვს სუბტიტრები — ჩართეთ CC ღილაკით.'),
        'tags': ['myeztoll', 'ავტოპარკის მართვა', 'მანქანების გაქირავების პროგრამა',
                 'ფასიანი გზები', 'საიჯარო ავტოპარკი', 'კარშერინგი', 'turo',
                 'ავტოპარკის მფლობელი', 'ინსტრუქცია'],
        'playlist_title': 'MyEZToll-ის მფლობელის პორტალი — გაკვეთილების სერია',
        'playlist_description': (
            'MyEZToll-ის მფლობელის პორტალი თანმიმდევრობით, პირველი შესვლიდან.\n\n'
            'ეპიზოდები 1–8 თქვენი პირველი კვირაა: პორტალის მიმოხილვა, პარამეტრები, საგზაო '
            'სააგენტოების დაკავშირება, მანქანების სია, ავტოპარკის შეყვანა, ტრანსპონდერები, '
            'ფასები და ჯავშნები. ახალი ეპიზოდები დაემატება.\n\n'
            'სუბტიტრები ყველა ვიდეოში. წერილობითი სახელმძღვანელო: myeztoll.com\n'
            'პორტალი: owner.myeztoll.com'),
    },
    'hy': {
        'yt': 'hy',
        'language': 'Armenian',
        'series': 'MyEZToll սեփականատիրոջ պորտալ',
        'partner': 'MyEZToll գործընկերոջ ուղեցույց',
        'blurb': ('MyEZToll սեփականատիրոջ պորտալը՝ էկրան առ էկրան։ Այս շարքն անցնում է պորտալի '
                  'յուրաքանչյուր էջով՝ ինչի համար է այն, ինչ է անում յուրաքանչյուր դաշտը, և '
                  'այն սխալները, որոնք ավտոպարկի սեփականատերերին գումար են արժենում։'),
        'footer': ('Գրավոր ուղեցույցը նկարագրում է յուրաքանչյուր էկրանի յուրաքանչյուր դաշտը՝ '
                   'myeztoll.com\n'
                   'Պորտալ՝ owner.myeztoll.com\n\n'
                   'Այս տեսանյութն ունի ենթագրեր․ միացրեք դրանք CC կոճակով։'),
        'tags': ['myeztoll', 'ավտոպարկի կառավարում', 'մեքենաների վարձույթի ծրագիր',
                 'ճանապարհավճար', 'վարձակալական ավտոպարկ', 'քարշերինգ', 'turo',
                 'ավտոպարկի սեփականատեր', 'ուղեցույց'],
        'playlist_title': 'MyEZToll սեփականատիրոջ պորտալ — դասերի շարք',
        'playlist_description': (
            'MyEZToll սեփականատիրոջ պորտալը՝ հերթականությամբ, առաջին մուտքից սկսած։\n\n'
            'Դրվագներ 1–8-ը ձեր առաջին շաբաթն են՝ պորտալի շրջայց, կարգավորումներ, '
            'ճանապարհավճարի գործակալությունների միացում, մեքենաների ցանկ, ավտոպարկի ավելացում, '
            'տրանսպոնդերներ, գներ և ամրագրումներ։ Նոր դրվագներ կավելացվեն։\n\n'
            'Ենթագրեր՝ բոլոր տեսանյութերում։ Գրավոր ուղեցույց՝ myeztoll.com\n'
            'Պորտալ՝ owner.myeztoll.com'),
    },
    'fa': {
        'yt': 'fa',
        'language': 'Persian',
        'series': 'پورتال مالک MyEZToll',
        'partner': 'راهنمای همکاران MyEZToll',
        'blurb': ('پورتال مالک MyEZToll، صفحه به صفحه. این مجموعه همهٔ صفحه‌های پورتال را مرور '
                  'می‌کند: هر صفحه برای چیست، هر فیلد چه می‌کند، و اشتباه‌هایی که برای صاحبان '
                  'ناوگان هزینه دارد.'),
        'footer': ('راهنمای نوشتاری همهٔ فیلدهای همهٔ صفحه‌ها: myeztoll.com\n'
                   'پورتال: owner.myeztoll.com\n\n'
                   'این ویدیو زیرنویس دارد؛ با دکمهٔ CC روشنش کنید.'),
        'tags': ['myeztoll', 'مدیریت ناوگان', 'نرم‌افزار اجاره خودرو', 'عوارض جاده',
                 'ناوگان اجاره‌ای', 'اشتراک خودرو', 'turo', 'صاحب ناوگان', 'آموزش'],
        'playlist_title': 'پورتال مالک MyEZToll — مجموعهٔ آموزشی',
        'playlist_description': (
            'پورتال مالک MyEZToll به ترتیب، از نخستین ورود شما.\n\n'
            'قسمت‌های ۱ تا ۸ هفتهٔ اول شماست: گشتی در پورتال، تنظیمات، اتصال سازمان‌های عوارضی، '
            'فهرست خودروها، آوردن ناوگان به سیستم، ترانسپوندرها، قیمت‌ها و رزروها. '
            'قسمت‌های تازه اضافه خواهند شد.\n\n'
            'همهٔ ویدیوها زیرنویس دارند. راهنمای نوشتاری: myeztoll.com\n'
            'پورتال: owner.myeztoll.com'),
    },
    'ur': {
        'yt': 'ur',
        'language': 'Urdu',
        'series': 'MyEZToll مالک پورٹل',
        'partner': 'MyEZToll پارٹنر گائیڈ',
        'blurb': ('MyEZToll مالک پورٹل، ایک ایک اسکرین کر کے۔ یہ سلسلہ پورٹل کے ہر صفحے سے گزرتا '
                  'ہے: وہ کس لیے ہے، ہر خانہ کیا کرتا ہے، اور وہ غلطیاں جن سے بیڑے کے مالکان کا '
                  'پیسہ ضائع ہوتا ہے۔'),
        'footer': ('ہر اسکرین کے ہر خانے کی تحریری گائیڈ: myeztoll.com\n'
                   'پورٹل: owner.myeztoll.com\n\n'
                   'اس ویڈیو میں سب ٹائٹل موجود ہیں — CC بٹن سے آن کریں۔'),
        'tags': ['myeztoll', 'بیڑے کا انتظام', 'کار کرایہ سافٹ ویئر', 'ٹول ٹیکس',
                 'کرایے کا بیڑا', 'کار شیئرنگ', 'turo', 'بیڑے کا مالک', 'ٹیوٹوریل'],
        'playlist_title': 'MyEZToll مالک پورٹل — ٹیوٹوریل سلسلہ',
        'playlist_description': (
            'MyEZToll مالک پورٹل، ترتیب سے، آپ کے پہلے لاگ ان سے۔\n\n'
            'اقساط 1 تا 8 آپ کا پہلا ہفتہ ہیں: پورٹل کی سیر، ترتیبات، ٹول ایجنسیاں جوڑنا، '
            'گاڑیوں کی فہرست، بیڑا سسٹم میں لانا، ٹرانسپونڈرز، قیمتیں اور بکنگ۔ '
            'نئی اقساط شامل کی جائیں گی۔\n\n'
            'ہر ویڈیو میں سب ٹائٹل۔ تحریری گائیڈ: myeztoll.com\n'
            'پورٹل: owner.myeztoll.com'),
    },
    'ru': {
        'yt': 'ru',
        'language': 'Russian',
        'series': 'Портал владельца MyEZToll',
        'partner': 'Руководство партнёра MyEZToll',
        'blurb': 'Портал владельца MyEZToll, экран за экраном. Серия проходит страницы портала: для чего каждая нужна, что делает каждое поле и какие ошибки стоят владельцам автопарков денег.',
        'footer': 'Письменное руководство по каждому полю: myeztoll.com\nПортал: owner.myeztoll.com\n\nВ этом видео есть субтитры: включите их кнопкой CC.',
        'tags': ['myeztoll', 'управление автопарком', 'прокат авто', 'платные дороги', 'толлы', 'каршеринг', 'turo', 'владелец автопарка', 'обучение'],
        'playlist_title': 'Портал владельца MyEZToll — серия уроков',
        'playlist_description': 'Портал владельца MyEZToll: короткие уроки по экранам, голосовые команды, машины, страховка и бронирования. Новые эпизоды добавляются.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'fr': {
        'yt': 'fr',
        'language': 'French',
        'series': 'Portail propriétaire MyEZToll',
        'partner': 'Guide partenaire MyEZToll',
        'blurb': 'Le portail propriétaire MyEZToll, écran par écran. La série parcourt les pages du portail : à quoi sert chacune, ce que fait chaque champ, et les erreurs qui coûtent de l’argent aux propriétaires de flottes.',
        'footer': 'Le guide écrit, champ par champ : myeztoll.com\nPortail : owner.myeztoll.com\n\nCette vidéo a des sous-titres : activez-les avec le bouton CC.',
        'tags': ['myeztoll', 'gestion de flotte', 'location de voitures', 'logiciel de location', 'péages', 'autopartage', 'turo', 'propriétaire de flotte', 'tutoriel'],
        'playlist_title': 'Portail propriétaire MyEZToll — tutoriels',
        'playlist_description': 'Le portail propriétaire MyEZToll en courtes leçons : commandes vocales, véhicules, assurance et réservations. De nouveaux épisodes arrivent.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'de': {
        'yt': 'de',
        'language': 'German',
        'series': 'MyEZToll Eigentümerportal',
        'partner': 'MyEZToll Partnerleitfaden',
        'blurb': 'Das MyEZToll Eigentümerportal, Bildschirm für Bildschirm. Die Serie geht die Seiten des Portals durch: wozu jede da ist, was jedes Feld tut und welche Fehler Flottenbesitzer Geld kosten.',
        'footer': 'Die schriftliche Anleitung zu jedem Feld: myeztoll.com\nPortal: owner.myeztoll.com\n\nDieses Video hat Untertitel: mit der CC-Taste einschalten.',
        'tags': ['myeztoll', 'flottenmanagement', 'autovermietung', 'mietwagen software', 'maut', 'carsharing', 'turo', 'flottenbesitzer', 'anleitung'],
        'playlist_title': 'MyEZToll Eigentümerportal — Lernserie',
        'playlist_description': 'Das MyEZToll Eigentümerportal in kurzen Lektionen: Sprachbefehle, Fahrzeuge, Versicherung und Buchungen. Neue Folgen kommen dazu.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'pt': {
        'yt': 'pt',
        'language': 'Portuguese',
        'series': 'Portal do proprietário MyEZToll',
        'partner': 'Guia do parceiro MyEZToll',
        'blurb': 'O portal do proprietário MyEZToll, ecrã a ecrã. A série percorre as páginas do portal: para que serve cada uma, o que faz cada campo e os erros que custam dinheiro aos donos de frotas.',
        'footer': 'O guia escrito, campo a campo: myeztoll.com\nPortal: owner.myeztoll.com\n\nEste vídeo tem legendas: ligue-as no botão CC.',
        'tags': ['myeztoll', 'gestão de frotas', 'aluguer de carros', 'software de aluguer', 'portagens', 'carsharing', 'turo', 'dono de frota', 'tutorial'],
        'playlist_title': 'Portal do proprietário MyEZToll — tutoriais',
        'playlist_description': 'O portal do proprietário MyEZToll em lições curtas: comandos de voz, veículos, seguro e reservas. Novos episódios a caminho.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'it': {
        'yt': 'it',
        'language': 'Italian',
        'series': 'Portale proprietario MyEZToll',
        'partner': 'Guida partner MyEZToll',
        'blurb': 'Il portale proprietario MyEZToll, schermata per schermata. La serie attraversa le pagine del portale: a che cosa serve ognuna, che cosa fa ogni campo e gli errori che costano soldi ai proprietari di flotte.',
        'footer': 'La guida scritta, campo per campo: myeztoll.com\nPortale: owner.myeztoll.com\n\nQuesto video ha i sottotitoli: attivali con il pulsante CC.',
        'tags': ['myeztoll', 'gestione flotte', 'noleggio auto', 'software noleggio', 'pedaggi', 'car sharing', 'turo', 'proprietario di flotta', 'tutorial'],
        'playlist_title': 'Portale proprietario MyEZToll — tutorial',
        'playlist_description': 'Il portale proprietario MyEZToll in brevi lezioni: comandi vocali, veicoli, assicurazione e prenotazioni. Nuovi episodi in arrivo.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'ja': {
        'yt': 'ja',
        'language': 'Japanese',
        'series': 'MyEZToll オーナーポータル',
        'partner': 'MyEZToll パートナーガイド',
        'blurb': 'MyEZToll オーナーポータルを画面ごとに紹介するシリーズです。各ページの役割、各項目の働き、そしてフリートオーナーの損失につながる間違いを説明します。',
        'footer': 'すべての項目を説明したガイド：myeztoll.com\nポータル：owner.myeztoll.com\n\nこの動画には字幕があります。CCボタンでオンにしてください。',
        'tags': ['myeztoll', 'フリート管理', 'レンタカー', 'レンタカー管理ソフト', '通行料', 'カーシェア', 'turo', '使い方'],
        'playlist_title': 'MyEZToll オーナーポータル — 使い方シリーズ',
        'playlist_description': 'MyEZToll オーナーポータルの短いレッスン集：音声コマンド、車両、保険、予約。新しいエピソードを追加していきます。\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'nb': {
        'yt': 'no',
        'language': 'Norwegian',
        'series': 'MyEZToll eierportal',
        'partner': 'MyEZToll partnerveiledning',
        'blurb': 'MyEZToll eierportalen, skjerm for skjerm. Serien går gjennom sidene i portalen: hva hver av dem er til, hva hvert felt gjør, og feilene som koster flåteeiere penger.',
        'footer': 'Den skriftlige veiledningen, felt for felt: myeztoll.com\nPortal: owner.myeztoll.com\n\nDenne videoen har undertekster: slå dem på med CC-knappen.',
        'tags': ['myeztoll', 'flåtestyring', 'bilutleie', 'utleieprogram', 'bompenger', 'bildeling', 'turo', 'flåteeier', 'opplæring'],
        'playlist_title': 'MyEZToll eierportal — opplæringsserie',
        'playlist_description': 'MyEZToll eierportalen i korte leksjoner: talekommandoer, kjøretøy, forsikring og bestillinger. Nye episoder kommer.\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'zh-Hans': {
        'yt': 'zh-Hans',
        'language': 'Chinese (Simplified)',
        'series': 'MyEZToll 车主门户',
        'partner': 'MyEZToll 合作伙伴指南',
        'blurb': '逐屏讲解 MyEZToll 车主门户。本系列介绍门户的各个页面：每一页的用途、每个字段的作用，以及让车队老板损失金钱的常见错误。',
        'footer': '逐项说明的书面指南：myeztoll.com\n门户：owner.myeztoll.com\n\n本视频有字幕，请用 CC 按钮打开。',
        'tags': ['myeztoll', '车队管理', '汽车租赁', '租车软件', '过路费', '共享汽车', 'turo', '教程'],
        'playlist_title': 'MyEZToll 车主门户 — 教程系列',
        'playlist_description': 'MyEZToll 车主门户短课程：语音命令、车辆、保险和预订。新剧集会陆续加入。\n\nmyeztoll.com · owner.myeztoll.com',
    },
    'zh-Hant': {
        'yt': 'zh-Hant',
        'language': 'Chinese (Traditional)',
        'series': 'MyEZToll 車主入口網站',
        'partner': 'MyEZToll 合作夥伴指南',
        'blurb': '逐畫面講解 MyEZToll 車主入口網站。本系列介紹各個頁面：每一頁的用途、每個欄位的作用，以及讓車隊老闆損失金錢的常見錯誤。',
        'footer': '逐項說明的書面指南：myeztoll.com\n入口網站：owner.myeztoll.com\n\n本影片有字幕，請用 CC 按鈕開啟。',
        'tags': ['myeztoll', '車隊管理', '汽車租賃', '租車軟體', '過路費', '共享汽車', 'turo', '教學'],
        'playlist_title': 'MyEZToll 車主入口網站 — 教學系列',
        'playlist_description': 'MyEZToll 車主入口網站短課程：語音指令、車輛、保險和預訂。新影片會陸續加入。\n\nmyeztoll.com · owner.myeztoll.com',
    },
}
