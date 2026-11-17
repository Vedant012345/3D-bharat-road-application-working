import os
import sys
from PyQt5.QtWidgets import QApplication, QWidget, QHBoxLayout, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt, QRectF, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QBrush, QPainterPath, QRadialGradient, QLinearGradient, QFont, QPixmap

def draw_cylindrical_manhole(painter, w, h):
    # Ground drop-shadow ellipse
    shadow_rect = QRectF(w * 0.15, h * 0.81, w * 0.70, h * 0.16)
    shadow_grad = QRadialGradient(shadow_rect.center(), shadow_rect.width() / 2.0)
    shadow_grad.setColorAt(0.0, QColor(160, 175, 195, 130))
    shadow_grad.setColorAt(1.0, QColor(160, 175, 195, 0))
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(shadow_grad))
    painter.drawEllipse(shadow_rect)

    # 1. Connected Inflow and Outflow pipe barrels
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

    # Inflow pipe (left)
    draw_pipe(w * 0.06, w * 0.32, h * 0.65, h * 0.18)
    # Bell lip on left inflow pipe
    in_lip = QPainterPath()
    in_lip.addEllipse(QPointF(w * 0.06, h * 0.65), w * 0.03, h * 0.09)
    painter.setBrush(QBrush(QColor(51, 65, 85)))
    painter.drawPath(in_lip)

    # Outlet pipe (right)
    draw_pipe(w * 0.68, w * 0.94, h * 0.68, h * 0.17)

    # 2. Base Concrete Slab (Circular PCC foundation)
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

    # 3. Main Cylindrical Barrel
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

    # Horizontal Precast Ring Joint Seams
    for ry in [h * 0.51, h * 0.64]:
        painter.setPen(QPen(QColor(51, 65, 85, 200), 1.2))
        painter.drawArc(QRectF(cyl_x1 + 1, ry - h * 0.045, cyl_w - 2, h * 0.09), 180 * 16, 180 * 16)
        painter.setPen(QPen(QColor(241, 245, 249, 140), 0.9))
        painter.drawArc(QRectF(cyl_x1 + 1, ry - h * 0.045 + 1.2, cyl_w - 2, h * 0.09), 180 * 16, 180 * 16)

    # 4. Reducing Conical Taper (Precast Reducer Cone)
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

    # 5. Top Concrete Corbel Frame
    top_corbel = QRectF(w * 0.33, h * 0.17, w * 0.34, h * 0.07)
    painter.setBrush(QBrush(QColor(160, 175, 195)))
    painter.setPen(QPen(QColor(51, 65, 85), 1.3))
    painter.drawEllipse(top_corbel)

    # 6. Heavy-Duty Ductile Iron Circular Manhole Cover
    cov_rect = QRectF(w * 0.36, h * 0.145, w * 0.28, h * 0.07)
    cov_grad = QLinearGradient(cov_rect.left(), cov_rect.top(), cov_rect.right(), cov_rect.bottom())
    cov_grad.setColorAt(0.0, QColor(71, 85, 105))
    cov_grad.setColorAt(0.35, QColor(30, 41, 59))
    cov_grad.setColorAt(1.0, QColor(15, 23, 42))
    painter.setBrush(QBrush(cov_grad))
    painter.setPen(QPen(QColor(15, 23, 42), 1.5))
    painter.drawEllipse(cov_rect)

    # Concentric pattern ring on cover
    in_cov = QRectF(w * 0.39, h * 0.158, w * 0.22, h * 0.045)
    painter.setBrush(QBrush(QColor(40, 50, 70)))
    painter.setPen(QPen(QColor(100, 116, 139), 1.0))
    painter.drawEllipse(in_cov)

    # Center pick hole
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(QColor(10, 15, 25)))
    painter.drawEllipse(QRectF(w * 0.485, h * 0.17, w * 0.03, h * 0.02))

    # Badge for Cylindrical
    badge_rect = QRectF(w * 0.27, h * 0.44, w * 0.46, h * 0.14)
    painter.setBrush(QBrush(QColor(15, 23, 42, 225)))
    painter.setPen(QPen(QColor(56, 189, 248), 1.2))
    painter.drawRoundedRect(badge_rect, 3.0, 3.0)
    painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
    painter.setPen(QPen(QColor(56, 189, 248)))
    painter.drawText(badge_rect, Qt.AlignCenter, "CYLINDRICAL")


