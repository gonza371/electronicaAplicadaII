# -*- coding: utf-8 -*-
"""
Ubicador inicial de huellas - amplificador clase AB con MOSFET (KiCad, pcbnew)

COMO USARLO
 1. Guarda una COPIA del proyecto (el script mueve huellas; no lo probe en tu placa).
 2. Abre el editor de PCB > Herramientas (Tools) > Consola de scripting (Scripting Console).
 3. Ejecuta:   exec(open(r'C:\\ruta\\ubicar_huellas.py', encoding='utf-8').read())
    (en Linux/Mac usa la ruta con / )
 4. La primera vez deja DRY_RUN = True: solo imprime que haria y avisa de referencias
    que no existen. Despues pone DRY_RUN = False y vuelve a ejecutar.
 5. Despues de mover: borra las pistas viejas (o usa REMOVE_TRACKS = True), actualiza
    las zonas con la tecla B, y mira el visor 3D.

Compatible en principio con KiCad 6, 7, 8 y 9. No pude ejecutarlo dentro de KiCad:
si una funcion da error en tu version, copia el mensaje y lo corregimos.

El plan esta en milimetros, con el origen en la esquina superior izquierda del contorno
(Edge.Cuts), x hacia la derecha e y hacia abajo. Las posiciones son CENTROS aproximados
de cada huella (los transistores se ubican por el pad 2). Es un borrador: ajusta a mano.
"""
import pcbnew

# ------------------------------------------------------------------ CONFIGURACION
DRY_RUN = False            # True: solo imprime. False: mueve las huellas.
REMOVE_TRACKS = True     # True: borra TODAS las pistas y vias antes de mover.
DRAW_OUTLINE = True      # True: dibuja un contorno nuevo en Edge.Cuts (borra el viejo a mano).
BOARD_W_MM = 110.0        # tamano del contorno si DRAW_OUTLINE o si no hay contorno
BOARD_H_MM = 75.0

# Giro de los transistores. Verifica en el visor 3D que la pestana de los cuatro mire
# hacia el borde INFERIOR (donde va el disipador). Si no, proba con 180 (o 90 / 270).
ROT_TO220 = 0             # Q3 (IRF540N), Q4 (IRF9540N)
ROT_TO126 = 0             # Q1 (BD139),  Q2 (BD140)

