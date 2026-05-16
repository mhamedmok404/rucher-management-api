from fastapi import APIRouter
from sqlalchemy.orm import Session
from db import SessionLocal
from models.ruche import ruche
from models.rucher import rucher
from models.recolte import recolte
from models.traitement import traitement
from models.inspection import inspection

router = APIRouter()

@router.get("/")
def get_stats():
    d_b: Session = SessionLocal()

    # ── Comptages généraux ──────────────────────────────────────
    nb_ruchers     = d_b.query(rucher).count()
    nb_ruches      = d_b.query(ruche).count()
    nb_recoltes    = d_b.query(recolte).count()
    nb_traitements = d_b.query(traitement).count()
    nb_inspections = d_b.query(inspection).count()

    # ── Statistiques sur les récoltes ───────────────────────────
    toutes_recoltes = d_b.query(recolte).all()
    total_quantite  = sum(r.quantite for r in toutes_recoltes)
    moyenne_quantite = round(total_quantite / nb_recoltes, 2) if nb_recoltes > 0 else 0

    # ── Ruches par état ─────────────────────────────────────────
    toutes_ruches = d_b.query(ruche).all()
    etats = {}
    for ru in toutes_ruches:
        etat = ru.etat or "inconnu"
        etats[etat] = etats.get(etat, 0) + 1

    # ── Traitements par type ────────────────────────────────────
    tous_traitements = d_b.query(traitement).all()
    types_traitement = {}
    for tr in tous_traitements:
        t = tr.type_traitement or "inconnu"
        types_traitement[t] = types_traitement.get(t, 0) + 1

    return {
        "general": {
            "nombre_ruchers":     nb_ruchers,
            "nombre_ruches":      nb_ruches,
            "nombre_recoltes":    nb_recoltes,
            "nombre_traitements": nb_traitements,
            "nombre_inspections": nb_inspections,
        },
        "recoltes": {
            "total_quantite_kg":   round(total_quantite, 2),
            "moyenne_par_recolte": moyenne_quantite,
        },
        "ruches_par_etat":        etats,
        "traitements_par_type":   types_traitement,
    }