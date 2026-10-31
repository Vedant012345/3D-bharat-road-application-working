import os
import sys
from PyQt5.QtWidgets import QApplication
from PyQt5.QtCore import Qt, QRectF, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QBrush, QPainterPath, QRadialGradient, QLinearGradient, QFont, QPixmap

def draw_cylindrical_variant(painter, w, h, itype='manhole_cylindrical'):
    # Ground drop-shadow ellipse
    shadow_rect = QRectF(w * 0.15, h * 0.81, w * 0.70, h * 0.16)
    shadow_grad = QRadialGradient(shadow_rect.center(), shadow_rect.width() / 2.0)
    shadow_grad.setColorAt(0.0, QColor(160, 175, 195, 130))
    shadow_grad.setColorAt(1.0, QColor(160, 175, 195, 0))
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(shadow_grad))
    painter.drawEllipse(shadow_rect)

    # Helper for horizontal pipes
    def draw_pipe(start_x, end_x, py, ph):
        p_path = QPainterPath()
        p_path.moveTo(start_x, py - ph / 2.0)
        p_path.lineTo(end_x, py - ph / 2.0)
        p_path.lineTo(end_x, py + ph / 2.0)
        p_path.lineTo(start_x, py + ph / 2.0)
        p_path.closeSubpath()
        grad = QLinearGradient(start_x, py - ph / 2.0, start_x, py + ph / 2.0)
        grad.setColorAt(0.0, QColor(100, 116, 139))
        grad.setColorAt(0.35, QColor(160, 175, 195))
        grad.setColorAt(0.8, QColor(71, 85, 105))
        grad.setColorAt(1.0, QColor(51, 65, 85))
        painter.setBrush(QBrush(grad))
        painter.setPen(QPen(QColor(30, 41, 59), 1.2))
        painter.drawPath(p_path)

    # 0. Pipe 4: Rear Cross Branch (only for 4-way, drawn behind cylinder)
    if itype == 'manhole_cylindrical_4way':
        b_pipe = QPainterPath()
        b_pipe.moveTo(w * 0.44, h * 0.22)
        b_pipe.lineTo(w * 0.45, h * 0.06)
        b_pipe.lineTo(w * 0.55, h * 0.06)
        b_pipe.lineTo(w * 0.56, h * 0.22)
        b_pipe.closeSubpath()
        bp_grad = QLinearGradient(w * 0.44, 0, w * 0.56, 0)
        bp_grad.setColorAt(0.0, QColor(71, 85, 105))
        bp_grad.setColorAt(0.5, QColor(148, 163, 184))
        bp_grad.setColorAt(1.0, QColor(51, 65, 85))
        painter.setBrush(QBrush(bp_grad))
        painter.setPen(QPen(QColor(30, 41, 59), 1.2))
        painter.drawPath(b_pipe)
        # Rear bell lip
        rear_lip = QPainterPath()
        rear_lip.addEllipse(QPointF(w * 0.50, h * 0.06), w * 0.06, h * 0.02)
        painter.setBrush(QBrush(QColor(30, 41, 59)))
        painter.drawPath(rear_lip)

    # 1. Connected Inflow and Outflow pipe barrels
    # Inflow pipe (left)
    draw_pipe(w * 0.06, w * 0.32, h * 0.65, h * 0.18)
    in_lip = QPainterPath()
    in_lip.addEllipse(QPointF(w * 0.06, h * 0.65), w * 0.03, h * 0.09)
    painter.setBrush(QBrush(QColor(51, 65, 85)))
    painter.drawPath(in_lip)

    # Outlet pipe (right)
    draw_pipe(w * 0.68, w * 0.94, h * 0.68, h * 0.17)

    # 2. Base Concrete Slab
    bx1, bx2 = w * 0.20, w * 0.80
    bw = bx2 - bx1
    base_rect = QRectF(bx1, h * 0.74, bw, h * 0.14)
    base_path = QPainterPath()
    base_path.addRoundedRect(base_rect, 6.0, 6.0)
    b_grad = QLinearGradient(bx1, 0, bx2, 0)
    b_grad.setColorAt(0.0, QColor(100, 116, 139))
    b_grad.setColorAt(0.4, QColor(160, 175, 195))
    b_grad.setColorAt(1.0, QColor(51, 65, 85))
    painter.setBrush(QBrush(b_grad))
    painter.setPen(QPen(QColor(51, 65, 85), 1.4))
    painter.drawPath(base_path)

    # 3. Main Cylindrical Precast Barrel
    cyl_x1 = w * 0.25
    cyl_x2 = w * 0.75
    cyl_w = cyl_x2 - cyl_x1
    cyl_top_y = h * 0.38
    cyl_bot_y = h * 0.76

    body_path = QPainterPath()
    body_path.moveTo(cyl_x1, cyl_top_y)
    body_path.lineTo(cyl_x1, cyl_bot_y)
    body_path.arcTo(QRectF(cyl_x1, cyl_bot_y - h * 0.05, cyl_w, h * 0.10), 180, 180)
    body_path.lineTo(cyl_x2, cyl_top_y)
    body_path.arcTo(QRectF(cyl_x1, cyl_top_y - h * 0.05, cyl_w, h * 0.10), 0, -180)
    body_path.closeSubpath()

    c_grad = QLinearGradient(cyl_x1, 0, cyl_x2, 0)
    c_grad.setColorAt(0.0, QColor(100, 116, 139))
    c_grad.setColorAt(0.28, QColor(226, 232, 240))
    c_grad.setColorAt(0.65, QColor(148, 163, 184))
    c_grad.setColorAt(1.0, QColor(51, 65, 85))

    painter.setBrush(QBrush(c_grad))
    painter.setPen(QPen(QColor(51, 65, 85), 1.5))
    painter.drawPath(body_path)

    # Horizontal precast ring joints
    for ry in [h * 0.51, h * 0.64]:
        painter.setPen(QPen(QColor(51, 65, 85, 200), 1.2))
        painter.drawArc(QRectF(cyl_x1 + 1, ry - h * 0.045, cyl_w - 2, h * 0.09), 180 * 16, 180 * 16)
        painter.setPen(QPen(QColor(241, 245, 249, 140), 0.9))
        painter.drawArc(QRectF(cyl_x1 + 1, ry - h * 0.045 + 1.2, cyl_w - 2, h * 0.09), 180 * 16, 180 * 16)

    # 4. Pipe 3: Front Branch Pipe (for 3-Way and 4-Way)
    if itype in ('manhole_cylindrical_3way', 'manhole_cylindrical_4way'):
        f_pipe = QPainterPath()
        f_pipe.moveTo(w * 0.42, h * 0.68)
        f_pipe.lineTo(w * 0.40, h * 0.88)
        f_pipe.lineTo(w * 0.60, h * 0.88)
        f_pipe.lineTo(w * 0.58, h * 0.68)
        f_pipe.closeSubpath()
        fp_grad = QLinearGradient(w * 0.40, 0, w * 0.60, 0)
        fp_grad.setColorAt(0.0, QColor(100, 116, 139))
        fp_grad.setColorAt(0.35, QColor(160, 175, 195))
        fp_grad.setColorAt(0.8, QColor(71, 85, 105))
        fp_grad.setColorAt(1.0, QColor(51, 65, 85))
        painter.setBrush(QBrush(fp_grad))
        painter.setPen(QPen(QColor(30, 41, 59), 1.3))
        painter.drawPath(f_pipe)
        # Front bell mouth / circular port
        fr_lip = QPainterPath()
        fr_lip.addEllipse(QPointF(w * 0.50, h * 0.88), w * 0.10, h * 0.045)
        painter.setBrush(QBrush(QColor(30, 41, 59)))
        painter.setPen(QPen(QColor(15, 23, 42), 1.3))
        painter.drawPath(fr_lip)
        # Dark bore
        fr_bore = QPainterPath()
        fr_bore.addEllipse(QPointF(w * 0.50, h * 0.88), w * 0.08, h * 0.035)
        painter.setBrush(QBrush(QColor(15, 23, 42)))
        painter.setPen(Qt.NoPen)
        painter.drawPath(fr_bore)

    # 5. Reducing Conical Taper (Precast Reducer Cone)
    cone_path = QPainterPath()
    cone_path.moveTo(cyl_x1, cyl_top_y)
    cone_path.lineTo(w * 0.35, h * 0.20)
    cone_path.arcTo(QRectF(w * 0.35, h * 0.17, w * 0.30, h * 0.06), 180, 180)
    cone_path.lineTo(cyl_x2, cyl_top_y)
    cone_path.arcTo(QRectF(cyl_x1, cyl_top_y - h * 0.05, cyl_w, h * 0.10), 0, -180)
    cone_path.closeSubpath()

    cn_grad = QLinearGradient(cyl_x1, 0, cyl_x2, 0)
    cn_grad.setColorAt(0.0, QColor(120, 135, 155))
    cn_grad.setColorAt(0.28, QColor(241, 245, 249))
    cn_grad.setColorAt(0.65, QColor(160, 175, 195))
    cn_grad.setColorAt(1.0, QColor(71, 85, 105))
    painter.setBrush(QBrush(cn_grad))
    painter.setPen(QPen(QColor(51, 65, 85), 1.5))
    painter.drawPath(cone_path)

    # 6. Top Concrete Corbel Frame
    top_corbel = QRectF(w * 0.33, h * 0.17, w * 0.34, h * 0.07)
    painter.setBrush(QBrush(QColor(160, 175, 195)))
    painter.setPen(QPen(QColor(51, 65, 85), 1.3))
    painter.drawEllipse(top_corbel)

    # 7. Heavy-Duty Ductile Iron Circular Manhole Cover
    cov_rect = QRectF(w * 0.36, h * 0.145, w * 0.28, h * 0.07)
    cov_grad = QLinearGradient(cov_rect.left(), cov_rect.top(), cov_rect.right(), cov_rect.bottom())
    cov_grad.setColorAt(0.0, QColor(71, 85, 105))
    cov_grad.setColorAt(0.35, QColor(30, 41, 59))
    cov_grad.setColorAt(1.0, QColor(15, 23, 42))
    painter.setBrush(QBrush(cov_grad))
    painter.setPen(QPen(QColor(15, 23, 42), 1.5))
    painter.drawEllipse(cov_rect)

    in_cov = QRectF(w * 0.39, h * 0.158, w * 0.22, h * 0.045)
    painter.setBrush(QBrush(QColor(40, 50, 70)))
    painter.setPen(QPen(QColor(100, 116, 139), 1.0))
    painter.drawEllipse(in_cov)

    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(QColor(10, 15, 25)))
    painter.drawEllipse(QRectF(w * 0.485, h * 0.17, w * 0.03, h * 0.02))

    # Badge per variant
    if itype == 'manhole_cylindrical_3way':
        badge_rect = QRectF(w * 0.25, h * 0.42, w * 0.50, h * 0.15)
        painter.setBrush(QBrush(QColor(15, 23, 42, 230)))
        painter.setPen(QPen(QColor(56, 189, 248), 1.2))
        painter.drawRoundedRect(badge_rect, 3.0, 3.0)
        painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
        painter.setPen(QPen(QColor(56, 189, 248)))
        painter.drawText(badge_rect, Qt.AlignCenter, "3-WAY TEE")
    elif itype == 'manhole_cylindrical_4way':
        badge_rect = QRectF(w * 0.25, h * 0.42, w * 0.50, h * 0.15)
        painter.setBrush(QBrush(QColor(15, 23, 42, 230)))
        painter.setPen(QPen(QColor(168, 85, 247), 1.2))
        painter.drawRoundedRect(badge_rect, 3.0, 3.0)
        painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
        painter.setPen(QPen(QColor(192, 132, 252)))
        painter.drawText(badge_rect, Qt.AlignCenter, "4-WAY +")
    else:
        badge_rect = QRectF(w * 0.27, h * 0.44, w * 0.46, h * 0.14)
        painter.setBrush(QBrush(QColor(15, 23, 42, 225)))
        painter.setPen(QPen(QColor(56, 189, 248), 1.2))
        painter.drawRoundedRect(badge_rect, 3.0, 3.0)
        painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
        painter.setPen(QPen(QColor(56, 189, 248)))
        painter.drawText(badge_rect, Qt.AlignCenter, "CYLINDRICAL")

app = QApplication(sys.argv)
pix = QPixmap(600, 200)
pix.fill(QColor(241, 245, 249))
painter = QPainter(pix)
painter.setRenderHint(QPainter.Antialiasing)

# Draw DR-MNH-006 (Standard Inline)
painter.save()
painter.translate(10, 10)
draw_cylindrical_variant(painter, 180, 180, 'manhole_cylindrical')
painter.restore()

# Draw DR-MNH-007 (3-Way Tee)
painter.save()
painter.translate(210, 10)
draw_cylindrical_variant(painter, 180, 180, 'manhole_cylindrical_3way')
painter.restore()

# Draw DR-MNH-008 (4-Way Cross)
painter.save()
painter.translate(410, 10)
draw_cylindrical_variant(painter, 180, 180, 'manhole_cylindrical_4way')
painter.restore()

painter.end()

out_path = os.path.join(os.path.dirname(__file__), "cylindrical_3_variants.png")
pix.save(out_path)
print("Saved to", out_path)