# ------------------------------------------------------------------ PLAN DE UBICACION
# referencia: (x_mm, y_mm, giro_grados, modo)      modo: 'c' = centro, 'p2' = por el pad 2
PLAN = {
    # --- Fila de transistores (zona del disipador, borde inferior) -----------------
    'Q4':  (36, 56, ROT_TO220, 'p2'),   # IRF9540N (canal P, riel -15 V)
    'Q2':  (54, 56, ROT_TO126, 'p2'),   # BD140
    'Q1':  (70, 56, ROT_TO126, 'p2'),   # BD139
    'Q3':  (90, 56, ROT_TO220, 'p2'),   # IRF540N (canal N, riel +15 V)

    # --- Resistencias de fuente: pegadas a la fuente de su MOSFET -------------------
    'R12': (36, 44, 90, 'c'),
    'R11': (90, 44, 90, 'c'),

    # --- Resistencias de compuerta y desacople de drenaje --------------------------
    'R9':  (45, 49, 0, 'c'),
    'R10': (81, 49, 0, 'c'),
    'C11': (24, 50, 90, 'c'),
    'C10': (102, 50, 90, 'c'),

    # --- Cadena de polarizacion (R8 R7 R6 RV2 R5 R4), en el orden electrico ----------
    'R8':  (44, 39, 90, 'c'),
    'R7':  (52, 39, 90, 'c'),
    'R6':  (60, 39, 90, 'c'),
    'R5':  (68, 39, 90, 'c'),
    'R4':  (76, 39, 90, 'c'),
    'RV2': (62, 48, 0, 'c'),

    # --- Entrada de senal (izquierda) ---------------------------------------------
    'J1':  (9, 56, 0, 'c'),     # jack (borde izquierdo; gira segun tu huella)
    'C1':  (22, 58, 90, 'c'),
    'RV1': (22, 44, 0, 'c'),
    'R2':  (22, 32, 90, 'c'),
    'C3':  (30, 32, 90, 'c'),

    # --- U1 (TL082) y sus componentes ---------------------------------------------
    'U1':  (46, 22, 0, 'c'),
    'R1':  (10, 10, 0, 'c'),
    'C2':  (22, 10, 0, 'c'),
    'R3':  (34, 14, 90, 'c'),
    'Cf1': (40, 14, 90, 'c'),
    'C4':  (54, 10, 0, 'c'),    # 100 nF, cerca del pin 8
    'C5':  (60, 10, 0, 'c'),    # 10 uF,  cerca del pin 8
    'C6':  (38, 29, 90, 'c'),   # 100 nF, cerca del pin 4
    'C7':  (44, 32, 0, 'c'),    # 10 uF,  cerca del pin 4
    'Rf1': (58, 20, 90, 'c'),
    'Cf2': (66, 20, 90, 'c'),
    'JP2': (56, 29, 0, 'c'),
    'J8':  (64, 29, 0, 'c'),

    # --- Entrada de alimentacion, capacitores grandes y salida (derecha) -----------
    'J6':  (78, 5, 0, 'c'),     # -15 V
    'J2':  (86, 5, 0, 'c'),     # GND
    'J5':  (94, 5, 0, 'c'),     # +15 V
    'C9':  (78, 16, 0, 'c'),    # 470 uF (-15 V)
    'C8':  (94, 16, 0, 'c'),    # 470 uF (+15 V)
    'J3':  (86, 30, 0, 'c'),    # GND: punto de masa en estrella (potencia)
    'JP1': (98, 30, 0, 'c'),
    'J7':  (104, 22, 0, 'c'),   # bornera del parlante
    'J4':  (4, 66, 0, 'c'),     # GND de la entrada

    # R13 (carga ficticia de 8 ohm) NO esta en el plan: ponela a mano, lejos de los
    # electroliticos y de U1 (disipa 2,25 W), o usa una resistencia externa.
}

# ------------------------------------------------------------------ FUNCIONES


def mm(v):
    return int(pcbnew.FromMM(v))


def vec(x, y):
    """Vector en unidades internas, compatible con KiCad 6 (wxPoint) y 7+ (VECTOR2I)."""
    xi, yi = int(round(x)), int(round(y))
    if hasattr(pcbnew, "VECTOR2I"):
        return pcbnew.VECTOR2I(xi, yi)
    return pcbnew.wxPoint(xi, yi)


def bbox_of(fp):
    try:
        return fp.GetBoundingBox(False, False)
    except TypeError:
        return fp.GetBoundingBox(False)


def centro(fp):
    bb = bbox_of(fp)
    return (bb.GetLeft() + bb.GetRight()) // 2, (bb.GetTop() + bb.GetBottom()) // 2


def overlap(a, b):
    return not (a.GetRight() <= b.GetLeft() or b.GetRight() <= a.GetLeft()
                or a.GetBottom() <= b.GetTop() or b.GetBottom() <= a.GetTop())


def dibujar_contorno(board, x0, y0, w, h):
    shape = pcbnew.PCB_SHAPE(board)
    rect = getattr(pcbnew, "SHAPE_T_RECT", None)
    if rect is None:
        rect = getattr(pcbnew, "S_RECT")
    shape.SetShape(rect)
    shape.SetStart(vec(x0, y0))
    shape.SetEnd(vec(x0 + mm(w), y0 + mm(h)))
    shape.SetLayer(pcbnew.Edge_Cuts)
    shape.SetWidth(mm(0.1))
    board.Add(shape)


