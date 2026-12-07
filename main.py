import math
import os
import shutil
import sqlite3

from kivy.lang import Builder
from kivy.metrics import dp
from kivy.properties import ListProperty, StringProperty
from kivy.uix.scrollview import ScrollView
from kivymd.app import MDApp
from kivymd.toast import toast
from kivymd.uix.boxlayout import MDBoxLayout
from kivymd.uix.button import MDFlatButton, MDRaisedButton
from kivymd.uix.card import MDCard
from kivymd.uix.dialog import MDDialog
from kivymd.uix.label import MDLabel
from kivymd.uix.textfield import MDTextField

KV = """
#:import dp kivy.metrics.dp
#:set BG (0.05, 0.07, 0.10, 1)
#:set CARD (0.08, 0.10, 0.14, 1)
#:set LINE (0.14, 0.18, 0.25, 1)
#:set GREEN (0.0, 0.6, 0.4, 1)
#:set MINT (0.1, 0.85, 0.6, 1)
#:set MUTED (0.55, 0.62, 0.72, 1)

<StatCard>:
    orientation: "vertical"
    padding: dp(14)
    spacing: dp(4)
    radius: [dp(16)]
    md_bg_color: CARD
    line_color: LINE
    size_hint_y: None
    height: dp(104)
    MDLabel:
        text: root.title
        font_size: "13sp"
        theme_text_color: "Custom"
        text_color: MUTED
    MDLabel:
        text: root.value
        bold: True
        font_size: "20sp"
        theme_text_color: "Custom"
        text_color: root.val_color

<Panel@MDCard>:
    orientation: "vertical"
    padding: dp(16)
    spacing: dp(12)
    radius: [dp(20)]
    md_bg_color: CARD
    line_color: LINE
    adaptive_height: True

<HeadBtn@MDFlatButton>:
    font_size: "12sp"
    theme_text_color: "Custom"
    text_color: 1, 1, 1, 1

ScreenManager:
    id: sm

    # ---------------------------------------------------------- CONNEXION
    MDScreen:
        name: "login"
        md_bg_color: BG
        MDBoxLayout:
            orientation: "vertical"
            MDBoxLayout:
                size_hint_y: None
                height: dp(56)
                padding: dp(16), 0
                MDLabel:
                    text: "Gestion Solde"
                    bold: True
                    font_size: "22sp"
            ScrollView:
                MDBoxLayout:
                    orientation: "vertical"
                    adaptive_height: True
                    padding: dp(20)
                    Panel:
                        padding: dp(20)
                        MDLabel:
                            text: "Connexion par code"
                            bold: True
                            font_size: "20sp"
                            adaptive_height: True
                        MDLabel:
                            text: "Entrez votre code personnel à 4 chiffres"
                            font_size: "13sp"
                            theme_text_color: "Custom"
                            text_color: MUTED
                            adaptive_height: True
                        MDCard:
                            size_hint_y: None
                            height: dp(56)
                            radius: [dp(14)]
                            md_bg_color: 0.06, 0.09, 0.16, 1
                            line_color: LINE
                            MDLabel:
                                text: app.pin_display
                                halign: "center"
                                font_size: "22sp"
                            MDIconButton:
                                icon: "eye-off" if not app.pin_visible else "eye"
                                pos_hint: {"center_y": .5}
                                on_release: app.toggle_pin()
                        MDGridLayout:
                            id: keypad
                            cols: 3
                            spacing: dp(10)
                            adaptive_height: True
                        MDRaisedButton:
                            text: "Valider"
                            size_hint_x: 1
                            md_bg_color: GREEN
                            on_release: app.valider()
                        MDFlatButton:
                            text: "Créer un compte"
                            size_hint_x: 1
                            line_color: LINE
                            on_release: app.creer_compte()

    # ------------------------------------------------------------ ACCUEIL
    MDScreen:
        name: "welcome"
        md_bg_color: BG
        MDBoxLayout:
            orientation: "vertical"
            MDBoxLayout:
                size_hint_y: None
                height: dp(56)
                padding: dp(16), 0
                MDLabel:
                    text: "Gestion Solde"
                    bold: True
                    font_size: "22sp"
            ScrollView:
                MDBoxLayout:
                    orientation: "vertical"
                    adaptive_height: True
                    padding: dp(20)
                    Panel:
                        padding: dp(20)
                        MDLabel:
                            text: "Session vérifiée · Base locale gest_compte.db"
                            font_size: "13sp"
                            theme_text_color: "Custom"
                            text_color: MINT
                            adaptive_height: True
                        MDLabel:
                            text: "Bienvenue dans votre espace de gestion"
                            bold: True
                            font_size: "30sp"
                            adaptive_height: True
                        MDLabel:
                            text: "Consultez vos mois de travail, vos jours de récupération, vos virements de solde en DA et vos dates de départ ou de retour."
                            theme_text_color: "Custom"
                            text_color: MUTED
                            adaptive_height: True
                        MDLabel:
                            text: "Mois enregistrés"
                            font_size: "13sp"
                            theme_text_color: "Custom"
                            text_color: MUTED
                            adaptive_height: True
                        MDLabel:
                            text: app.st_mois
                            bold: True
                            font_size: "24sp"
                            adaptive_height: True
                        MDLabel:
                            text: "Solde cumulé"
                            font_size: "13sp"
                            theme_text_color: "Custom"
                            text_color: MUTED
                            adaptive_height: True
                        MDLabel:
                            text: app.st_solde
                            bold: True
                            font_size: "24sp"
                            theme_text_color: "Custom"
                            text_color: MINT
                            adaptive_height: True
                        MDLabel:
                            text: "Colonnes actives"
                            font_size: "13sp"
                            theme_text_color: "Custom"
                            text_color: MUTED
                            adaptive_height: True
                        MDLabel:
                            text: "8"
                            bold: True
                            font_size: "24sp"
                            adaptive_height: True
                        MDRaisedButton:
                            text: "Accéder à la gestion  →"
                            size_hint_x: 1
                            md_bg_color: GREEN
                            on_release: sm.current = "main"
                        MDFlatButton:
                            text: "Se déconnecter"
                            size_hint_x: 1
                            line_color: LINE
                            on_release: app.deconnexion()

    # ----------------------------------------------------------- PRINCIPAL
    MDScreen:
        name: "main"
        md_bg_color: BG
        MDBoxLayout:
            orientation: "vertical"
            MDBoxLayout:
                size_hint_y: None
                height: dp(64)
                padding: dp(16), dp(8)
                MDLabel:
                    text: "Gestion Solde"
                    bold: True
                    font_size: "22sp"
                MDRaisedButton:
                    text: "Verrouiller"
                    md_bg_color: 0.11, 0.15, 0.22, 1
                    pos_hint: {"center_y": .5}
                    on_release: app.deconnexion()
            MDBottomNavigation:
                panel_color: 0.07, 0.09, 0.13, 1
                text_color_active: MINT
                text_color_normal: MUTED

                MDBottomNavigationItem:
                    name: "tab_tableau"
                    text: "Tableau"
                    icon: "view-grid-outline"
                    ScrollView:
                        MDBoxLayout:
                            orientation: "vertical"
                            adaptive_height: True
                            padding: dp(16)
                            spacing: dp(16)
                            MDLabel:
                                text: "Tableau de gestion & données"
                                bold: True
                                font_size: "28sp"
                                adaptive_height: True
                            MDLabel:
                                text: "Table compte · 8 colonnes · Stockage local hors-ligne"
                                theme_text_color: "Custom"
                                text_color: MUTED
                                adaptive_height: True
                            MDRaisedButton:
                                text: "+  Ajouter un mois"
                                size_hint_x: 1
                                md_bg_color: GREEN
                                on_release: app.op("add")
                            MDGridLayout:
                                cols: 2
                                spacing: dp(12)
                                adaptive_height: True
                                StatCard:
                                    title: "Solde cumulé"
                                    value: app.st_solde
                                    val_color: MINT
                                StatCard:
                                    title: "Mois enregistrés"
                                    value: app.st_mois
                                StatCard:
                                    title: "Jours travaillés"
                                    value: app.st_jt
                                StatCard:
                                    title: "Jours récupération"
                                    value: app.st_jr
                                    val_color: 1, 0.75, 0, 1
                            Panel:
                                MDLabel:
                                    text: "Opérations rapides"
                                    bold: True
                                    font_size: "18sp"
                                    adaptive_height: True
                                MDGridLayout:
                                    id: quick_ops
                                    cols: 2
                                    spacing: dp(8)
                                    adaptive_height: True
                            Panel:
                                MDTextField:
                                    hint_text: "Filtrer par mois, solde, date..."
                                    mode: "rectangle"
                                    on_text: app.set_filter(self.text)
                                MDBoxLayout:
                                    adaptive_height: True
                                    spacing: dp(8)
                                    MDLabel:
                                        text: "Lignes :"
                                        theme_text_color: "Custom"
                                        text_color: MUTED
                                        adaptive_height: True
                                        size_hint_x: None
                                        width: dp(60)
                                        pos_hint: {"center_y": .5}
                                    MDRaisedButton:
                                        id: per_btn
                                        text: "5"
                                        md_bg_color: 0.06, 0.09, 0.16, 1
                                        on_release: app.cycle_per_page()
                                MDBoxLayout:
                                    size_hint_y: None
                                    height: dp(40)
                                    md_bg_color: 0.09, 0.12, 0.19, 1
                                    HeadBtn:
                                        text: "ID"
                                        size_hint_x: .12
                                        on_release: app.sort_by(0)
                                    HeadBtn:
                                        text: "Mois"
                                        size_hint_x: .36
                                        on_release: app.sort_by(1)
                                    HeadBtn:
                                        text: "Jours"
                                        size_hint_x: .2
                                        on_release: app.sort_by(2)
                                    HeadBtn:
                                        text: "Solde"
                                        size_hint_x: .32
                                        on_release: app.sort_by(4)
                                MDBoxLayout:
                                    id: rows
                                    orientation: "vertical"
                                    adaptive_height: True
                                MDBoxLayout:
                                    adaptive_height: True
                                    spacing: dp(8)
                                    MDLabel:
                                        id: page_lbl
                                        text: "Page 1 / 1"
                                        font_size: "12sp"
                                        theme_text_color: "Custom"
                                        text_color: MUTED
                                    MDRaisedButton:
                                        text: "<"
                                        md_bg_color: 0.11, 0.15, 0.22, 1
                                        on_release: app.change_page(-1)
                                    MDRaisedButton:
                                        text: ">"
                                        md_bg_color: 0.11, 0.15, 0.22, 1
                                        on_release: app.change_page(1)

                MDBottomNavigationItem:
                    name: "tab_ops"
                    text: "Opérations"
                    icon: "file-document-plus-outline"
                    ScrollView:
                        MDBoxLayout:
                            orientation: "vertical"
                            adaptive_height: True
                            padding: dp(16)
                            spacing: dp(12)
                            MDLabel:
                                text: "Opérations"
                                bold: True
                                font_size: "28sp"
                                adaptive_height: True
                            MDBoxLayout:
                                id: all_ops
                                orientation: "vertical"
                                adaptive_height: True
                                spacing: dp(10)

                MDBottomNavigationItem:
                    name: "tab_banque"
                    text: "Banque"
                    icon: "bank-outline"
                    ScrollView:
                        MDBoxLayout:
                            orientation: "vertical"
                            adaptive_height: True
                            padding: dp(16)
                            spacing: dp(12)
                            MDLabel:
                                text: "Banque & Solde"
                                bold: True
                                font_size: "28sp"
                                adaptive_height: True
                            StatCard:
                                title: "Solde cumulé"
                                value: app.st_solde
                                val_color: MINT
                            MDLabel:
                                text: app.bank_text
                                adaptive_height: True

                MDBottomNavigationItem:
                    name: "tab_cols"
                    text: "Colonnes"
                    icon: "view-column-outline"
                    ScrollView:
                        MDBoxLayout:
                            orientation: "vertical"
                            adaptive_height: True
                            padding: dp(16)
                            spacing: dp(12)
                            MDLabel:
                                text: "Colonnes de la table compte"
                                bold: True
                                font_size: "24sp"
                                adaptive_height: True
                            MDLabel:
                                text: app.cols_text
                                adaptive_height: True

                MDBottomNavigationItem:
                    name: "tab_apk"
                    text: "APK"
                    icon: "cube-outline"
                    ScrollView:
                        MDBoxLayout:
                            orientation: "vertical"
                            adaptive_height: True
                            padding: dp(16)
                            spacing: dp(12)
                            MDLabel:
                                text: "Application Android"
                                bold: True
                                font_size: "24sp"
                                adaptive_height: True
                            MDLabel:
                                text: "Gestion Solde fonctionne hors-ligne. Les données sont stockées dans gest_compte.db sur le téléphone."
                                theme_text_color: "Custom"
                                text_color: MUTED
                                adaptive_height: True
"""

