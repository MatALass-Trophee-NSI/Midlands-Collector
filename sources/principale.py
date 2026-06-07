import tkinter as tk
from PIL import Image, ImageTk
from affichage import generer_carte
import random
import os

from stats_personnage import Personnage
from Coffre import CoffreObj
from mob import Monstre
import Objet

TAILLE_IMAGE = 60
VIEW_SIZE = 400
NOMBRE_MOBS = 40
n = 60

root = tk.Tk()
root.title("RPG NSI")
root.attributes("-fullscreen", True)
sw, sh = root.winfo_screenwidth(), root.winfo_screenheight()

def charger_image(chemin, couleur_secours="blue"):
    try: return Image.open(chemin).convert("RGBA")
    except: return Image.new('RGBA', (TAILLE_IMAGE, TAILLE_IMAGE), couleur_secours)

def img_tk(chemin, couleur_secours="red", t=(TAILLE_IMAGE, TAILLE_IMAGE)):
    try: return ImageTk.PhotoImage(Image.open(chemin).convert("RGBA").resize(t, Image.NEAREST))
    except: return ImageTk.PhotoImage(Image.new('RGBA', t, couleur_secours))

pil_face = charger_image('../dossier_image/image_personnage/personnage_face.png', "blue")
pil_dos = charger_image('../dossier_image/image_personnage/personnage_dos.png', "navy")
pil_gauche = charger_image('../dossier_image/image_personnage/personnage_gauche.png', "cyan")
pil_droit = charger_image('../dossier_image/image_personnage/personnage_droit.png', "teal")

pil_ferme = charger_image('../dossier_image/coffre/coffre_ferme.png', "brown")
pil_ouvert = charger_image('../dossier_image/coffre/coffre_ouvert.png', "yellow")
pil_shop = charger_image('../dossier_image/shop/shop.png', "orange")

try: c, image_pil_orig = generer_carte(n=n, type_map="Normale")
except TypeError: c, image_pil_orig = generer_carte(n=n)

scale = min(sw / (n*TAILLE_IMAGE), sh / (n*TAILLE_IMAGE))
taille_case = int(TAILLE_IMAGE * scale)
w_map, h_map = int(n * TAILLE_IMAGE * scale), int(n * TAILLE_IMAGE * scale)

face_img = ImageTk.PhotoImage(pil_face.resize((taille_case, taille_case), Image.NEAREST))
dos_img = ImageTk.PhotoImage(pil_dos.resize((taille_case, taille_case), Image.NEAREST))
gauche_img = ImageTk.PhotoImage(pil_gauche.resize((taille_case, taille_case), Image.NEAREST))
droite_img = ImageTk.PhotoImage(pil_droit.resize((taille_case, taille_case), Image.NEAREST))

img_coffre_ferme = ImageTk.PhotoImage(pil_ferme.resize((taille_case, taille_case), Image.NEAREST))
img_coffre_ouvert = ImageTk.PhotoImage(pil_ouvert.resize((taille_case, taille_case), Image.NEAREST))
img_shop_tk = ImageTk.PhotoImage(pil_shop.resize((taille_case, taille_case), Image.NEAREST))

canvas = tk.Canvas(root, width=sw, height=sh, bg="black")
canvas.pack(fill="both", expand=True)
canvas_img_id = canvas.create_image(0, 0, anchor="nw")

direction_perso = "face"
zoom_img_id, mon_zoom = None, None
z_l, z_t = 0, 0

log_combat = []
coffres_actifs, mobs_actifs, projs = [], [], []
shop_actif, boss_actif = None, None
case_x, case_y = n//2, n//2
map_x, map_y = 0, 0
type_map = "Normale"
sauvegardes = {}

fenetre_craft, fenetre_boutique = None, None

joueur = Personnage(HP=100, force=15, nom="Joueur", espèce="Humain")
PRIX_VENTE = {"Commun": 5, "Rare": 20, "Special": 50, "Epic": 150, "Légendaire": 500, "Mythique": 1500, "Divin": 2500, "Démoniaque": 5000}

