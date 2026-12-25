"""Soi R24c91: face values read off E1-I06-concept-soi-01/04_face.png, front view, enlarged 6x (crop 110,170..410,430).
Scale: iris centres 660 px apart = 88.2 mm -> 0.1336 mm per px; face centre x 889, iris centre y 730."""
LIKE = "R24c57"
IRIS_X = 44.1
W = [68.5, 65.0, 61.0, 57.3, 53.6, 49.8, 45.0, 40.0, 34.5, 28.0, 20.0]
CHIN = 97.0
LOW = [(28, -4), (31, -6), (33.5, -9), (37.5, -14), (41, -16.6), (44, -17.2), (48, -16.8), (53.6, -14.7), (60, -10.7), (65, -6.7)]
LASH = [(24.8, 4.3), (28.2, 8.7), (32.2, 12.7), (36.9, 15.2), (41.5, 16.0), (48, 15.8), (55, 14.4)]
LASH_TH = 6.0
UP, MOUTH, BROWUP = 1.0, 3.0, 0.0
FLAT = dict(rx=13.4, rz=16.5, up=(112, 70, 40), low=(224, 158, 58), disc_c=(246, 208, 88), line=(36, 20, 20), pupil=(52, 30, 26), pu=(0.0, 0.2, 4.0, 6.1),
            dome=(0.2, 0.030), disc=(-12.7, 7.0, 5.2), hi=[(-3.8, 9.0, 3.4, 3.7), (5.6, -7.4, 1.0, 1.15)])
BROW = dict(brow=dict(inner=(21.5, 34.5), peak=(45.6, 45.0), outer=(74.0, 40.0), w=1.55 * MM), brow_line=0.40 * MM, fill=(242, 106, 118), line=(104, 36, 44))
REST = dict(w=15.2, corner=1.8, cz=0.4, line=0.56, mid=0.30, gap_=0.11)
MLINE = (96, 44, 42)
PER = dict(palette=dict(ink=(30, 19, 21), browline=(104, 36, 44), browfill=(236, 92, 106), crease=(150, 82, 74), nose=(146, 78, 64)),
           iris_keep=True, hi=[(11.9, 9.8, 2.5, 3.4), (-11.4, 6.7, 1.4, 1.7)], hi_mirror=True,
           lash=dict(pts=[(0, 0.25), (0.08, 3.2), (0.25, 7.0), (0.5, 9.4), (0.75, 10.0), (0.93, 7.6), (1, 3.4)], ext=(6.0, 0.4, 6.0), hook=3.0, lap=-0.4, lap_in=1.0, close_th=5.6 * MM),
           under=0.0, spikes=[(0.84, 30, 6.5, 1.1), (0.94, -100, 14.0, 3.2), (0.96, 4, 10.0, 2.8)],
           low=[], crease=[(0.10, 0.70, 4.6, 0.42)], blush_k=0.5,
           brow=dict(inner=(27, 47.5), peak=(50, 50.5), outer=(79, 45.5), w=1.45 * MM), brow_cap=0.03, brow_line=0.40 * MM,
           nose=dict(pair=0.75, bend=0.0, dz=0.0277, len=0.0076, w=0.00050), mouth_gap=0.0, mouth=0.95, rest=dict(corner=1.8, cz=0.4))
EXPR = 1.0
LOWLINE = [(0.27, 0.56, 0.7, 0.50)]