def main():
    board = pcbnew.GetBoard()

    # --- origen y tamano del contorno ---------------------------------------------
    bb = board.GetBoardEdgesBoundingBox()
    if DRAW_OUTLINE or bb.GetWidth() == 0:
        x0, y0 = mm(20), mm(20)           # origen por defecto si no hay contorno
        w_mm, h_mm = BOARD_W_MM, BOARD_H_MM
        if DRAW_OUTLINE and not DRY_RUN:
            dibujar_contorno(board, x0, y0, w_mm, h_mm)
            print("Contorno dibujado en Edge.Cuts (borra el contorno anterior a mano).")
    else:
        x0, y0 = bb.GetX(), bb.GetY()
        w_mm = pcbnew.ToMM(bb.GetWidth())
        h_mm = pcbnew.ToMM(bb.GetHeight())
    print("Contorno: origen (%.1f, %.1f) mm, tamano %.1f x %.1f mm"
          % (pcbnew.ToMM(x0), pcbnew.ToMM(y0), w_mm, h_mm))

    # --- pistas ---------------------------------------------------------------------
    if REMOVE_TRACKS:
        pistas = list(board.GetTracks())
        print("Pistas y vias a borrar: %d" % len(pistas))
        if not DRY_RUN:
            for t in pistas:
                board.Remove(t)

    # --- ubicar huellas ------------------------------------------------------------
    faltan = []
    movidas = []
    for ref, (x, y, rot, modo) in PLAN.items():
        fp = board.FindFootprintByReference(ref)
        if fp is None:
            faltan.append(ref)
            continue
        if x > w_mm or y > h_mm:
            print("AVISO: %s (%.0f, %.0f) cae fuera del contorno de %.0f x %.0f mm"
                  % (ref, x, y, w_mm, h_mm))
        print("%-4s -> x=%6.1f  y=%6.1f  giro=%3d  modo=%s" % (ref, x, y, rot, modo))
        if DRY_RUN:
            continue
        try:
            fp.SetLocked(False)
        except Exception:
            pass
        fp.SetOrientationDegrees(rot)
        if modo == 'p2':
            pad = fp.FindPadByNumber("2")
            if pad is None:
                print("AVISO: %s no tiene pad 2; se ubica por el centro" % ref)
                cx, cy = centro(fp)
            else:
                p = pad.GetPosition()
                cx, cy = p.x, p.y
        else:
            cx, cy = centro(fp)
        objetivo_x = x0 + mm(x)
        objetivo_y = y0 + mm(y)
        pos = fp.GetPosition()
        fp.SetPosition(vec(pos.x + (objetivo_x - cx), pos.y + (objetivo_y - cy)))
        movidas.append(ref)

    if faltan:
        print("\nReferencias del plan que NO existen en la placa: %s" % ", ".join(faltan))
        print("(cambia el nombre en PLAN o actualiza la placa desde el esquema)")

    # --- fuera del plan: avisa que huellas no se movieron -----------------------------
    otras = [f.GetReference() for f in board.GetFootprints()
             if f.GetReference() not in PLAN]
    if otras:
        print("Huellas que NO estan en el plan (no se movieron): %s" % ", ".join(sorted(otras)))

    if DRY_RUN:
        print("\nDRY_RUN = True: no se movio nada. Pone DRY_RUN = False para aplicar.")
        return

    # --- chequeos: solapamientos y huellas fuera del contorno --------------------------
    print("\n--- Chequeo de solapamientos (cajas envolventes, aproximado) ---")
    fps = list(board.GetFootprints())
    hubo = False
    for i in range(len(fps)):
        for j in range(i + 1, len(fps)):
            if overlap(bbox_of(fps[i]), bbox_of(fps[j])):
                print("Se solapan: %s y %s" % (fps[i].GetReference(), fps[j].GetReference()))
                hubo = True
    if not hubo:
        print("Sin solapamientos detectados.")

    x1 = x0 + mm(w_mm)
    y1 = y0 + mm(h_mm)
    for f in fps:
        b = bbox_of(f)
        if b.GetLeft() < x0 or b.GetTop() < y0 or b.GetRight() > x1 or b.GetBottom() > y1:
            print("Fuera del contorno: %s" % f.GetReference())

    pcbnew.Refresh()
    print("\nListo: %d huellas movidas. Revisa el visor 3D, borra pistas viejas y refresca "
          "las zonas (tecla B)." % len(movidas))


main()