def ecran_mort():
    canvas.create_rectangle(0, 0, sw, sh, fill="black")
    canvas.create_text(sw/2, sh/2 - 80, text="VOUS ETES MORT", fill="red", font=("Arial", 60, "bold"))
    b = tk.Button(root, text="Quitter", font=("Arial", 20), bg="#8b0000", fg="white", command=root.destroy)
    b.place(relx=0.5, rely=0.6, anchor="center")

def log_msg(texte, couleur):
    log_combat.append({"texte": texte, "couleur": couleur})
    if len(log_combat) > 8: log_combat.pop(0)
    maj_log()
    root.after(3000, suppr_msg)

def suppr_msg():
    if len(log_combat) > 0:
        log_combat.pop(0)
        maj_log()

def maj_log():
    canvas.delete("log")
    for i, msg in enumerate(log_combat):
        canvas.create_text(sw - (VIEW_SIZE/2), VIEW_SIZE + 170 + (i*20), text=msg["texte"], fill=msg["couleur"], font=("Arial", 11, "bold"), tags="log")

def maj_interface():
    canvas.delete("hud")
    x_base = sw - VIEW_SIZE + 50
    y_base = VIEW_SIZE + 40
    larg = VIEW_SIZE - 100

    total = sum(len(lst) for lst in Objet.DICTIONNAIRE_OBJETS.values())
    trouves = sum(len(lst) for lst in joueur.collection.découvert.values())

    if trouves >= total: txt_quete = "QUETE FINIE !"
    else: txt_quete = "Quête : " + str(trouves) + "/" + str(total)
    canvas.create_text(sw - (VIEW_SIZE/2), VIEW_SIZE + 15, text=txt_quete, fill="#ffd700", font=("Arial", 12, "bold"), tags="hud")

    p_hp = max(0, min(1, joueur.stats.HP / joueur.max_hp))
    canvas.create_rectangle(x_base, y_base, x_base + larg, y_base + 20, fill="#333", tags="hud")
    canvas.create_rectangle(x_base, y_base, x_base + (larg * p_hp), y_base + 20, fill="green", tags="hud")
    canvas.create_text(x_base + larg/2, y_base + 10, text=f"HP: {int(joueur.stats.HP)}/{joueur.max_hp}", fill="white", font=("Arial", 10, "bold"), tags="hud")

    y_base += 25
    p_mp = max(0, min(1, joueur.mp / joueur.max_mp))
    canvas.create_rectangle(x_base, y_base, x_base + larg, y_base + 15, fill="#333", tags="hud")
    canvas.create_rectangle(x_base, y_base, x_base + (larg * p_mp), y_base + 15, fill="#0088ff", tags="hud")
    canvas.create_text(x_base + larg/2, y_base + 7, text=f"MP: {int(joueur.mp)}/{joueur.max_mp}", fill="white", font=("Arial", 9), tags="hud")

    y_base += 20
    p_xp = max(0, min(1, joueur.exp / joueur.exp_max))
    canvas.create_rectangle(x_base, y_base, x_base + larg, y_base + 10, fill="#222", tags="hud")
    canvas.create_rectangle(x_base, y_base, x_base + (larg * p_xp), y_base + 10, fill="cyan", tags="hud")

    y_base += 25
    canvas.create_text(x_base, y_base, text=f"Niv.{joueur.niveau}", fill="gold", font=("Arial", 14, "bold"), anchor="w", tags="hud")
    canvas.create_text(x_base + larg, y_base, text=f"{joueur.argent} Or", fill="gold", font=("Arial", 14, "bold"), anchor="e", tags="hud")

joueur.callback_message = log_msg
joueur.callback_hud = maj_interface

def recup_nom(item):
    try: return item.obj
    except:
        try: return item.nature
        except: return "Objet"

