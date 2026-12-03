"""Bilan de performance par format et par réseau, à partir des stats Posty et de historique.json.
Usage : python generateur/bilan_hebdo.py <stats_posty.json> [historique.json] > bilan.md
<stats_posty.json> = résultat brut de get_analytics_detail (Posty) ; seule la clé postRows est lue.
Chaque post est relié à sa vidéo par posty_post_id, sinon par l'heure de publication (± 30 min).
"""
import json, sys, statistics as st
from collections import defaultdict
from datetime import datetime

def heure(s):
    try:
        t = datetime.fromisoformat(str(s).replace("Z", "+00:00"))
        return t if t.tzinfo else None
    except ValueError:
        return None

def videos(hist):
    """Une fiche par vidéo (historique.json a une entrée par question)."""
    v = {}
    for e in hist:
        f = v.setdefault(e.get("fichier") or e.get("date"), {})
        for k in ("posty_post_id", "publie_a", "publie_le", "format", "type", "hook", "heure_publication"):
            if e.get(k) and k not in f:
                f[k] = e[k]
    for f in v.values():
        f["t"] = heure(f.get("publie_a") or f.get("publie_le") or "")
    return list(v.values())

def relier(row, vids):
    for f in vids:
        if f.get("posty_post_id") == row["postId"]:
            return f
    t = heure(row.get("date", ""))
    proches = [(abs((f["t"] - t).total_seconds()), i) for i, f in enumerate(vids) if f["t"] and t]
    proches = [p for p in proches if p[0] <= 1800]
    return vids[min(proches)[1]] if proches else None

def vues(m):
    # Instagram donne la portée, TikTok/YouTube les vues
    for k in ("videoViews", "reach", "impressions"):
        if m.get(k) is not None:
            return m[k]
    return 0

def med(xs):
    return round(st.median(xs), 1) if xs else 0

def bilan(rows, hist):
    vids = videos(hist)
    groupes, orphelins, recents, lignes = defaultdict(list), 0, 0, []
    for r in rows:
        t, mesure = heure(r.get("date", "")), heure((r.get("metricsDate") or "") + "T23:59:59+00:00")
        if t and mesure and (mesure - t).total_seconds() < 48 * 3600:
            recents += 1  # vues pas encore arrivées : fausserait les médianes
            continue
        f = relier(r, vids)
        if f is None:
            orphelins += 1
            continue
        m = r.get("lifetime") or r
        fmt = f.get("format") or f.get("type") or "?"
        x = {"res": r["platform"], "fmt": fmt, "vues": vues(m), "partages": m.get("shares") or 0,
             "enreg": m.get("saves") or 0, "comm": m.get("comments") or 0,
             "er": (m.get("engagementRateBp") or 0) / 100, "titre": (r.get("postTitle") or "")[:60].replace("\n", " "),
             "date": r.get("date", "")[:10], "h": (f["t"].hour if f["t"] else None), "lien": r.get("permalink", "")}
        groupes[(x["res"], fmt)].append(x)
        lignes.append(x)
    out = [f"Posts analysés : {len(lignes)} (non reliés à une vidéo : {orphelins} ; moins de 48 h, écartés : {recents})", "",
           "| Réseau | Format | Posts | Vues/portée (médiane) | Partages | Enreg. | Comment. | Engagement % |",
           "|---|---|---|---|---|---|---|---|"]
    for (res, fmt), xs in sorted(groupes.items(), key=lambda kv: (kv[0][0], -med([x["vues"] for x in kv[1]]))):
        out.append(f"| {res} | {fmt} | {len(xs)} | {med([x['vues'] for x in xs])} | {med([x['partages'] for x in xs])} "
                   f"| {med([x['enreg'] for x in xs])} | {med([x['comm'] for x in xs])} | {med([x['er'] for x in xs])} |")
    for res in sorted({x["res"] for x in lignes}):
        xs = sorted((x for x in lignes if x["res"] == res), key=lambda x: -x["vues"])
        out += ["", f"**{res} : 3 meilleurs**"] + [f"- {x['vues']} — {x['fmt']} — {x['date']} — {x['titre']}" for x in xs[:3]]
        out += [f"**{res} : 3 moins bons**"] + [f"- {x['vues']} — {x['fmt']} — {x['date']} — {x['titre']}" for x in xs[-3:]]
        par_h = defaultdict(list)
        for x in xs:
            if x["h"] is not None:
                par_h[x["h"]].append(x["vues"])
        out.append(f"**{res} : médiane des vues par heure de publication** (heure, posts) : " +
                   ", ".join(f"{h}h → {med(v)} ({len(v)})" for h, v in sorted(par_h.items())))
    return "\n".join(out), len(lignes), orphelins

def _autotest():
    hist = [{"fichier": "a.mp4", "format": "Info actu", "posty_post_id": "p1", "publie_a": "2026-11-21T12:57:00+01:00"},
            {"fichier": "a.mp4", "format": "Info actu"},
            {"fichier": "b.mp4", "format": "Quiz du jour", "posty_post_id": "pX", "publie_a": "2026-11-22T08:00:00+01:00"}]
    rows = [{"postId": "p1", "platform": "instagram", "date": "2026-11-21T11:57:00Z", "lifetime": {"reach": 100, "shares": 4}},
            {"postId": "p9", "platform": "tiktok", "date": "2026-11-22T07:10:00Z", "lifetime": {"videoViews": 50}},
            {"postId": "p8", "platform": "tiktok", "date": "2026-11-25T07:10:00Z", "lifetime": {"videoViews": 5}},
            {"postId": "p1", "platform": "tiktok", "date": "2026-11-21T11:57:00Z", "metricsDate": "2026-11-22", "lifetime": {"videoViews": 9}}]
    texte, n, orph = bilan(rows, hist)
    assert (n, orph) == (2, 1), (n, orph)  # p1 par id, p9 par l'heure (10 min d'écart), p8 trop loin, 4e trop récent
    assert "écartés : 1" in texte, texte
    assert "| instagram | Info actu | 1 | 100 | 4 " in texte and "| tiktok | Quiz du jour | 1 | 50 " in texte, texte

if __name__ == "__main__":
    _autotest()
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    sys.stdout.reconfigure(encoding="utf-8")
    rows = json.load(open(sys.argv[1], encoding="utf-8"))
    rows = rows.get("postRows", rows) if isinstance(rows, dict) else rows
    hist = json.load(open(sys.argv[2] if len(sys.argv) > 2 else "historique.json", encoding="utf-8"))
    print(bilan(rows, hist)[0])
