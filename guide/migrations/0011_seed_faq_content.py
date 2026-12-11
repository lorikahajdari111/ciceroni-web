from django.db import migrations


FAQS = [
    (
        "Si mund të arrij në Gjilan nga Prishtina?",
        "Gjilani ndodhet rreth 45 km nga Prishtina. Mund të udhëtoni me makinë përmes autostradës "
        "R7 (rreth 40-50 minuta), ose me autobus të linjës Prishtinë-Gjilan që niset rregullisht nga "
        "stacioni kryesor i autobusëve në Prishtinë.",
        0,
    ),
    (
        "Cilat janë objektet kryesore turistike që duhet t'i vizitoj në Gjilan?",
        "Disa nga vendet më të vizituara janë Xhamia e Madhe (Xhamia e Hasan Pashës), Kalaja e Gjilanit, "
        "Muzeu i Gjilanit, si dhe sheshi qendror i qytetit. Të gjitha këto i gjeni të listuara me detaje "
        "në seksionin \"Objektet\" të faqes.",
        1,
    ),
    (
        "A ka nevojë për biletë hyrjeje për t'i vizituar objektet e Gjilanit?",
        "Shumica e objekteve dhe monumenteve publike në Gjilan mund të vizitohen falas. Për muze ose "
        "vizita të organizuara me udhërrëfyes mund të ketë një pagesë simbolike — kontrolloni faqen e "
        "secilit objekt ose na kontaktoni për informacione të sakta.",
        2,
    ),
    (
        "Si funksionon njohja e objekteve me anë të fotografisë?",
        "Nga faqja kryesore, nëse jeni të kyçur në llogarinë tuaj, mund të bëni një fotografi ose të "
        "ngarkoni një imazh të një objekti/monumenti në Gjilan, dhe sistemi përpiqet ta identifikojë atë "
        "duke ju treguar detaje si historia, vendndodhja dhe orari i vizitave.",
        3,
    ),
    (
        "Si mund të bëhem pjesë e platformës si udhërrëfyes apo të kontribuoj me informacione?",
        "Na kontaktoni përmes faqes \"Kontakt\" me të dhënat tuaja dhe përshkrimin e kontributit që doni "
        "të bëni. Ekipi ynë do t'ju kthejë përgjigje sa më shpejt.",
        4,
    ),
]


def seed_faqs(apps, schema_editor):
    FAQ = apps.get_model('guide', 'FAQ')
    # Mos i dyfisho nëse ekzistojnë tashmë pyetje (p.sh. rulim i dytë)
    if FAQ.objects.exists():
        return
    for question, answer, order in FAQS:
        FAQ.objects.create(
            question=question,
            answer=answer,
            order=order,
            is_published=True,
        )


def remove_faqs(apps, schema_editor):
    FAQ = apps.get_model('guide', 'FAQ')
    FAQ.objects.filter(question__in=[q for q, _, _ in FAQS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ('guide', '0010_faq_submitted_by'),
    ]

    operations = [
        migrations.RunPython(seed_faqs, remove_faqs),
    ]