def draw_outflow_pipe(painter, w, h):
    # Shadow
    shadow_rect = QRectF(w * 0.10, h * 0.77, w * 0.78, h * 0.15)
    shadow_grad = QRadialGradient(shadow_rect.center(), shadow_rect.width() / 2.0)
    shadow_grad.setColorAt(0.0, QColor(160, 175, 195, 120))
    shadow_grad.setColorAt(1.0, QColor(160, 175, 195, 0))
    painter.setPen(Qt.NoPen)
    painter.setBrush(QBrush(shadow_grad))
    painter.drawEllipse(shadow_rect)

    # 1. Concrete Outfall Wing Headwall / Embankment Bank in Background
    bank_path = QPainterPath()
    bank_path.moveTo(w * 0.58, h * 0.20)
    bank_path.lineTo(w * 0.72, h * 0.20)
    bank_path.lineTo(w * 0.78, h * 0.76)
    bank_path.lineTo(w * 0.58, h * 0.76)
    bank_path.closeSubpath()
    hw_grad = QLinearGradient(w * 0.58, 0, w * 0.78, 0)
    hw_grad.setColorAt(0.0, QColor(148, 163, 184))
    hw_grad.setColorAt(0.5, QColor(203, 213, 225))
    hw_grad.setColorAt(1.0, QColor(100, 116, 139))
    painter.setBrush(QBrush(hw_grad))
    painter.setPen(QPen(QColor(71, 85, 105), 1.2))
    painter.drawPath(bank_path)

    # 2. Outflow Pipe Barrel (slanted downward toward outlet)
    p_x1, p_x2 = w * 0.12, w * 0.65
    p_y_top1, p_y_bot1 = h * 0.32, h * 0.68
    p_y_top2, p_y_bot2 = h * 0.36, h * 0.72

    pipe_path = QPainterPath()
    pipe_path.moveTo(p_x1, p_y_top1)
    pipe_path.lineTo(p_x2, p_y_top2)
    pipe_path.lineTo(p_x2, p_y_bot2)
    pipe_path.lineTo(p_x1, p_y_bot1)
    pipe_path.closeSubpath()

    pipe_grad = QLinearGradient(p_x1, p_y_top1, p_x1, p_y_bot1)
    pipe_grad.setColorAt(0.0, QColor(148, 163, 184))
    pipe_grad.setColorAt(0.28, QColor(226, 232, 240))
    pipe_grad.setColorAt(0.70, QColor(100, 116, 139))
    pipe_grad.setColorAt(1.0, QColor(51, 65, 85))
    painter.setBrush(QBrush(pipe_grad))
    painter.setPen(QPen(QColor(51, 65, 85), 1.8))
    painter.drawPath(pipe_path)

    # Left Inlet Bell collar
    bell_rect = QRectF(p_x1 - w * 0.03, p_y_top1 - h * 0.02, w * 0.06, (p_y_bot1 - p_y_top1) + h * 0.04)
    painter.setBrush(QBrush(QColor(71, 85, 105)))
    painter.drawRoundedRect(bell_rect, 3.0, 3.0)

    # 3. Flared Outlet End Collar
    collar_rect = QRectF(p_x2 - w * 0.03, p_y_top2 - h * 0.03, w * 0.06, (p_y_bot2 - p_y_top2) + h * 0.06)
    col_grad = QLinearGradient(collar_rect.topLeft(), collar_rect.bottomLeft())
    col_grad.setColorAt(0.0, QColor(226, 232, 240))
    col_grad.setColorAt(1.0, QColor(71, 85, 105))
    painter.setBrush(QBrush(col_grad))
    painter.setPen(QPen(QColor(30, 41, 59), 1.6))
    painter.drawRoundedRect(collar_rect, 3.0, 3.0)

    # 4. Outfall Mouth Aperture (dark internal bore)
    bore_rect = QRectF(p_x2 - w * 0.015, p_y_top2 + h * 0.03, w * 0.05, (p_y_bot2 - p_y_top2) - h * 0.06)
    painter.setBrush(QBrush(QColor(15, 23, 42)))
    painter.setPen(Qt.NoPen)
    painter.drawEllipse(bore_rect)

    # 5. Gushing Water Flow Jet / Stream Discharging Out
    water_path = QPainterPath()
    water_path.moveTo(p_x2 + w * 0.02, p_y_top2 + h * 0.08)
    water_path.cubicTo(w * 0.74, p_y_top2 + h * 0.08, w * 0.82, h * 0.50, w * 0.90, h * 0.77)
    water_path.lineTo(w * 0.76, h * 0.81)
    water_path.cubicTo(w * 0.73, h * 0.68, w * 0.68, p_y_bot2 - h * 0.03, p_x2 + w * 0.02, p_y_bot2 - h * 0.03)
    water_path.closeSubpath()

    w_grad = QLinearGradient(p_x2, h * 0.40, w * 0.90, h * 0.80)
    w_grad.setColorAt(0.0, QColor(14, 165, 233, 240))
    w_grad.setColorAt(0.45, QColor(56, 189, 248, 230))
    w_grad.setColorAt(1.0, QColor(2, 132, 199, 250))
    painter.setBrush(QBrush(w_grad))
    painter.setPen(QPen(QColor(14, 165, 233), 1.2))
    painter.drawPath(water_path)

    # Water white foam highlights
    painter.setPen(QPen(QColor(224, 242, 254, 220), 1.5, Qt.SolidLine, Qt.RoundCap))
    painter.drawLine(QPointF(w * 0.66, h * 0.49), QPointF(w * 0.77, h * 0.55))
    painter.drawLine(QPointF(w * 0.68, h * 0.58), QPointF(w * 0.81, h * 0.67))
    painter.drawLine(QPointF(w * 0.71, h * 0.66), QPointF(w * 0.85, h * 0.76))

    # Water Outfall Basin Splash
    splash_rect = QRectF(w * 0.72, h * 0.76, w * 0.22, h * 0.08)
    s_grad = QRadialGradient(splash_rect.center(), splash_rect.width() / 2.0)
    s_grad.setColorAt(0.0, QColor(56, 189, 248, 160))
    s_grad.setColorAt(1.0, QColor(14, 165, 233, 0))
    painter.setBrush(QBrush(s_grad))
    painter.setPen(QPen(QColor(186, 230, 253, 190), 1.0))
    painter.drawEllipse(splash_rect)

    # Directional Flow Arrow inside pipe barrel
    painter.setPen(QPen(QColor(14, 165, 233), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
    arr_y = (p_y_top1 + p_y_bot1) / 2.0
    painter.drawLine(QPointF(w * 0.22, arr_y), QPointF(w * 0.50, arr_y + h * 0.025))
    painter.drawLine(QPointF(w * 0.43, arr_y - h * 0.04), QPointF(w * 0.50, arr_y + h * 0.025))
    painter.drawLine(QPointF(w * 0.44, arr_y + h * 0.08), QPointF(w * 0.50, arr_y + h * 0.025))

    # Badge for Outflow
    badge_rect = QRectF(w * 0.16, h * 0.72, w * 0.38, h * 0.14)
    painter.setBrush(QBrush(QColor(15, 23, 42, 225)))
    painter.setPen(QPen(QColor(14, 165, 233), 1.2))
    painter.drawRoundedRect(badge_rect, 3.0, 3.0)
    painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
    painter.setPen(QPen(QColor(56, 189, 248)))
    painter.drawText(badge_rect, Qt.AlignCenter, "OUTFLOW")

app = QApplication(sys.argv)
pix = QPixmap(400, 200)
pix.fill(QColor(241, 245, 249))
painter = QPainter(pix)
painter.setRenderHint(QPainter.Antialiasing)

# Draw Cylindrical Manhole on left
painter.save()
painter.translate(10, 10)
draw_cylindrical_manhole(painter, 180, 180)
painter.restore()

# Draw Outflow Pipe on right
painter.save()
painter.translate(210, 10)
draw_outflow_pipe(painter, 180, 180)
painter.restore()

painter.end()

out_path = os.path.join(os.path.dirname(__file__), "test_new_assets_icons.png")
pix.save(out_path)
print("Saved to", out_path)