COLUMNS = [
    ("id", "ID"),
    ("mois", "Mois"),
    ("jours_travailles", "Jours travaillés"),
    ("jours_recuperation", "Jours récupération"),
    ("solde", "Solde (DA)"),
    ("date_depart", "Date départ"),
    ("date_retour", "Date retour"),
    ("banque", "Banque"),
]
NUMERIC = {"jours_travailles": int, "jours_recuperation": int, "solde": float}

OPS = [
    ("Ajouter un mois", "add"),
    ("Mise à jour", "upd"),
    ("Recherche ID", "find"),
    ("Supprimer un mois", "del"),
    ("Dates départ/retour", "dates"),
    ("Banque & Solde", "bank"),
    ("Gestion colonnes", "cols"),
    ("Base de données", "db"),
]


def fmt(v):
    return f"{float(v or 0):,.2f}".replace(",", " ").replace(".", ",")


class StatCard(MDCard):
    title = StringProperty("")
    value = StringProperty("")
    val_color = ListProperty([1, 1, 1, 1])


class GestionApp(MDApp):
    pin = StringProperty("")
    pin_visible = False
    pin_display = StringProperty("–  –  –  –")
    st_solde = StringProperty("0,00 DA")
    st_mois = StringProperty("0")
    st_jt = StringProperty("0 j")
    st_jr = StringProperty("0 j")
    bank_text = StringProperty("")
    cols_text = StringProperty("")

    sort_idx = 0
    sort_asc = True
    page = 0
    per_page = 5
    filt = ""
    dlg = None

    # ------------------------------------------------------------ base
    def build(self):
        self.theme_cls.theme_style = "Dark"
        self.theme_cls.primary_palette = "Green"
        self.db_path = os.path.join(self.user_data_dir, "gest_compte.db")
        self.init_db()
        return Builder.load_string(KV)

    def q(self, sql, args=(), fetch=False):
        con = sqlite3.connect(self.db_path)
        try:
            cur = con.execute(sql, args)
            rows = cur.fetchall() if fetch else None
            con.commit()
            return rows
        finally:
            con.close()

    def init_db(self):
        self.q(
            "CREATE TABLE IF NOT EXISTS compte ("
            "id INTEGER PRIMARY KEY AUTOINCREMENT, mois TEXT NOT NULL,"
            "jours_travailles INTEGER DEFAULT 0, jours_recuperation INTEGER DEFAULT 0,"
            "solde REAL DEFAULT 0, date_depart TEXT DEFAULT '',"
            "date_retour TEXT DEFAULT '', banque TEXT DEFAULT '')"
        )
        self.q("CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY, code TEXT NOT NULL)")
        # Données de démarrage (une seule fois) : 3 mois, 66 j, 14 j, 262 700 DA
        if self.q("PRAGMA user_version", fetch=True)[0][0] == 0:
            demo = [
                ("Janvier / 2026", 22, 5, 85000, "2026-01-01", "2026-01-31", "CCP"),
                ("Février / 2026", 20, 4, 82700, "2026-02-01", "2026-02-28", "CCP"),
                ("Mars / 2026", 24, 5, 95000, "2026-03-01", "2026-03-31", "CCP"),
            ]
            for row in demo:
                self.q(
                    "INSERT INTO compte (mois,jours_travailles,jours_recuperation,solde,"
                    "date_depart,date_retour,banque) VALUES (?,?,?,?,?,?,?)", row)
            self.q("PRAGMA user_version = 1")

    def on_start(self):
        # Clavier numérique
        keypad = self.root.ids.keypad
        for k in "123456789":
            keypad.add_widget(self.key_btn(k, lambda *_, k=k: self.press(k)))
        keypad.add_widget(self.key_btn("Effacer", lambda *_: self.clear_pin(), "12sp"))
        keypad.add_widget(self.key_btn("0", lambda *_: self.press("0")))
        keypad.add_widget(self.key_btn("<", lambda *_: self.back_pin()))
        # Boutons d'opérations
        for label, key in OPS:
            quick = MDRaisedButton(
                text=label, size_hint_x=1, font_size="12sp",
                md_bg_color=(0.95, 0.96, 0.98, 1) if key == "add" else (0.06, 0.09, 0.16, 1),
                theme_text_color="Custom",
                text_color=(0, 0, 0, 1) if key == "add" else (1, 1, 1, 1),
                on_release=lambda *_, key=key: self.op(key),
            )
            self.root.ids.quick_ops.add_widget(quick)
            full = MDRaisedButton(
                text=label, size_hint_x=1,
                md_bg_color=(0.11, 0.15, 0.22, 1),
                on_release=lambda *_, key=key: self.op(key),
            )
            self.root.ids.all_ops.add_widget(full)
        self.cols_text = "\n".join(f"{i + 1}. {name}  ({col})" for i, (col, name) in enumerate(COLUMNS))
        self.refresh()

    def key_btn(self, text, cb, size="20sp"):
        return MDRaisedButton(
            text=text, size_hint=(1, None), height=dp(56), font_size=size,
            md_bg_color=(0.11, 0.15, 0.22, 1), on_release=cb,
        )

    # ------------------------------------------------------- connexion
    def update_pin_display(self):
        shown = []
        for i in range(4):
            if i < len(self.pin):
                shown.append(self.pin[i] if self.pin_visible else "•")
            else:
                shown.append("–")
        self.pin_display = "   ".join(shown)

    def press(self, k):
        if len(self.pin) < 4:
            self.pin += k
            self.update_pin_display()

    def back_pin(self):
        self.pin = self.pin[:-1]
        self.update_pin_display()

    def clear_pin(self):
        self.pin = ""
        self.update_pin_display()

    def toggle_pin(self):
        self.pin_visible = not self.pin_visible
        self.update_pin_display()

    def valider(self):
        if len(self.pin) != 4:
            toast("Entrez 4 chiffres")
            return
        rows = self.q("SELECT code FROM users LIMIT 1", fetch=True)
        if not rows:
            toast("Aucun compte : appuyez sur « Créer un compte »")
        elif rows[0][0] == self.pin:
            self.clear_pin()
            self.refresh()
            self.root.current = "welcome"
        else:
            toast("Code incorrect")
            self.clear_pin()

    def creer_compte(self):
        if len(self.pin) != 4:
            toast("Choisissez d'abord un code à 4 chiffres")
            return
        if self.q("SELECT code FROM users LIMIT 1", fetch=True):
            toast("Un compte existe déjà")
            return
        self.q("INSERT INTO users (code) VALUES (?)", (self.pin,))
        toast("Compte créé")
        self.clear_pin()

    def deconnexion(self):
        self.clear_pin()
        self.root.current = "login"

    # --------------------------------------------------------- données
    def refresh(self):
        n, jt, jr, sol = self.q(
            "SELECT COUNT(*), COALESCE(SUM(jours_travailles),0),"
            "COALESCE(SUM(jours_recuperation),0), COALESCE(SUM(solde),0) FROM compte",
            fetch=True,
        )[0]
        self.st_mois = str(n)
        self.st_jt = f"{jt} j"
        self.st_jr = f"{jr} j"
        self.st_solde = f"{fmt(sol)} DA"
        banks = self.q(
            "SELECT CASE WHEN banque='' THEN '(sans banque)' ELSE banque END, SUM(solde)"
            " FROM compte GROUP BY 1", fetch=True)
        self.bank_text = "\n".join(f"{b} : {fmt(s)} DA" for b, s in banks) or "Aucune donnée"
        self.build_table()

    def all_rows(self):
        rows = self.q("SELECT id,mois,jours_travailles,jours_recuperation,solde,"
                      "date_depart,date_retour,banque FROM compte", fetch=True)
        f = self.filt.lower()
        if f:
            rows = [r for r in rows if any(f in str(c).lower() for c in r)]
        i = self.sort_idx
        rows.sort(key=lambda r: (r[i] is None, r[i] if r[i] is not None else 0),
                  reverse=not self.sort_asc)
        return rows

    def build_table(self):
        rows = self.all_rows()
        pages = max(1, math.ceil(len(rows) / self.per_page))
        self.page = min(self.page, pages - 1)
        start = self.page * self.per_page
        box = self.root.ids.rows
        box.clear_widgets()
        for r in rows[start:start + self.per_page]:
            line = MDBoxLayout(size_hint_y=None, height=dp(44), padding=(dp(8), 0))
            for val, w in ((r[0], .12), (r[1], .36), (r[2], .2), (fmt(r[4]), .32)):
                line.add_widget(MDLabel(text=str(val), size_hint_x=w, font_size="13sp"))
            box.add_widget(line)
        self.root.ids.page_lbl.text = f"Page {self.page + 1} / {pages} · {len(rows)} entrée(s)"

    def set_filter(self, text):
        self.filt = text.strip()
        self.page = 0
        self.build_table()

    def sort_by(self, idx):
        if self.sort_idx == idx:
            self.sort_asc = not self.sort_asc
        else:
            self.sort_idx, self.sort_asc = idx, True
        self.build_table()

    def cycle_per_page(self):
        opts = [5, 10, 20]
        self.per_page = opts[(opts.index(self.per_page) + 1) % len(opts)]
        self.root.ids.per_btn.text = str(self.per_page)
        self.page = 0
        self.build_table()

    def change_page(self, d):
        rows = self.all_rows()
        pages = max(1, math.ceil(len(rows) / self.per_page))
        self.page = max(0, min(pages - 1, self.page + d))
        self.build_table()

    # ---------------------------------------------------------- dialogues
    def form(self, title, fields, on_ok):
        box = MDBoxLayout(orientation="vertical", spacing=dp(8), adaptive_height=True,
                          padding=(0, dp(8)))
        tfs = {}
        for key, label in fields:
            tf = MDTextField(hint_text=label, mode="rectangle")
            box.add_widget(tf)
            tfs[key] = tf
        sv = ScrollView(size_hint_y=None, height=dp(min(100 + 72 * len(fields), 340)))
        sv.add_widget(box)
        self.dlg = MDDialog(
            title=title, type="custom", content_cls=sv,
            buttons=[
                MDFlatButton(text="Annuler", on_release=lambda *_: self.dlg.dismiss()),
                MDRaisedButton(text="OK", on_release=lambda *_: self.submit(on_ok, tfs)),
            ],
        )
        self.dlg.open()

    def submit(self, on_ok, tfs):
        vals = {k: t.text.strip() for k, t in tfs.items()}
        try:
            msg = on_ok(vals)
        except ValueError:
            toast("Valeur numérique invalide")
            return
        if msg:
            toast(msg)
            return
        self.dlg.dismiss()
        self.refresh()

    def info(self, title, text):
        self.dlg = MDDialog(title=title, text=text,
                            buttons=[MDFlatButton(text="Fermer", on_release=lambda *_: self.dlg.dismiss())])
        self.dlg.open()

    def conv(self, key, s):
        cast = NUMERIC[key]
        return cast(s.replace(",", ".").replace(" ", "")) if s else cast(0)

    def exists(self, rid):
        return bool(self.q("SELECT 1 FROM compte WHERE id=?", (int(rid),), fetch=True))

    # --------------------------------------------------------- opérations
    def op(self, key):
        getattr(self, f"op_{key}")()

    def op_add(self):
        fields = [(c, n) for c, n in COLUMNS if c != "id"]

        def ok(v):
            if not v["mois"]:
                return "Le mois est obligatoire"
            self.q(
                "INSERT INTO compte (mois,jours_travailles,jours_recuperation,solde,"
                "date_depart,date_retour,banque) VALUES (?,?,?,?,?,?,?)",
                (v["mois"], self.conv("jours_travailles", v["jours_travailles"]),
                 self.conv("jours_recuperation", v["jours_recuperation"]),
                 self.conv("solde", v["solde"]), v["date_depart"], v["date_retour"], v["banque"]),
            )

        self.form("Ajouter un mois", fields, ok)

    def op_upd(self):
        fields = [("id", "ID du mois à modifier")] + [(c, n) for c, n in COLUMNS if c != "id"]

        def ok(v):
            if not v["id"] or not self.exists(v["id"]):
                return "ID introuvable"
            sets, args = [], []
            for c, _ in COLUMNS[1:]:
                if v[c]:
                    sets.append(f"{c}=?")
                    args.append(self.conv(c, v[c]) if c in NUMERIC else v[c])
            if not sets:
                return "Rien à modifier"
            self.q(f"UPDATE compte SET {', '.join(sets)} WHERE id=?", (*args, int(v["id"])))

        self.form("Mise à jour (champs vides = inchangés)", fields, ok)

    def op_find(self):
        def ok(v):
            if not v["id"].isdigit():
                return "ID invalide"
            r = self.q("SELECT * FROM compte WHERE id=?", (int(v["id"]),), fetch=True)
            if not r:
                return "ID introuvable"
            txt = "\n".join(f"{n} : {r[0][i]}" for i, (_, n) in enumerate(COLUMNS))
            self.dlg.dismiss()
            self.info(f"Enregistrement {v['id']}", txt)

        self.form("Recherche par ID", [("id", "ID")], ok)

    def op_del(self):
        def ok(v):
            if not v["id"].isdigit() or not self.exists(v["id"]):
                return "ID introuvable"
            self.q("DELETE FROM compte WHERE id=?", (int(v["id"]),))

        self.form("Supprimer un mois", [("id", "ID à supprimer")], ok)

    def op_dates(self):
        fields = [("id", "ID"), ("date_depart", "Date de départ"), ("date_retour", "Date de retour")]

        def ok(v):
            if not v["id"].isdigit() or not self.exists(v["id"]):
                return "ID introuvable"
            self.q("UPDATE compte SET date_depart=?, date_retour=? WHERE id=?",
                   (v["date_depart"], v["date_retour"], int(v["id"])))

        self.form("Dates départ / retour", fields, ok)

    def op_bank(self):
        fields = [("id", "ID"), ("banque", "Banque"), ("solde", "Solde (DA)")]

        def ok(v):
            if not v["id"].isdigit() or not self.exists(v["id"]):
                return "ID introuvable"
            self.q("UPDATE compte SET banque=?, solde=? WHERE id=?",
                   (v["banque"], self.conv("solde", v["solde"]), int(v["id"])))

        self.form("Banque & Solde", fields, ok)

    def op_cols(self):
        self.info("Colonnes de la table compte", self.cols_text)

    def op_db(self):
        n = self.q("SELECT COUNT(*) FROM compte", fetch=True)[0][0]
        size = os.path.getsize(self.db_path) // 1024
        self.dlg = MDDialog(
            title="Base de données SQLite",
            text=(f"Fichier : gest_compte.db ({size} Ko)\nTable : compte\n"
                  f"Entrées : {n}\n\n{self.db_path}"),
            buttons=[
                MDFlatButton(text="Sauvegarder", on_release=lambda *_: self.db_backup()),
                MDFlatButton(text="Restaurer", on_release=lambda *_: self.db_restore()),
                MDFlatButton(text="Vider", on_release=lambda *_: self.db_clear()),
            ],
        )
        self.dlg.open()

    def backup_path(self):
        return os.path.join(self.user_data_dir, "gest_compte_backup.db")

    def db_backup(self):
        shutil.copyfile(self.db_path, self.backup_path())
        self.dlg.dismiss()
        toast("Sauvegarde créée")

    def db_restore(self):
        if not os.path.exists(self.backup_path()):
            toast("Aucune sauvegarde trouvée")
            return
        shutil.copyfile(self.backup_path(), self.db_path)
        self.dlg.dismiss()
        self.refresh()
        toast("Base restaurée")

    def db_clear(self):
        self.q("DELETE FROM compte")
        self.q("DELETE FROM sqlite_sequence WHERE name='compte'")
        self.dlg.dismiss()
        self.refresh()
        toast("Table vidée")


if __name__ == "__main__":
    GestionApp().run()
