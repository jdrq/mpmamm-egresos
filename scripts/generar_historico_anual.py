#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
generar_historico_anual.py
==========================
Genera data/historico_anual_mamm.json (slide 9: comparativo Ene–Dic, Devengado vs PIM)
a partir de historico/<año>/anual_<año>.xls (Sólo Proyectos, por Municipalidad).
Reusa el lector validado de generar_ranking_historico.py: un solo parser, una sola verdad.
Uso:   python scripts/generar_historico_anual.py
"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import generar_ranking_historico as g

SALIDA = g.BASE / "data" / "historico_anual_mamm.json"

def main():
    out, errores = {}, []
    for carpeta in sorted(p for p in g.HIST.iterdir() if p.is_dir() and p.name.isdigit()):
        a = int(carpeta.name)
        f = carpeta / f"anual_{a}.xls"
        if not f.exists():
            print(f"AVISO : {a}: falta {f.name}"); continue
        filas, probs = g.leer_anual(f, a)
        if probs:
            errores.append(f"{a}/{f.name}: " + "; ".join(probs)); continue
        if g.COD_MDMAMM not in filas:
            errores.append(f"{a}: la MDMAMM ({g.COD_MDMAMM}) no aparece en {f.name}"); continue
        pim, dev, _pia = filas[g.COD_MDMAMM]
        out[str(a)] = {"dev": dev, "pim": pim}
        print(f"  {a}: devengado S/ {dev:>12,}   PIM S/ {pim:>12,}")
    if errores:
        for e in errores: print("ERROR :", e)
        print("NO SE ESCRIBIÓ NINGÚN ARCHIVO."); return 1
    lineas = ",\n".join(f'  "{k}": {{ "dev": {v["dev"]}, "pim": {v["pim"]} }}' for k, v in out.items())
    SALIDA.write_text("{\n" + lineas + "\n}\n", encoding="utf-8")
    print(f"-> {SALIDA}"); return 0

if __name__ == "__main__":
    sys.exit(main())