def clic_zoom(event):
    cx = int((z_l + event.x - (sw - VIEW_SIZE)) // TAILLE_IMAGE)
    cy = int((z_t + event.y) // TAILLE_IMAGE)

    for cf in coffres_actifs:
        if cx == cf["x"] and cy == cf["y"]:
            if event.num == 1 and not cf["ouvert"]:
                canvas.itemconfig(cf["id"], image=img_coffre_ouvert)
                cf["ouvert"] = True
                maj_zoom()
            elif event.num == 3 and cf["ouvert"]:
                fen = tk.Toplevel(root)
                fen.title("Coffre")
                fen.geometry("300x250")
                fen.configure(bg="#f4e4bc")

                if not getattr(cf["donnees"], "est_vide", False):
                    item = cf["donnees"].item_contenu
                    joueur.nouvelle_Item(item)
                    cf["donnees"].est_vide = True
                    pieces = random.randint(15, 40)
                    joueur.argent += pieces
                    nom_i = recup_nom(item)
                    log_msg(f"+ {nom_i.replace('_', ' ')}", "white")
                    log_msg(f"+ {pieces} Or", "#ffd700")
                    tk.Label(fen, text="Tresor !", font=("Arial", 14, "bold"), bg="#f4e4bc").pack(pady=15)
                    tk.Label(fen, text=f"Recu:\n- {nom_i.replace('_', ' ')}\n- {pieces} Or", font=("Arial", 12), bg="#f4e4bc").pack(pady=20)
                    maj_interface()
                else:
                    tk.Label(fen, text="Vide", font=("Arial", 14, "bold"), bg="#f4e4bc").pack(pady=15)
                tk.Button(fen, text="OK", command=fen.destroy).pack()
            return
    if shop_actif and cx == shop_actif["x"] and cy == shop_actif["y"]:
        ouvrir_shop()

def maj_zoom():
    global zoom_img_id, mon_zoom, z_l, z_t
    px = case_x * TAILLE_IMAGE + 30
    py = case_y * TAILLE_IMAGE + 30
    z_l = max(px - VIEW_SIZE//2, 0)
    z_t = max(py - VIEW_SIZE//2, 0)
    droite = min(px + VIEW_SIZE//2, image_pil_orig.width)
    bas = min(py + VIEW_SIZE//2, image_pil_orig.height)

    zone = image_pil_orig.crop((z_l, z_t, droite, bas)).convert("RGBA")

    for cf in coffres_actifs:
        c_x, c_y = cf["x"] * TAILLE_IMAGE, cf["y"] * TAILLE_IMAGE
        if z_l <= c_x <= droite and z_t <= c_y <= bas:
            img = pil_ouvert if cf["ouvert"] else pil_ferme
            img = img.resize((60, 60), Image.NEAREST)
            zone.paste(img, (c_x - z_l, c_y - z_t), img)

    if shop_actif:
        s_x, s_y = shop_actif["x"] * TAILLE_IMAGE, shop_actif["y"] * TAILLE_IMAGE
        if z_l <= s_x <= droite and z_t <= s_y <= bas:
            img = pil_shop.resize((60, 60), Image.NEAREST)
            zone.paste(img, (s_x - z_l, s_y - z_t), img)

    for m in mobs_actifs:
        m_x, m_y = m["x"] * TAILLE_IMAGE, m["y"] * TAILLE_IMAGE
        if z_l <= m_x <= droite and z_t <= m_y <= bas:
            try:
                img = charger_image(f'../dossier_image/mobs/{m["nom_fichier"]}', "red").resize((60, 60), Image.NEAREST)
                zone.paste(img, (m_x - z_l, m_y - z_t), img)
            except: pass

    dic_perso = {"face": pil_face, "dos": pil_dos, "gauche": pil_gauche, "droite": pil_droit}
    img_p = dic_perso.get(direction_perso, pil_face).resize((60, 60), Image.NEAREST)
    zone.paste(img_p, (px - z_l - 30, py - z_t - 60), img_p)

    mon_zoom = ImageTk.PhotoImage(zone.resize((VIEW_SIZE, VIEW_SIZE), Image.NEAREST))

    if zoom_img_id is None:
        zoom_img_id = canvas.create_image(sw - VIEW_SIZE, 0, image=mon_zoom, anchor="nw")
        canvas.tag_bind(zoom_img_id, "<Button-1>", clic_zoom)
        canvas.tag_bind(zoom_img_id, "<Button-3>", clic_zoom)
    else:
        canvas.itemconfig(zoom_img_id, image=mon_zoom)
    canvas.mon_zoom = mon_zoom

def lancer_magie(evt):
    if joueur.mp >= 10:
        joueur.mp -= 10
        log_msg("Boule de Feu !", "orange")
        maj_interface()
        dx, dy = 0, 0
        if direction_perso == "dos": dy = -1
        elif direction_perso == "face": dy = 1
        elif direction_perso == "gauche": dx = -1
        elif direction_perso == "droite": dx = 1
        dmg = 20 + joueur.stats.magie
        id_proj = canvas.create_oval(case_x*taille_case, case_y*taille_case, (case_x+1)*taille_case, (case_y+1)*taille_case, fill="orange", outline="red")
        projs.append({"id": id_proj, "x": case_x, "y": case_y, "dx": dx, "dy": dy, "degats": dmg})
        boucle_magie()

def boucle_magie():
    for p in projs[:]:
        p["x"] += p["dx"]
        p["y"] += p["dy"]
        canvas.coords(p["id"], p["x"]*taille_case, p["y"]*taille_case, (p["x"]+1)*taille_case, (p["y"]+1)*taille_case)
        if p["x"] < 0 or p["x"] >= n or p["y"] < 0 or p["y"] >= n or sum(c.grille[p["y"]][p["x"]].getChemin()) == 0:
            canvas.delete(p["id"])
            projs.remove(p)
            continue
        cible = None
        if boss_actif and boss_actif["x"] <= p["x"] <= boss_actif["x"]+1 and boss_actif["y"] <= p["y"] <= boss_actif["y"]+1: cible = boss_actif
        else:
            for m in mobs_actifs:
                if m["x"] == p["x"] and m["y"] == p["y"]: cible = m
        if cible:
            taper(cible, p["degats"])
            canvas.delete(p["id"])
            projs.remove(p)
    if len(projs) > 0: root.after(50, boucle_magie)


def ouvrir_craft(evt):
    global fenetre_craft
    try:
        if fenetre_craft and fenetre_craft.winfo_exists():
            fenetre_craft.lift()
            return
    except: pass
    fenetre_craft = tk.Toplevel(root)
    fenetre_craft.title("Etabli")
    fenetre_craft.geometry("350x400")
    fenetre_craft.configure(bg="#3b2f2f")
    tk.Label(fenetre_craft, text="Artisanat", font=("Arial", 16, "bold"), bg="#3b2f2f", fg="white").pack(pady=10)

    recettes = [
        {"nom": "Plastron_en_fer", "ingr": [("Rondin_de_bois", 3), ("Insecte", 2)]},
        {"nom": "Potion_Mana", "ingr": [("Légume", 1), ("Boule_De_Slime", 1)]},
        {"nom": "Bâton_en_bois", "ingr": [("Rondin_de_bois", 5)]},
        {"nom": "Epée_Divine", "ingr": [("Orbe_Démoniaque", 1), ("Statuette", 1)]}
    ]

    def action_craft(rec):
        inv = joueur.inventaire
        try: liste = inv.stuff
        except: liste = inv.inventaire

        noms = [recup_nom(i) for i in liste]

        for ing, qte in rec["ingr"]:
            if noms.count(ing) < qte:
                log_msg("Pas assez d'ingredients", "red")
                return

        for ing, qte in rec["ingr"]:
            for _ in range(qte):
                inv.enlever_item(ing)
            log_msg(f"- {qte}x {ing.replace('_', ' ')}", "orange")

        rarete_item = "Rare"
        for r, items_list in Objet.DICTIONNAIRE_OBJETS.items():
            if rec["nom"] in items_list:
                rarete_item = r
                break

        joueur.nouvelle_Item(Objet.Objet_simple(rec["nom"], rarete_item))
        log_msg(f"Craft : + {rec['nom'].replace('_', ' ')} !", "#1eff00")
        maj_interface()

    for r in recettes:
        txt = r['nom'] + "\n" + " + ".join([str(q) + "x " + i for i, q in r["ingr"]])
        tk.Button(fenetre_craft, text=txt, bg="#555", fg="white", command=lambda rec=r: action_craft(rec)).pack(pady=5, fill="x", padx=10)


def interface_vente(parent):
    fen = tk.Toplevel(root)
    fen.title("Vendre")
    fen.geometry("350x500")
    fen.configure(bg="#1a1a1a")
    c_v = tk.Canvas(fen, bg="#1a1a1a", highlightthickness=0)
    barre = tk.Scrollbar(fen, orient="vertical", command=c_v.yview)
    cadre = tk.Frame(c_v, bg="#1a1a1a")
    cadre.bind("<Configure>", lambda e: c_v.configure(scrollregion=c_v.bbox("all")))
    c_v.create_window((0, 0), window=cadre, anchor="nw")
    c_v.configure(yscrollcommand=barre.set)
    c_v.pack(side="left", fill="both", expand=True)
    barre.pack(side="right", fill="y")
    tk.Label(cadre, text="Vente rapide", font=("Arial", 12, "bold"), bg="#1a1a1a", fg="white").pack(pady=5)

    def vendre_objet(item, b, p):
        inv = joueur.inventaire
        nom = recup_nom(item)
        for att in dir(inv):
            if "equip" in att or "_eq" in att:
                if getattr(inv, att) == nom: setattr(inv, att, None)
        try: joueur.recalculer_stats()
        except: pass
        try: inv.stuff.remove(item)
        except: inv.inventaire.remove(item)
        joueur.argent += p
        log_msg(f"+{p} Or", "gold")
        maj_interface()
        b.destroy()

    try: liste_inv = joueur.inventaire.stuff
    except: liste_inv = joueur.inventaire.inventaire
    if len(liste_inv) == 0: tk.Label(cadre, text="Rien a vendre.", bg="#1a1a1a", fg="gray").pack(pady=20)
    for item in liste_inv:
        try:
            nom = recup_nom(item)
            try: r = item.rareté
            except: r = item.rarete
            p = PRIX_VENTE.get(r, 5)
            btn = tk.Button(cadre, text=f"{nom.replace('_', ' ')} : {p} Or", bg="#333", fg="white")
            btn.config(command=lambda i=item, b=btn, px=p: vendre_objet(i, b, px))
            btn.pack(fill="x", pady=2, padx=10)
        except Exception: pass

def ouvrir_shop():
    global fenetre_boutique
    if shop_actif == None: return
    try:
        if fenetre_boutique and fenetre_boutique.winfo_exists():
            fenetre_boutique.lift()
            return
    except: pass
    fenetre_boutique = tk.Toplevel(root)
    fenetre_boutique.geometry("400x500")
    fenetre_boutique.configure(bg="#2b1d14")
    tk.Label(fenetre_boutique, text="Marchand", font=("Arial", 16, "bold"), bg="#2b1d14", fg="gold").pack(pady=10)
    tk.Button(fenetre_boutique, text="Ouvrir Sac (Vendre)", bg="orange", command=lambda: interface_vente(fenetre_boutique)).pack(fill="x", pady=10, padx=20)

    def faire_achat(it, b):
        if joueur.argent >= it["prix"] and it["qte"] > 0:
            joueur.argent -= it["prix"]
            it["qte"] -= 1
            joueur.nouvelle_Item(Objet.Objet_simple(it["nom"], it["rarete"]))
            maj_interface()
            log_msg(f"Achat: {it['nom'].replace('_', ' ')}", "#00ff00")
            b.config(state="disabled", text="Vide")
        else: log_msg("Plus de thunes !", "red")

    if len(shop_actif["stock"]) == 0:
        tk.Label(fenetre_boutique, text="Rien a vendre aujourd'hui.", fg="gray", bg="#2b1d14").pack(pady=20)
    else:
        for it in shop_actif["stock"]:
            try:
                n = it.get('nom', '???')
                p = it.get('prix', 10)
                btn = tk.Button(fenetre_boutique, text=f"{n.replace('_', ' ')} ({p} Or)", bg="#444", fg="white")
                btn.config(command=lambda i=it, b=btn: faire_achat(i, b))
                btn.pack(fill="x", padx=20, pady=4)
            except Exception: pass

def sauvegarder_map():
    global zoom_img_id
    m_sauv = []
    for m in mobs_actifs:
        m_sauv.append({"x": m["x"], "y": m["y"], "nom_fichier": m["nom_fichier"], "stats": m["stats"]})
        canvas.delete(m["id"])
    c_sauv = []
    for cf in coffres_actifs:
        c_sauv.append({"x": cf["x"], "y": cf["y"], "ouvert": cf["ouvert"], "donnees": cf["donnees"]})
        canvas.delete(cf["id"])
    if shop_actif:
        s_sauv = {"x": shop_actif["x"], "y": shop_actif["y"], "stock": shop_actif["stock"]}
        canvas.delete(shop_actif["id"])
    else: s_sauv = None
    if boss_actif:
        b_sauv = {"x": boss_actif["x"], "y": boss_actif["y"], "stats": boss_actif["stats"]}
        canvas.delete(boss_actif["id"])
    else: b_sauv = None
    if zoom_img_id:
        canvas.delete(zoom_img_id)
        zoom_img_id = None
    sauvegardes[(map_x, map_y)] = {
        "c": c, "image": image_pil_orig, "type": type_map,
        "mobs": m_sauv, "coffres": c_sauv, "shop": s_sauv, "boss": b_sauv
    }

def changer_map(dir=None):
    global map_x, map_y, c, image_pil_orig, type_map, case_x, case_y, boss_actif, shop_actif
    for p in projs: canvas.delete(p["id"])
    projs.clear()
    ax, ay = case_x, case_y
    if dir != None:
        sauvegarder_map()
        if dir == "haut": map_y -= 1
        elif dir == "bas": map_y += 1
        elif dir == "gauche": map_x -= 1
        elif dir == "droite": map_x += 1

    if (map_x, map_y) in sauvegardes:
        data = sauvegardes[(map_x, map_y)]
        c = data["c"]
        image_pil_orig = data["image"]
        type_map = data["type"]
        mobs_actifs.clear()
        for m in data["mobs"]:
            im = img_tk(f'../dossier_image/mobs/{m["nom_fichier"]}', "red", (taille_case, taille_case))
            mid = canvas.create_image(m["x"]*taille_case, m["y"]*taille_case, image=im, anchor="nw")
            mobs_actifs.append({"id": mid, "x": m["x"], "y": m["y"], "nom_fichier": m["nom_fichier"], "stats": m["stats"], "tk_img": im})
        coffres_actifs.clear()
        for cf in data["coffres"]:
            imc = img_coffre_ouvert if cf["ouvert"] else img_coffre_ferme
            cid = canvas.create_image(cf["x"]*taille_case, cf["y"]*taille_case, image=imc, anchor="nw")
            coffres_actifs.append({"x": cf["x"], "y": cf["y"], "ouvert": cf["ouvert"], "donnees": cf["donnees"], "id": cid})
        if data["shop"]:
            s = data["shop"]
            sid = canvas.create_image(s["x"]*taille_case, s["y"]*taille_case, image=img_shop_tk, anchor="nw")
            shop_actif = {"x": s["x"], "y": s["y"], "stock": s["stock"], "id": sid}
        else: shop_actif = None
        if data["boss"]:
            b = data["boss"]
            bid = canvas.create_oval(b["x"]*taille_case, b["y"]*taille_case, (b["x"]+2)*taille_case, (b["y"]+2)*taille_case, fill="purple", outline="red", width=3)
            boss_actif = {"id": bid, "x": b["x"], "y": b["y"], "stats": b["stats"]}
        else: boss_actif = None
    else:
        for m in mobs_actifs: canvas.delete(m["id"])
        for cf in coffres_actifs: canvas.delete(cf["id"])
        if shop_actif: canvas.delete(shop_actif["id"])
        if boss_actif: canvas.delete(boss_actif["id"])
        type_map = "Pourriture" if random.randint(1, 100) <= 20 else "Normale"
        try: c, image_pil_orig = generer_carte(n=n, type_map=type_map)
        except TypeError: c, image_pil_orig = generer_carte(n=n)
        init_objets()

    img_fond = ImageTk.PhotoImage(image_pil_orig.resize((w_map, h_map), Image.NEAREST))
    canvas.itemconfig(canvas_img_id, image=img_fond)
    canvas.img_tk = img_fond

    if dir != None: case_x, case_y = c.spawn_bordure(dir, ax, ay)
    else: case_x, case_y = c.spawn_joueur()

    canvas.itemconfig(personnage, image=face_img)
    update_pos()
    maj_interface()
    maj_zoom()
    log_msg(f"Zone : {map_x}, {map_y}", "cyan")

def init_objets():
    global boss_actif, shop_actif, mobs_actifs
    mobs_actifs.clear(); coffres_actifs.clear(); boss_actif = None; shop_actif = None
    cases_libres = []
    for y in range(2, n-2):
        for x in range(2, n-2):
            if sum(c.grille[y][x].getChemin()) > 0: cases_libres.append((x, y))
    if len(cases_libres) == 0: cases_libres.append((n//2, n//2))

    if abs(map_x) % 3 == 0 and abs(map_y) % 3 == 0 and (map_x != 0 or map_y != 0):
        # FIX: Le boss se pose obligatoirement sur un chemin pour être sûr de pouvoir le toucher avec la magie !
        bx, by = c.spawn_joueur()

        bid = canvas.create_oval(bx*taille_case, by*taille_case, (bx+2)*taille_case, (by+2)*taille_case, fill="purple", outline="red", width=3)
        b_stat = Monstre("boss_slime.png")
        b_stat.hp, b_stat.attaque = 500, 30
        boss_actif = {"id": bid, "x": bx, "y": by, "stats": b_stat}
        log_msg("BOSS PRESENT", "red")

    for _ in range(3 if type_map == "Pourriture" else 1):
        cx, cy = random.choice(cases_libres)
        cid = canvas.create_image(cx*taille_case, cy*taille_case, image=img_coffre_ferme, anchor="nw")
        coffres_actifs.append({"x": cx, "y": cy, "ouvert": False, "donnees": CoffreObj(cx, cy), "id": cid})

    sx, sy = random.choice(cases_libres)
    sid = canvas.create_image(sx*taille_case, sy*taille_case, image=img_shop_tk, anchor="nw")
    lst_stock = Objet.generer_stock_boutique(type_map, PRIX_VENTE)
    shop_actif = {"x": sx, "y": sy, "stock": lst_stock, "id": sid}

    for _ in range(NOMBRE_MOBS):
        mx, my = random.choice(cases_libres)
        ns = "slime_arc_en_ciel.png" if type_map == "Pourriture" else "slime_base.png"
        img_m = img_tk(f'../dossier_image/mobs/{ns}', "red", (taille_case, taille_case))
        mid = canvas.create_image(mx*taille_case, my*taille_case, image=img_m, anchor="nw")
        mobs_actifs.append({"id": mid, "x": mx, "y": my, "nom_fichier": ns, "stats": Monstre(ns), "tk_img": img_m})

def taper(cible, dgt):
    global boss_actif
    cible["stats"].hp -= dgt
    log_msg(f"Touche : {dgt}", "yellow")
    if cible["stats"].hp <= 0:
        canvas.delete(cible["id"])
        if cible == boss_actif:
            boss_actif = None
            joueur.argent += 500

            # FIX: Le boss lâche bien l'objet divin et l'affiche à l'écran !
            nom_item_divin = random.choice(Objet.DICTIONNAIRE_OBJETS["Divin"])
            item_divin = Objet.Objet_simple(nom_item_divin, "Divin")
            joueur.nouvelle_Item(item_divin)

            log_msg("BOSS BATTU", "gold")
            log_msg(f"+ {nom_item_divin.replace('_', ' ')}", "#1eff00")
        else:
            mobs_actifs.remove(cible)
            joueur.argent += random.randint(2, 10)
            l = cible["stats"].generer_loot()
            joueur.nouvelle_Item(l)
            log_msg(f"+ {recup_nom(l).replace('_', ' ')}", "white")
            if joueur.gagner_exp(random.randint(15, 25)): log_msg(f"NIVEAU {joueur.niveau}", "yellow")
        maj_interface()
        maj_zoom()

def deplacement_joueur(dx, dy, img, nouv_dir):
    global case_x, case_y, direction_perso
    if joueur.stats.HP <= 0: return
    direction_perso = nouv_dir
    nx, ny = case_x + dx, case_y + dy
    if joueur.mp < joueur.max_mp: joueur.mp += 1
    dico_dir = {(0,-1):0, (0,1):1, (-1,0):2, (1,0):3}
    idx = dico_dir[(dx,dy)]

    if 0 <= nx < n and 0 <= ny < n and c.grille[case_y][case_x].getChemin()[idx] == 1:
        for cf in coffres_actifs:
            if nx == cf["x"] and ny == cf["y"]: return
        if shop_actif and nx == shop_actif["x"] and ny == shop_actif["y"]: return

        cib = None
        if boss_actif and boss_actif["x"] <= nx <= boss_actif["x"]+1 and boss_actif["y"] <= ny <= boss_actif["y"]+1: cib = boss_actif
        else:
            for m in mobs_actifs:
                if m["x"] == nx and m["y"] == ny: cib = m
        if cib != None: taper(cib, joueur.stats.attaque)
        else:
            case_x, case_y = nx, ny
            canvas.itemconfig(personnage, image=img)
            update_pos()
            maj_zoom()

def update_pos():
    canvas.coords(personnage, case_x*taille_case, case_y*taille_case)
    canvas.tag_raise(personnage)

def boucle_jeu():
    if joueur.stats.HP <= 0: return
    try:
        for m in mobs_actifs:
            action = m["stats"].ia_mouvement(m["x"], m["y"], c.grille, coffres_actifs, shop_actif, boss_actif, case_x, case_y)
            if action == "attaque":
                dgt = joueur.prendre_degats(m["stats"].attaque)
                log_msg(f"Aie: -{dgt} PV", "red")
            else:
                m["x"], m["y"] = action
                canvas.coords(m["id"], m["x"]*taille_case, m["y"]*taille_case)

        if boss_actif and abs(boss_actif["x"] - case_x) <= 2 and abs(boss_actif["y"] - case_y) <= 2:
            dgt = joueur.prendre_degats(boss_actif["stats"].attaque)
            log_msg(f"BOSS: -{dgt}", "red")
    except Exception as e: pass

    maj_interface()
    maj_zoom()
    if joueur.stats.HP <= 0:
        ecran_mort()
        return
    root.after(1000, boucle_jeu)

personnage = canvas.create_image(0, 0, image=face_img, anchor="nw")
changer_map()

root.bind("<Up>", lambda e: changer_map("haut") if case_y==0 else deplacement_joueur(0, -1, dos_img, "dos"))
root.bind("<Down>", lambda e: changer_map("bas") if case_y==n-1 else deplacement_joueur(0, 1, face_img, "face"))
root.bind("<Left>", lambda e: changer_map("gauche") if case_x==0 else deplacement_joueur(-1, 0, gauche_img, "gauche"))
root.bind("<Right>", lambda e: changer_map("droite") if case_x==n-1 else deplacement_joueur(1, 0, droite_img, "droite"))
root.bind("z", lambda e: changer_map("haut") if case_y==0 else deplacement_joueur(0, -1, dos_img, "dos"))
root.bind("s", lambda e: changer_map("bas") if case_y==n-1 else deplacement_joueur(0, 1, face_img, "face"))
root.bind("q", lambda e: changer_map("gauche") if case_x==0 else deplacement_joueur(-1, 0, gauche_img, "gauche"))
root.bind("d", lambda e: changer_map("droite") if case_x==n-1 else deplacement_joueur(1, 0, droite_img, "droite"))
root.bind("e", lambda e: joueur.inventaire.afficher_inventaire())
root.bind("i", lambda e: joueur.collection.afficher_collection())
root.bind("f", lancer_magie)
root.bind("c", ouvrir_craft)
root.bind("<Escape>", lambda e: root.destroy())

boucle_jeu()
root.mainloop()