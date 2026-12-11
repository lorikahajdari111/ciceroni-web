/* Ciceroni Dixhital — client-side language switcher (SQ / EN)
 * Usage: add data-i18n="some.key" to any element whose text should change,
 * or data-i18n-placeholder="some.key" for input/textarea placeholders.
 * Add data-i18n-html="1" alongside data-i18n if the translation contains markup.
 */
(function () {
    "use strict";

    var STORAGE_KEY = "ciceroni_lang";
    var DEFAULT_LANG = "sq";

    var DICT = {
        sq: {
            /* ---------- NAVIGATION ---------- */
            "nav.home": "Ballina",
            "nav.about": "Rreth Nesh",
            "nav.property": "Objektet",
            "nav.gallery": "Galeria",
            "nav.faq": "Pyetjet e Shpeshta",
            "nav.blog": "Lajme &amp; Aktivitete",
            "nav.contact": "Kontakt",
            "nav.dashboard": "Dashboard",
            "nav.logout": "Dil",
            "nav.login": "Identifikohu",
            "nav.register": "Regjistrohu",

            /* ---------- FOOTER ---------- */
            "footer.contact_title": "Na Kontaktoni",
            "footer.address": "Rr. Zija Prishtina, Gjilan, Kosovë",
            "footer.hours": "E Hënë - E Shtunë: 09:00 - 18:00",
            "footer.pages_title": "Faqet",
            "footer.explore_title": "Eksploro Gjilanin",
            "footer.explore_monuments": "Monumentet",
            "footer.explore_culture": "Kultura",
            "footer.explore_education": "Edukimi",
            "footer.explore_sport": "Sporti",
            "footer.follow_title": "Na Ndiqni",
            "footer.write_us": "Na Shkruani",

            /* ---------- GENERAL / REUSED ---------- */
            "general.view": "Shiko",
            "general.login": "Hyrje",

            /* ---------- HOME PAGE ---------- */
            "home.hero_title": "Ciceroni Dixhital i Qytetit të Gjilanit",
            "home.hero_text": "Zbulo Gjilanin ndryshe: fotografo një objekt dhe le aplikacionin ta njohë atë automatikisht, duke të ofruar histori, kulturë dhe informacione për monumentet e qytetit.",
            "home.btn_about": "Rreth Nesh",
            "home.btn_objects": "Objektet",

            "capture.kicker": "Udhëzues Turistik Digjital për Gjilanin",
            "capture.heading": "Bëj një fotografi dhe lejo që faqja kryesore ta identifikojë objektin.",
            "capture.text_authed": "Nis kamerën, kap një vend real nga Gjilani, dhe hap faqen e drejtimit kur të shfaqet përputhja.",
            "capture.start_camera": "Nis kamerën",
            "capture.take_photo": "Bëj fotografi",
            "capture.upload_photo": "Ngarko foto",
            "capture.status_ready": "Gati për njohje",
            "capture.recognize": "Njoh objektin",
            "capture.clear": "Pastro",
            "capture.open_directions": "Hap drejtimet",
            "capture.view_full_page": "Shiko faqen e plotë",
            "capture.recognized_object": "Objekti i njohur",
            "capture.no_result_yet": "Asgjë nuk është njohur ende",
            "capture.waiting": "Duke pritur",
            "capture.result_summary_default": "Bëj një foto ose ngarko një imazh për të filluar.",
            "capture.category": "Kategoria",
            "capture.location": "Vendndodhja",
            "capture.hours": "Orari",
            "capture.year": "Viti",
            "capture.importance": "Rëndësia",
            "capture.purpose": "Qëllimi",
            "capture.guest_pre": "Për ta përdorur njohjen e objekteve me foto, duhet së pari të",
            "capture.guest_login": "hyni",
            "capture.guest_or": "ose të",
            "capture.guest_register": "regjistroheni",

            "search.placeholder_query": "Kërko me emër ose fjalë kyçe...",
            "search.placeholder_location": "Vendndodhja në Gjilan",
            "search.all_categories": "Të gjitha kategoritë",
            "search.cat_monument": "Monument",
            "search.cat_museum": "Muze",
            "search.cat_park": "Park",
            "search.cat_building": "Ndërtesë",
            "search.cat_religious": "Vend fetar",
            "search.cat_cultural": "Vend kulturor",
            "search.cat_historical": "Vend historik",
            "search.btn": "Kërko Objektin",

            "section.latest_listed": "Objektet e Fundit të Listuara",
            "section.no_objects_yet": "Nuk ka objekte ende. Shto nga Paneli i Administratorit.",
            "section.view_all_objects": "Shiko të Gjitha Objektet",
            "section.new_objects": "Objektet e Reja të Gjilanit",
            "section.no_new_objects": "Shto objekte të reja nga Paneli i Administratorit.",
            "section.gallery_title": "Galeria e Objekteve",
            "section.view_all_galleries": "Shiko të Gjitha Galeritë",
            "section.monuments_title": "Monumentet e Gjilanit",
            "section.no_monuments": "Shto monumente nga Paneli i Administratorit.",
            "section.partners_title": "Partnerët &amp; Aktivitetet",
            "section.blog_title": "Aktivitete &amp; Lajme nga Gjilani",
            "section.no_news": "Nuk ka lajme ende. Shto nga Paneli i Administratorit.",
            "section.view_all_news": "Shiko të Gjitha Lajmet",

            "partner.cafe_name": "Kafeterja \u201cQendra\u201d Gjilan",
            "partner.cafe_desc": "Vizitoni kafeterinë më të njohur në qendër të Gjilanit. Kafe premium, ambient modern.",
            "partner.uni_name": "Universiteti i Gjilanit",
            "partner.uni_desc": "Universiteti publik i Gjilanit — zgjidhja juaj për arsim cilësor.",
            "partner.culture_name": "Kultura e Treta",
            "partner.culture_desc": "Qendra kulturore dhe e artit në Gjilan. Evente, ekspozita dhe aktivitete kulturore.",

            /* ---------- ABOUT PAGE ---------- */
            "about.page_title": "Rreth Nesh",
            "about.section_title": "Rreth Ciceroni Dixhital",
            "about.subtitle": "Udhëzuesi Dixhital për Gjilanin",
            "about.p1": "Ciceroni Dixhital është një aplikacion inovativ që transformon mënyrën se si turistët dhe vizitorët eksplorojnë qytetin e Gjilanit. Duke përdorur teknologjinë e avancuar të njohjes së objekteve me foto, aplikacioni ynë vepron si një ciceroni personal - duke treguar për monumentet, vendet historike dhe objektet e rëndësishme të Gjilanit.",
            "about.p2": "Kur vizitorët fotografojnë një objekt në Gjilan, Ciceroni Dixhital e njeh atë automatikisht dhe u ofron informacion të detajuar rreth historisë, rëndësisë dhe kuptimit të atij objekti. Kjo e bë eksplorimin e qytetit më tërheqës, edukativ dhe të përshtatshëm për të gjithë.",
            "about.li1": "Njohje automatike e objekteve me foto",
            "about.li2": "Informacion të detajuar për monumentet e Gjilanit",
            "about.li3": "Udhëzim personal për turistë dhe vizitorë",
            "about.li4": "Promovim i trashëgimisë kulturore të qytetit",
            "about.video_title": "Video Tur i Gjilanit",
            "about.video_desc": "Zbuloni bukuritë dhe monumentet e Gjilanit nëpërmjet kësaj video ekskluzive",
            "about.video_unsupported": "Shfletuesi juaj nuk e mbështet videon.",
            "about.video_download": "Shkarko videon këtu",

            /* ---------- CONTACT PAGE ---------- */
            "contact.page_title": "Kontakt",
            "contact.placeholder_name": "Emri",
            "contact.placeholder_email": "Email",
            "contact.placeholder_subject": "Subjekti",
            "contact.placeholder_message": "Mesazhi Juaj",
            "contact.btn_send": "Dërgo Mesazhin",
            "contact.our_location": "Lokacioni Ynë",
            "contact.call_us": "Na Telefononi"
        },

        en: {
            /* ---------- NAVIGATION ---------- */
            "nav.home": "Home",
            "nav.about": "About Us",
            "nav.property": "Properties",
            "nav.gallery": "Gallery",
            "nav.faq": "FAQ",
            "nav.blog": "News &amp; Events",
            "nav.contact": "Contact",
            "nav.dashboard": "Dashboard",
            "nav.logout": "Log Out",
            "nav.login": "Log In",
            "nav.register": "Sign Up",

            /* ---------- FOOTER ---------- */
            "footer.contact_title": "Contact Us",
            "footer.address": "Zija Prishtina St, Gjilan, Kosovo",
            "footer.hours": "Monday - Saturday: 09:00 - 18:00",
            "footer.pages_title": "Pages",
            "footer.explore_title": "Explore Gjilan",
            "footer.explore_monuments": "Monuments",
            "footer.explore_culture": "Culture",
            "footer.explore_education": "Education",
            "footer.explore_sport": "Sport",
            "footer.follow_title": "Follow Us",
            "footer.write_us": "Write to Us",

            /* ---------- GENERAL / REUSED ---------- */
            "general.view": "View",
            "general.login": "Log In",

            /* ---------- HOME PAGE ---------- */
            "home.hero_title": "Digital Ciceroni of the City of Gjilan",
            "home.hero_text": "Discover Gjilan differently: photograph an object and let the app recognize it automatically, giving you history, culture and information about the city's landmarks.",
            "home.btn_about": "About Us",
            "home.btn_objects": "Properties",

            "capture.kicker": "Digital Tourist Guide for Gjilan",
            "capture.heading": "Take a photo and let the homepage identify the object.",
            "capture.text_authed": "Start the camera, capture a real spot in Gjilan, and open the directions page once a match appears.",
            "capture.start_camera": "Start Camera",
            "capture.take_photo": "Take Photo",
            "capture.upload_photo": "Upload Photo",
            "capture.status_ready": "Ready to recognize",
            "capture.recognize": "Recognize Object",
            "capture.clear": "Clear",
            "capture.open_directions": "Open Directions",
            "capture.view_full_page": "View Full Page",
            "capture.recognized_object": "Recognized Object",
            "capture.no_result_yet": "Nothing recognized yet",
            "capture.waiting": "Waiting",
            "capture.result_summary_default": "Take a photo or upload an image to get started.",
            "capture.category": "Category",
            "capture.location": "Location",
            "capture.hours": "Hours",
            "capture.year": "Year",
            "capture.importance": "Importance",
            "capture.purpose": "Purpose",
            "capture.guest_pre": "To use photo object recognition, you must first",
            "capture.guest_login": "log in",
            "capture.guest_or": "or",
            "capture.guest_register": "sign up",

            "search.placeholder_query": "Search by name or keyword...",
            "search.placeholder_location": "Location in Gjilan",
            "search.all_categories": "All categories",
            "search.cat_monument": "Monument",
            "search.cat_museum": "Museum",
            "search.cat_park": "Park",
            "search.cat_building": "Building",
            "search.cat_religious": "Religious Site",
            "search.cat_cultural": "Cultural Site",
            "search.cat_historical": "Historical Site",
            "search.btn": "Search Object",

            "section.latest_listed": "Latest Listed Objects",
            "section.no_objects_yet": "No objects yet. Add from the Admin Panel.",
            "section.view_all_objects": "View All Objects",
            "section.new_objects": "New Objects of Gjilan",
            "section.no_new_objects": "Add new objects from the Admin Panel.",
            "section.gallery_title": "Object Gallery",
            "section.view_all_galleries": "View All Galleries",
            "section.monuments_title": "Monuments of Gjilan",
            "section.no_monuments": "Add monuments from the Admin Panel.",
            "section.partners_title": "Partners &amp; Activities",
            "section.blog_title": "Activities &amp; News from Gjilan",
            "section.no_news": "No news yet. Add from the Admin Panel.",
            "section.view_all_news": "View All News",

            "partner.cafe_name": "\u201cQendra\u201d Café Gjilan",
            "partner.cafe_desc": "Visit the most popular café in the center of Gjilan. Premium coffee, modern ambience.",
            "partner.uni_name": "University of Gjilan",
            "partner.uni_desc": "The public university of Gjilan — your choice for quality education.",
            "partner.culture_name": "Third Culture",
            "partner.culture_desc": "A cultural and arts center in Gjilan. Events, exhibitions and cultural activities.",

            /* ---------- ABOUT PAGE ---------- */
            "about.page_title": "About Us",
            "about.section_title": "About Ciceroni Digital",
            "about.subtitle": "The Digital Guide to Gjilan",
            "about.p1": "Ciceroni Digital is an innovative app that transforms the way tourists and visitors explore the city of Gjilan. Using advanced photo object-recognition technology, our app acts as a personal ciceroni — telling you about the monuments, historic sites and important landmarks of Gjilan.",
            "about.p2": "When visitors photograph an object in Gjilan, Ciceroni Digital recognizes it automatically and provides detailed information about its history, significance and meaning. This makes exploring the city more engaging, educational and accessible for everyone.",
            "about.li1": "Automatic object recognition via photo",
            "about.li2": "Detailed information about Gjilan's monuments",
            "about.li3": "Personal guidance for tourists and visitors",
            "about.li4": "Promotion of the city's cultural heritage",
            "about.video_title": "Video Tour of Gjilan",
            "about.video_desc": "Discover the beauty and monuments of Gjilan through this exclusive video",
            "about.video_unsupported": "Your browser does not support the video tag.",
            "about.video_download": "Download the video here",

            /* ---------- CONTACT PAGE ---------- */
            "contact.page_title": "Contact",
            "contact.placeholder_name": "Name",
            "contact.placeholder_email": "Email",
            "contact.placeholder_subject": "Subject",
            "contact.placeholder_message": "Your Message",
            "contact.btn_send": "Send Message",
            "contact.our_location": "Our Location",
            "contact.call_us": "Call Us"
        }
    };

    function getLang() {
        try {
            return localStorage.getItem(STORAGE_KEY) || DEFAULT_LANG;
        } catch (e) {
            return DEFAULT_LANG;
        }
    }

    function setLang(lang) {
        try {
            localStorage.setItem(STORAGE_KEY, lang);
        } catch (e) { /* storage unavailable, continue without persisting */ }
    }

    function translate(key, lang) {
        var table = DICT[lang] || DICT[DEFAULT_LANG];
        if (Object.prototype.hasOwnProperty.call(table, key)) {
            return table[key];
        }
        return DICT[DEFAULT_LANG][key] || key;
    }

    function applyLang(lang) {
        if (!DICT[lang]) {
            lang = DEFAULT_LANG;
        }

        document.documentElement.setAttribute("lang", lang);

        var nodes = document.querySelectorAll("[data-i18n]");
        for (var i = 0; i < nodes.length; i++) {
            var el = nodes[i];
            var key = el.getAttribute("data-i18n");
            var value = translate(key, lang);
            if (el.hasAttribute("data-i18n-html")) {
                el.innerHTML = value;
            } else {
                el.textContent = value;
            }
        }

        var placeholders = document.querySelectorAll("[data-i18n-placeholder]");
        for (var j = 0; j < placeholders.length; j++) {
            var pEl = placeholders[j];
            var pKey = pEl.getAttribute("data-i18n-placeholder");
            pEl.setAttribute("placeholder", translate(pKey, lang));
        }

        var buttons = document.querySelectorAll(".lang-btn");
        for (var k = 0; k < buttons.length; k++) {
            var btn = buttons[k];
            if (btn.getAttribute("data-lang") === lang) {
                btn.classList.add("active");
            } else {
                btn.classList.remove("active");
            }
        }

        setLang(lang);
    }

    function initSwitcher() {
        var buttons = document.querySelectorAll(".lang-btn");
        for (var i = 0; i < buttons.length; i++) {
            buttons[i].addEventListener("click", function (e) {
                e.preventDefault();
                applyLang(this.getAttribute("data-lang"));
            });
        }
    }

    document.addEventListener("DOMContentLoaded", function () {
        initSwitcher();
        applyLang(getLang());
    });
})();
