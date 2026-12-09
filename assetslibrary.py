# ===== VEDANT CHANGE separate_assetslibrary_module START | 04-11-2026 09:35 =====
# Dedicated Assets Library module for 3D Bharat containing dialog, inspector, cards, icons, and asset specifications
import os
import sys
import json
# ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift START | 04-11-2026 10:48 =====
# Add widgets needed for dynamic asset configuration dialog
from PyQt5.QtWidgets import (
    QApplication, QDialog, QWidget, QFrame, QPushButton, QLabel, QLineEdit,
    QVBoxLayout, QHBoxLayout, QGridLayout, QScrollArea, QSizePolicy,
    QMessageBox, QDoubleSpinBox, QSpinBox, QComboBox, QFormLayout, QGroupBox, QCheckBox
)
# ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift END | 04-11-2026 10:48 =====
from PyQt5.QtCore import Qt, QRectF, QPointF
from PyQt5.QtGui import (
    QPainter, QPen, QBrush, QColor, QFont, QPixmap,
    QPainterPath, QRadialGradient, QLinearGradient
)
from utils import resource_path

# ===== VEDANT CHANGE drainage_assets_library START | 06-10-2026 =====
# Add Drainage Assets Library dialog with QPainter vector icons and interactive inspector
from PyQt5.QtGui import QPainter, QPen, QBrush, QPainterPath, QRadialGradient, QLinearGradient
from PyQt5.QtCore import QRectF, QPointF


class DrainageAssetIconWidget(QWidget):
    """Custom widget rendering crisp 2D technical vector icons for drainage components using QPainter."""
    def __init__(self, icon_type='pipe_np3', parent=None):
        super().__init__(parent)
        self.icon_type = icon_type
        self.setAttribute(Qt.WA_Hover, True)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)

    def set_icon_type(self, icon_type):
        self.icon_type = icon_type
        self.update()

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        w, h = float(self.width()), float(self.height())

        # Ground drop-shadow ellipse
        shadow_rect = QRectF(w * 0.15, h * 0.80, w * 0.70, h * 0.14)
        shadow_grad = QRadialGradient(shadow_rect.center(), shadow_rect.width() / 2.0)
        shadow_grad.setColorAt(0.0, QColor(160, 175, 195, 120))
        shadow_grad.setColorAt(1.0, QColor(160, 175, 195, 0))
        painter.setPen(Qt.NoPen)
        painter.setBrush(QBrush(shadow_grad))
        painter.drawEllipse(shadow_rect)

        itype = self.icon_type
        # ===== VEDANT CHANGE five_pipe_types_in_assets_library START | 06-10-2026 =====
        # Render vector icons for all 5 civil pipe types: RCC, Steel, HDPE, uPVC, and CMP
        if itype in ('pipe_np3', 'pipe_np4', 'pipe_rcc'):
            pipe_rect = QRectF(w * 0.18, h * 0.28, w * 0.64, h * 0.44)
            pipe_grad = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            if itype == 'pipe_np4':
                pipe_grad.setColorAt(0.0, QColor(100, 116, 139))
                pipe_grad.setColorAt(0.3, QColor(148, 163, 184))
                pipe_grad.setColorAt(0.7, QColor(71, 85, 105))
                pipe_grad.setColorAt(1.0, QColor(51, 65, 85))
            else:
                pipe_grad.setColorAt(0.0, QColor(148, 163, 184))
                pipe_grad.setColorAt(0.3, QColor(203, 213, 225))
                pipe_grad.setColorAt(0.7, QColor(148, 163, 184))
                pipe_grad.setColorAt(1.0, QColor(100, 116, 139))

            painter.setPen(QPen(QColor(51, 65, 85), 1.8))
            painter.setBrush(QBrush(pipe_grad))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)

            bell_rect = QRectF(w * 0.14, h * 0.22, w * 0.10, h * 0.56)
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            painter.drawRoundedRect(bell_rect, 3.0, 3.0)

            painter.setPen(QPen(QColor(14, 165, 233), 2.2, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            arr_y = h * 0.50
            painter.drawLine(QPointF(w * 0.32, arr_y), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y - h * 0.08), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y + h * 0.08), QPointF(w * 0.68, arr_y))

        elif itype == 'pipe_steel':
            pipe_rect = QRectF(w * 0.16, h * 0.30, w * 0.68, h * 0.40)
            pipe_grad = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pipe_grad.setColorAt(0.0, QColor(71, 85, 105))
            pipe_grad.setColorAt(0.2, QColor(148, 163, 184))
            pipe_grad.setColorAt(0.5, QColor(226, 232, 240))
            pipe_grad.setColorAt(0.8, QColor(71, 85, 105))
            pipe_grad.setColorAt(1.0, QColor(30, 41, 59))
            painter.setPen(QPen(QColor(30, 41, 59), 1.8))
            painter.setBrush(QBrush(pipe_grad))
            painter.drawRoundedRect(pipe_rect, 3.0, 3.0)
            for fx in [w * 0.16, w * 0.48, w * 0.81]:
                flange_rect = QRectF(fx, h * 0.26, w * 0.035, h * 0.48)
                painter.setBrush(QBrush(QColor(51, 65, 85)))
                painter.drawRoundedRect(flange_rect, 2.0, 2.0)
            painter.setPen(QPen(QColor(56, 189, 248), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            arr_y = h * 0.50
            painter.drawLine(QPointF(w * 0.30, arr_y), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y - h * 0.08), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y + h * 0.08), QPointF(w * 0.68, arr_y))

        elif itype == 'pipe_hdpe':
            base_rect = QRectF(w * 0.16, h * 0.30, w * 0.68, h * 0.40)
            painter.setPen(QPen(QColor(15, 23, 42), 1.5))
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawRoundedRect(base_rect, 3.0, 3.0)

            rib_w = w * 0.05
            rib_gap = w * 0.08
            cur_x = w * 0.18
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.setPen(QPen(QColor(245, 158, 11), 1.0))
            while cur_x < w * 0.80:
                rib_rect = QRectF(cur_x, h * 0.25, rib_w, h * 0.50)
                painter.drawRoundedRect(rib_rect, 2.0, 2.0)
                cur_x += rib_gap

        elif itype == 'pipe_upvc':
            pipe_rect = QRectF(w * 0.20, h * 0.31, w * 0.62, h * 0.38)
            pipe_grad = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pipe_grad.setColorAt(0.0, QColor(234, 88, 12))
            pipe_grad.setColorAt(0.3, QColor(251, 146, 60))
            pipe_grad.setColorAt(0.7, QColor(194, 65, 12))
            pipe_grad.setColorAt(1.0, QColor(124, 45, 18))
            painter.setPen(QPen(QColor(154, 52, 18), 1.8))
            painter.setBrush(QBrush(pipe_grad))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)
            bell_rect = QRectF(w * 0.15, h * 0.26, w * 0.09, h * 0.48)
            painter.setBrush(QBrush(QColor(194, 65, 12)))
            painter.drawRoundedRect(bell_rect, 3.0, 3.0)
            painter.setPen(QPen(QColor(254, 240, 138), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            arr_y = h * 0.50
            painter.drawLine(QPointF(w * 0.32, arr_y), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y - h * 0.08), QPointF(w * 0.68, arr_y))
            painter.drawLine(QPointF(w * 0.60, arr_y + h * 0.08), QPointF(w * 0.68, arr_y))

        elif itype == 'pipe_cmp':
            pipe_rect = QRectF(w * 0.16, h * 0.30, w * 0.68, h * 0.40)
            pipe_grad = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pipe_grad.setColorAt(0.0, QColor(148, 163, 184))
            pipe_grad.setColorAt(0.5, QColor(203, 213, 225))
            pipe_grad.setColorAt(1.0, QColor(100, 116, 139))
            painter.setPen(QPen(QColor(71, 85, 105), 1.5))
            painter.setBrush(QBrush(pipe_grad))
            painter.drawRoundedRect(pipe_rect, 3.0, 3.0)
            cur_x = w * 0.19
            step = w * 0.05
            painter.setPen(QPen(QColor(51, 65, 85), 1.5))
            while cur_x < w * 0.81:
                painter.drawLine(QPointF(cur_x, h * 0.28), QPointF(cur_x, h * 0.72))
                cur_x += step

        # VEDANT CHANGE realistic_system_and_utility_icons START | 08-12-2026 17:19 realistic drainage system, embankment, multi-pipe series, water, gas, OFC & sewer icons
        elif itype == 'sys_drainage_network':
            # Excavated trench walls + PCC bedding + central manhole + 3 connected pipes
            trench_path = QPainterPath()
            trench_path.moveTo(w * 0.08, h * 0.16)
            trench_path.lineTo(w * 0.92, h * 0.16)
            trench_path.lineTo(w * 0.86, h * 0.84)
            trench_path.lineTo(w * 0.14, h * 0.84)
            trench_path.closeSubpath()
            painter.setPen(QPen(QColor(120, 80, 45), 1.4))
            painter.setBrush(QBrush(QColor(214, 188, 156, 160)))
            painter.drawPath(trench_path)
            # PCC Bedding slab at bottom
            painter.setPen(QPen(QColor(100, 116, 139), 1.0))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawRect(QRectF(w * 0.15, h * 0.72, w * 0.70, h * 0.10))
            # 3 connected pipe segments (left, center-right, far-right)
            for px, pw in ((w * 0.08, w * 0.28), (w * 0.56, w * 0.18), (w * 0.75, w * 0.17)):
                p_rect = QRectF(px, h * 0.44, pw, h * 0.26)
                pg = QLinearGradient(p_rect.topLeft(), p_rect.bottomLeft())
                pg.setColorAt(0.0, QColor(148, 163, 184))
                pg.setColorAt(0.4, QColor(226, 232, 240))
                pg.setColorAt(1.0, QColor(71, 85, 105))
                painter.setPen(QPen(QColor(51, 65, 85), 1.3))
                painter.setBrush(QBrush(pg))
                painter.drawRoundedRect(p_rect, 2.5, 2.5)
            # Joint collar between right pipes
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawRoundedRect(QRectF(w * 0.73, h * 0.41, w * 0.04, h * 0.32), 1.5, 1.5)
            # Central Manhole Chamber with cover
            mh_rect = QRectF(w * 0.36, h * 0.24, w * 0.20, h * 0.50)
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.setBrush(QBrush(QColor(100, 116, 139)))
            painter.drawRoundedRect(mh_rect, 3.0, 3.0)
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawRoundedRect(QRectF(w * 0.34, h * 0.20, w * 0.24, h * 0.07), 2.0, 2.0)
            # Blue water flow arrow across pipes & manhole
            painter.setPen(QPen(QColor(14, 165, 233), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            painter.drawLine(QPointF(w * 0.13, h * 0.57), QPointF(w * 0.87, h * 0.57))
            painter.drawLine(QPointF(w * 0.81, h * 0.51), QPointF(w * 0.87, h * 0.57))
            painter.drawLine(QPointF(w * 0.81, h * 0.63), QPointF(w * 0.87, h * 0.57))

        elif itype == 'sys_embankment_drain':
            # Road embankment slope + shoulder drain + stepped chute + stilling basin + toe drain
            slope_path = QPainterPath()
            slope_path.moveTo(w * 0.06, h * 0.28)
            slope_path.lineTo(w * 0.34, h * 0.28)
            slope_path.lineTo(w * 0.72, h * 0.74)
            slope_path.lineTo(w * 0.94, h * 0.74)
            slope_path.lineTo(w * 0.94, h * 0.86)
            slope_path.lineTo(w * 0.06, h * 0.86)
            slope_path.closeSubpath()
            sg = QLinearGradient(0, h * 0.28, 0, h * 0.86)
            sg.setColorAt(0.0, QColor(134, 239, 172))
            sg.setColorAt(0.35, QColor(187, 163, 122))
            sg.setColorAt(1.0, QColor(146, 114, 72))
            painter.setPen(QPen(QColor(71, 85, 105), 1.3))
            painter.setBrush(QBrush(sg))
            painter.drawPath(slope_path)
            # Top road shoulder & shoulder drain channel
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            painter.drawRect(QRectF(w * 0.06, h * 0.22, w * 0.22, h * 0.06))
            painter.setBrush(QBrush(QColor(14, 165, 233)))
            painter.drawRect(QRectF(w * 0.28, h * 0.24, w * 0.07, h * 0.06))
            # Stepped concrete chute along slope
            painter.setPen(QPen(QColor(51, 65, 85), 1.4))
            painter.setBrush(QBrush(QColor(203, 213, 225)))
            chute_path = QPainterPath()
            chute_path.moveTo(w * 0.33, h * 0.26)
            chute_path.lineTo(w * 0.39, h * 0.26)
            chute_path.lineTo(w * 0.73, h * 0.68)
            chute_path.lineTo(w * 0.67, h * 0.72)
            chute_path.closeSubpath()
            painter.drawPath(chute_path)
            # Stilling basin + Toe drain pipe at embankment toe
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawRoundedRect(QRectF(w * 0.68, h * 0.68, w * 0.14, h * 0.10), 2.0, 2.0)
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawEllipse(QPointF(w * 0.87, h * 0.74), w * 0.06, w * 0.06)
            painter.setPen(QPen(QColor(14, 165, 233), 2.0, Qt.SolidLine, Qt.RoundCap))
            painter.drawLine(QPointF(w * 0.35, h * 0.28), QPointF(w * 0.71, h * 0.70))
            painter.drawLine(QPointF(w * 0.73, h * 0.73), QPointF(w * 0.87, h * 0.74))

        elif itype in ('sys_pipe_rcc', 'sys_pipe_steel', 'sys_pipe_hdpe', 'sys_pipe_upvc', 'sys_pipe_cmp'):
            # 3 connected pipe segments in series with joints/collars
            pal_map = {
                'sys_pipe_rcc': (QColor(203, 213, 225), QColor(148, 163, 184), QColor(71, 85, 105), QColor(14, 165, 233)),
                'sys_pipe_steel': (QColor(226, 232, 240), QColor(100, 116, 139), QColor(30, 41, 59), QColor(56, 189, 248)),
                'sys_pipe_hdpe': (QColor(51, 65, 85), QColor(30, 41, 59), QColor(15, 23, 42), QColor(245, 158, 11)),
                'sys_pipe_upvc': (QColor(251, 146, 60), QColor(234, 88, 12), QColor(154, 52, 18), QColor(254, 240, 138)),
                'sys_pipe_cmp': (QColor(203, 213, 225), QColor(148, 163, 184), QColor(71, 85, 105), QColor(56, 189, 248)),
            }
            c_hi, c_mid, c_dk, c_arr = pal_map[itype]
            seg_starts = [w * 0.08, w * 0.36, w * 0.64]
            seg_w = w * 0.25
            for sx in seg_starts:
                sr = QRectF(sx, h * 0.34, seg_w, h * 0.32)
                sg = QLinearGradient(sr.topLeft(), sr.bottomLeft())
                sg.setColorAt(0.0, c_mid)
                sg.setColorAt(0.35, c_hi)
                sg.setColorAt(1.0, c_dk)
                painter.setPen(QPen(c_dk, 1.4))
                painter.setBrush(QBrush(sg))
                painter.drawRoundedRect(sr, 2.5, 2.5)
                if itype in ('sys_pipe_hdpe', 'sys_pipe_cmp'):
                    painter.setPen(QPen(c_arr if itype == 'sys_pipe_hdpe' else c_dk, 1.0))
                    rx = sx + w * 0.04
                    while rx < sx + seg_w - w * 0.02:
                        painter.drawLine(QPointF(rx, h * 0.32), QPointF(rx, h * 0.68))
                        rx += w * 0.045
            # Coupling collars connecting the 3 pipes
            painter.setPen(QPen(c_dk, 1.3))
            painter.setBrush(QBrush(c_dk))
            for jx in (w * 0.32, w * 0.60):
                painter.drawRoundedRect(QRectF(jx, h * 0.28, w * 0.06, h * 0.44), 2.0, 2.0)
            # Continuous flow arrow across all 3 connected pipes
            painter.setPen(QPen(c_arr, 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            painter.drawLine(QPointF(w * 0.14, h * 0.50), QPointF(w * 0.84, h * 0.50))
            painter.drawLine(QPointF(w * 0.77, h * 0.43), QPointF(w * 0.84, h * 0.50))
            painter.drawLine(QPointF(w * 0.77, h * 0.57), QPointF(w * 0.84, h * 0.50))

        elif itype == 'pipe_water_blue':
            # Realistic blue drinking-water pipe with bell socket + water droplet emblem
            pipe_rect = QRectF(w * 0.18, h * 0.30, w * 0.66, h * 0.40)
            pg = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pg.setColorAt(0.0, QColor(125, 211, 252))
            pg.setColorAt(0.35, QColor(14, 165, 233))
            pg.setColorAt(1.0, QColor(3, 105, 161))
            painter.setPen(QPen(QColor(3, 105, 161), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)
            painter.setBrush(QBrush(QColor(2, 132, 199)))
            painter.drawRoundedRect(QRectF(w * 0.13, h * 0.24, w * 0.09, h * 0.52), 3.0, 3.0)
            # Water droplet badge in center
            drop = QPainterPath()
            drop.moveTo(w * 0.50, h * 0.36)
            drop.quadTo(w * 0.58, h * 0.50, w * 0.50, h * 0.62)
            drop.quadTo(w * 0.42, h * 0.50, w * 0.50, h * 0.36)
            painter.setPen(QPen(QColor(255, 255, 255), 1.3))
            painter.setBrush(QBrush(QColor(224, 242, 254)))
            painter.drawPath(drop)

        elif itype == 'pipe_gas_yellow':
            # Realistic safety-yellow MDPE gas pipe with black hazard collar + flame icon
            pipe_rect = QRectF(w * 0.16, h * 0.31, w * 0.68, h * 0.38)
            pg = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pg.setColorAt(0.0, QColor(254, 240, 138))
            pg.setColorAt(0.4, QColor(250, 204, 21))
            pg.setColorAt(1.0, QColor(161, 98, 7))
            painter.setPen(QPen(QColor(133, 77, 14), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)
            # Black electrofusion coupler band
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawRoundedRect(QRectF(w * 0.45, h * 0.27, w * 0.10, h * 0.46), 2.0, 2.0)
            # Orange/red gas flame icon on left
            flame = QPainterPath()
            flame.moveTo(w * 0.31, h * 0.37)
            flame.quadTo(w * 0.38, h * 0.49, w * 0.31, h * 0.61)
            flame.quadTo(w * 0.24, h * 0.49, w * 0.31, h * 0.37)
            painter.setPen(QPen(QColor(185, 28, 28), 1.2))
            painter.setBrush(QBrush(QColor(249, 115, 22)))
            painter.drawPath(flame)

        elif itype == 'pipe_ofc_orange':
            # Realistic optical fiber duct with colorful inner fiber strands peeking out
            pipe_rect = QRectF(w * 0.12, h * 0.31, w * 0.58, h * 0.38)
            pg = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pg.setColorAt(0.0, QColor(253, 186, 116))
            pg.setColorAt(0.4, QColor(249, 115, 22))
            pg.setColorAt(1.0, QColor(154, 52, 18))
            painter.setPen(QPen(QColor(124, 45, 18), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)
            # Open duct mouth showing inner core
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.drawEllipse(QPointF(w * 0.69, h * 0.50), w * 0.06, h * 0.18)
            # 4 glowing optical fiber strands (blue, green, red, cyan) emerging from duct
            strand_colors = [QColor(56, 189, 248), QColor(74, 222, 128), QColor(248, 113, 113), QColor(250, 204, 21)]
            for idx_s, sc in enumerate(strand_colors):
                sy = h * (0.39 + idx_s * 0.075)
                painter.setPen(QPen(sc, 2.0, Qt.SolidLine, Qt.RoundCap))
                painter.drawLine(QPointF(w * 0.68, h * 0.50), QPointF(w * 0.87, sy))
                painter.setBrush(QBrush(sc))
                painter.drawEllipse(QPointF(w * 0.88, sy), 2.2, 2.2)

        # VEDANT CHANGE unique_pipe_feature_icons START | 09-12-2026 10:02 distinct icons per pipe material, joint, and feature
        elif itype == 'pipe_water_hdpe':
            # Black PE100 pipe with bright blue longitudinal water stripes & electrofusion coupler
            pr = QRectF(w * 0.14, h * 0.31, w * 0.72, h * 0.38)
            painter.setPen(QPen(QColor(15, 23, 42), 1.6))
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawRoundedRect(pr, 4.0, 4.0)
            painter.setPen(QPen(QColor(56, 189, 248), 2.6))
            painter.drawLine(QPointF(w * 0.16, h * 0.41), QPointF(w * 0.84, h * 0.41))
            painter.drawLine(QPointF(w * 0.16, h * 0.59), QPointF(w * 0.84, h * 0.59))
            painter.setPen(QPen(QColor(15, 23, 42), 1.4))
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawRoundedRect(QRectF(w * 0.45, h * 0.27, w * 0.10, h * 0.46), 2.0, 2.0)

        elif itype == 'pipe_water_upvc':
            # Light sky-blue rigid uPVC pressure pipe with rubber-ring socket & flow arrow
            pr = QRectF(w * 0.20, h * 0.32, w * 0.64, h * 0.36)
            pg = QLinearGradient(pr.topLeft(), pr.bottomLeft())
            pg.setColorAt(0.0, QColor(186, 230, 253))
            pg.setColorAt(0.45, QColor(56, 189, 248))
            pg.setColorAt(1.0, QColor(2, 132, 199))
            painter.setPen(QPen(QColor(3, 105, 161), 1.5))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pr, 3.5, 3.5)
            painter.setBrush(QBrush(QColor(14, 165, 233)))
            painter.drawRoundedRect(QRectF(w * 0.14, h * 0.27, w * 0.08, h * 0.46), 2.5, 2.5)
            painter.setPen(QPen(QColor(255, 255, 255), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            painter.drawLine(QPointF(w * 0.33, h * 0.50), QPointF(w * 0.69, h * 0.50))
            painter.drawLine(QPointF(w * 0.62, h * 0.43), QPointF(w * 0.69, h * 0.50))
            painter.drawLine(QPointF(w * 0.62, h * 0.57), QPointF(w * 0.69, h * 0.50))

        elif itype == 'pipe_water_ms':
            # Brushed Mild Steel water main with 3 bolted steel flange rings & blue water band
            pr = QRectF(w * 0.14, h * 0.30, w * 0.72, h * 0.40)
            pg = QLinearGradient(pr.topLeft(), pr.bottomLeft())
            pg.setColorAt(0.0, QColor(100, 116, 139))
            pg.setColorAt(0.4, QColor(226, 232, 240))
            pg.setColorAt(1.0, QColor(51, 65, 85))
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pr, 3.0, 3.0)
            painter.setPen(QPen(QColor(14, 165, 233), 3.0))
            painter.drawLine(QPointF(w * 0.16, h * 0.50), QPointF(w * 0.84, h * 0.50))
            painter.setPen(QPen(QColor(30, 41, 59), 1.4))
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            for fx in (w * 0.14, w * 0.48, w * 0.82):
                painter.drawRoundedRect(QRectF(fx, h * 0.24, w * 0.045, h * 0.52), 1.5, 1.5)

        elif itype == 'pipe_gas_pe100':
            # Black PE100 high-pressure gas pipe with twin yellow warning stripes & thick SDR11 wall
            pr = QRectF(w * 0.14, h * 0.30, w * 0.72, h * 0.40)
            painter.setPen(QPen(QColor(15, 23, 42), 1.6))
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawRoundedRect(pr, 4.0, 4.0)
            painter.setPen(QPen(QColor(250, 204, 21), 2.8))
            painter.drawLine(QPointF(w * 0.16, h * 0.40), QPointF(w * 0.84, h * 0.40))
            painter.drawLine(QPointF(w * 0.16, h * 0.60), QPointF(w * 0.84, h * 0.60))
            painter.setPen(QPen(QColor(250, 204, 21), 1.5))
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.drawEllipse(QPointF(w * 0.84, h * 0.50), w * 0.05, h * 0.19)

        elif itype == 'pipe_gas_steel':
            # 3LPE coated Carbon Steel trunk gas line with welded steel flanges & yellow hazard band
            pr = QRectF(w * 0.14, h * 0.30, w * 0.72, h * 0.40)
            pg = QLinearGradient(pr.topLeft(), pr.bottomLeft())
            pg.setColorAt(0.0, QColor(148, 163, 184))
            pg.setColorAt(0.4, QColor(241, 245, 249))
            pg.setColorAt(1.0, QColor(71, 85, 105))
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pr, 3.0, 3.0)
            painter.setBrush(QBrush(QColor(250, 204, 21)))
            painter.drawRect(QRectF(w * 0.28, h * 0.31, w * 0.16, h * 0.38))
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            for fx in (w * 0.14, w * 0.62, w * 0.82):
                painter.drawRoundedRect(QRectF(fx, h * 0.24, w * 0.045, h * 0.52), 1.5, 1.5)

        elif itype == 'pipe_ofc_dwc':
            # Corrugated orange/black DWC telecom protection duct with cable line
            pr = QRectF(w * 0.16, h * 0.31, w * 0.68, h * 0.38)
            painter.setPen(QPen(QColor(124, 45, 18), 1.5))
            painter.setBrush(QBrush(QColor(234, 88, 12)))
            painter.drawRoundedRect(pr, 3.0, 3.0)
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            cx = w * 0.19
            while cx < w * 0.79:
                painter.drawRoundedRect(QRectF(cx, h * 0.26, w * 0.045, h * 0.48), 1.5, 1.5)
                cx += w * 0.075

        elif itype == 'pipe_ofc_microduct':
            # 7-way Multi-Duct Microduct Bundle showing honeycomb cluster of colored tubes
            pr = QRectF(w * 0.14, h * 0.29, w * 0.46, h * 0.42)
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawRoundedRect(pr, 4.0, 4.0)
            # Bundle end face circle with 7 colored microducts
            ex, ey = w * 0.68, h * 0.50
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.drawEllipse(QPointF(ex, ey), w * 0.16, h * 0.24)
            mc = [QColor(249, 115, 22), QColor(56, 189, 248), QColor(74, 222, 128), QColor(250, 204, 21), QColor(248, 113, 113), QColor(192, 132, 252), QColor(255, 255, 255)]
            offsets = [(0, 0), (0, -0.12), (0, 0.12), (-0.08, -0.06), (0.08, -0.06), (-0.08, 0.06), (0.08, 0.06)]
            for c_m, (ox, oy) in zip(mc, offsets):
                painter.setPen(QPen(c_m, 1.0))
                painter.setBrush(QBrush(c_m))
                painter.drawEllipse(QPointF(ex + w * ox, ey + h * oy), 3.2, 3.2)

        elif itype == 'pipe_ofc_conduit':
            # Rigid grey uPVC telecom/streetlight electrical conduit with coupling & wires
            pr = QRectF(w * 0.14, h * 0.34, w * 0.58, h * 0.32)
            pg = QLinearGradient(pr.topLeft(), pr.bottomLeft())
            pg.setColorAt(0.0, QColor(203, 213, 225))
            pg.setColorAt(0.5, QColor(148, 163, 184))
            pg.setColorAt(1.0, QColor(71, 85, 105))
            painter.setPen(QPen(QColor(51, 65, 85), 1.5))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pr, 3.0, 3.0)
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            painter.drawRoundedRect(QRectF(w * 0.38, h * 0.30, w * 0.08, h * 0.40), 2.0, 2.0)
            for wy, wc in ((h * 0.43, QColor(239, 68, 68)), (h * 0.50, QColor(250, 204, 21)), (h * 0.57, QColor(59, 130, 246))):
                painter.setPen(QPen(wc, 2.2, Qt.SolidLine, Qt.RoundCap))
                painter.drawLine(QPointF(w * 0.72, wy), QPointF(w * 0.87, wy))

        elif itype == 'pipe_perforated_drain':
            # Slotted perforated sub-soil drain pipe with drainage holes & gravel filter dots
            pr = QRectF(w * 0.14, h * 0.32, w * 0.72, h * 0.36)
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            painter.drawRoundedRect(pr, 4.0, 4.0)
            painter.setBrush(QBrush(QColor(14, 165, 233)))
            sx = w * 0.20
            while sx < w * 0.80:
                painter.drawRoundedRect(QRectF(sx, h * 0.39, w * 0.04, h * 0.07), 1.0, 1.0)
                painter.drawRoundedRect(QRectF(sx, h * 0.54, w * 0.04, h * 0.07), 1.0, 1.0)
                sx += w * 0.10
            # Gravel filter stones below pipe
            painter.setPen(Qt.NoPen)
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            for gx in (w * 0.20, w * 0.32, w * 0.44, w * 0.56, w * 0.68, w * 0.80):
                painter.drawEllipse(QPointF(gx, h * 0.75), 3.0, 2.5)
        # // VEDANT CHANGE unique_pipe_feature_icons END | 09-12-2026 10:02

        elif itype == 'pipe_sewer_brown':
            # Realistic glazed terracotta stoneware sewer pipe with bell socket & rubber gasket
            pipe_rect = QRectF(w * 0.20, h * 0.31, w * 0.64, h * 0.38)
            pg = QLinearGradient(pipe_rect.topLeft(), pipe_rect.bottomLeft())
            pg.setColorAt(0.0, QColor(217, 119, 6))
            pg.setColorAt(0.4, QColor(146, 64, 14))
            pg.setColorAt(1.0, QColor(92, 40, 10))
            painter.setPen(QPen(QColor(69, 26, 3), 1.6))
            painter.setBrush(QBrush(pg))
            painter.drawRoundedRect(pipe_rect, 4.0, 4.0)
            painter.setBrush(QBrush(QColor(120, 53, 15)))
            painter.drawRoundedRect(QRectF(w * 0.13, h * 0.24, w * 0.10, h * 0.52), 3.0, 3.0)
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.drawRect(QRectF(w * 0.23, h * 0.30, w * 0.025, h * 0.40))
        # // VEDANT CHANGE realistic_system_and_utility_icons END | 08-12-2026 17:19
        # ===== VEDANT CHANGE add_outflow_pipe_icon START | 28-10-2026 =====
        # Render vector icon for Outflow Culvert Pipe with flared collar and water cascade
        elif itype == 'pipe_outflow':
            # Background outfall headwall wing bank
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

            # Slanted concrete pipe barrel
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

            # Left inlet bell collar
            bell_rect = QRectF(p_x1 - w * 0.03, p_y_top1 - h * 0.02, w * 0.06, (p_y_bot1 - p_y_top1) + h * 0.04)
            painter.setBrush(QBrush(QColor(71, 85, 105)))
            painter.drawRoundedRect(bell_rect, 3.0, 3.0)

            # Flared outlet end collar
            collar_rect = QRectF(p_x2 - w * 0.03, p_y_top2 - h * 0.03, w * 0.06, (p_y_bot2 - p_y_top2) + h * 0.06)
            col_grad = QLinearGradient(collar_rect.topLeft(), collar_rect.bottomLeft())
            col_grad.setColorAt(0.0, QColor(226, 232, 240))
            col_grad.setColorAt(1.0, QColor(71, 85, 105))
            painter.setBrush(QBrush(col_grad))
            painter.setPen(QPen(QColor(30, 41, 59), 1.6))
            painter.drawRoundedRect(collar_rect, 3.0, 3.0)

            # Outfall mouth aperture
            bore_rect = QRectF(p_x2 - w * 0.015, p_y_top2 + h * 0.03, w * 0.05, (p_y_bot2 - p_y_top2) - h * 0.06)
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.setPen(Qt.NoPen)
            painter.drawEllipse(bore_rect)

            # Gushing water flow jet / stream discharging out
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

            # Water outfall basin splash
            splash_rect = QRectF(w * 0.72, h * 0.76, w * 0.22, h * 0.08)
            s_grad = QRadialGradient(splash_rect.center(), splash_rect.width() / 2.0)
            s_grad.setColorAt(0.0, QColor(56, 189, 248, 160))
            s_grad.setColorAt(1.0, QColor(14, 165, 233, 0))
            painter.setBrush(QBrush(s_grad))
            painter.setPen(QPen(QColor(186, 230, 253, 190), 1.0))
            painter.drawEllipse(splash_rect)

            # Directional flow arrow inside pipe barrel
            painter.setPen(QPen(QColor(14, 165, 233), 2.0, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
            arr_y = (p_y_top1 + p_y_bot1) / 2.0
            painter.drawLine(QPointF(w * 0.22, arr_y), QPointF(w * 0.50, arr_y + h * 0.025))
            painter.drawLine(QPointF(w * 0.43, arr_y - h * 0.04), QPointF(w * 0.50, arr_y + h * 0.025))
            painter.drawLine(QPointF(w * 0.44, arr_y + h * 0.08), QPointF(w * 0.50, arr_y + h * 0.025))

            # Outflow badge
            badge_rect = QRectF(w * 0.16, h * 0.72, w * 0.38, h * 0.14)
            painter.setBrush(QBrush(QColor(15, 23, 42, 225)))
            painter.setPen(QPen(QColor(14, 165, 233), 1.2))
            painter.drawRoundedRect(badge_rect, 3.0, 3.0)
            painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
            painter.setPen(QPen(QColor(56, 189, 248)))
            painter.drawText(badge_rect, Qt.AlignCenter, "OUTFLOW")
        # ===== VEDANT CHANGE add_outflow_pipe_icon END | 28-10-2026 =====
    # ===== VEDANT CHANGE five_pipe_types_in_assets_library END | 06-10-2026 =====

        # ===== VEDANT CHANGE realistic_life_like_manhole_icons START | 27-10-2026 =====
        # Render real life-like 3D isometric manholes with precast concrete shading, ductile iron covers, and 2-way, 3-way, 4-way turn pipes
        elif itype in ('manhole_std', 'manhole_drop', 'manhole_2way', 'manhole_3way', 'manhole_4way'):
            # Isometric perspective vertices of rectangular concrete chamber
            p_tl = QPointF(w * 0.45, h * 0.09)
            p_tr = QPointF(w * 0.81, h * 0.20)
            p_br = QPointF(w * 0.58, h * 0.37)
            p_bl = QPointF(w * 0.22, h * 0.26)

            # Chamber base vertices
            b_tl = QPointF(w * 0.45, h * 0.65)
            b_tr = QPointF(w * 0.81, h * 0.75)
            b_br = QPointF(w * 0.58, h * 0.91)
            b_bl = QPointF(w * 0.22, h * 0.81)

            # --- A. CONNECTED PIPES ACCORDING TO TURNING CONFIGURATION ---
            # Helper to draw a realistic 3D concrete/composite pipe barrel
            def draw_pipe_barrel(start_pt, end_pt, p_h_ratio=0.20, col_base=(100, 116, 139), is_bell=True):
                path = QPainterPath()
                half_h = h * p_h_ratio / 2.0
                path.moveTo(start_pt.x(), start_pt.y() - half_h)
                path.lineTo(end_pt.x(), end_pt.y() - half_h)
                path.lineTo(end_pt.x(), end_pt.y() + half_h)
                path.lineTo(start_pt.x(), start_pt.y() + half_h)
                path.closeSubpath()
                p_grad = QLinearGradient(start_pt.x(), start_pt.y() - half_h, start_pt.x(), start_pt.y() + half_h)
                p_grad.setColorAt(0.0, QColor(col_base[0] + 30, col_base[1] + 30, col_base[2] + 30))
                p_grad.setColorAt(0.3, QColor(min(255, col_base[0] + 65), min(255, col_base[1] + 65), min(255, col_base[2] + 65)))
                p_grad.setColorAt(0.8, QColor(col_base[0] - 20, col_base[1] - 20, col_base[2] - 20))
                p_grad.setColorAt(1.0, QColor(max(0, col_base[0] - 50), max(0, col_base[1] - 50), max(0, col_base[2] - 50)))
                painter.setBrush(QBrush(p_grad))
                painter.setPen(QPen(QColor(15, 23, 42), 1.2))
                painter.drawPath(path)
                if is_bell:
                    lip_path = QPainterPath()
                    lip_path.addEllipse(QPointF(start_pt.x(), start_pt.y()), w * 0.038, half_h * 1.05)
                    painter.setBrush(QBrush(QColor(30, 41, 59)))
                    painter.drawPath(lip_path)

            # 1. Pipe 1 (Main Inlet from Left - standard on all manholes)
            draw_pipe_barrel(QPointF(w * 0.06, h * 0.54), QPointF(w * 0.25, h * 0.58), p_h_ratio=0.20)

            # 2. Pipe 2 (Outlet on Right - present in std, 3way, 4way)
            if itype in ('manhole_std', 'manhole_drop', 'manhole_3way', 'manhole_4way'):
                draw_pipe_barrel(QPointF(w * 0.70, h * 0.57), QPointF(w * 0.94, h * 0.62), p_h_ratio=0.19, is_bell=False)

            # 3. Pipe 3 (90° Turn or Lateral Branch on Front-Right Face)
            if itype in ('manhole_2way', 'manhole_3way', 'manhole_4way'):
                f_pipe = QPainterPath()
                f_pipe.moveTo(w * 0.40, h * 0.72)
                f_pipe.lineTo(w * 0.48, h * 0.88)
                f_pipe.lineTo(w * 0.56, h * 0.84)
                f_pipe.lineTo(w * 0.48, h * 0.68)
                f_pipe.closeSubpath()
                fp_grad = QLinearGradient(w * 0.40, h * 0.72, w * 0.56, h * 0.84)
                fp_grad.setColorAt(0.0, QColor(148, 163, 184))
                fp_grad.setColorAt(0.5, QColor(71, 85, 105))
                fp_grad.setColorAt(1.0, QColor(30, 41, 59))
                painter.setBrush(QBrush(fp_grad))
                painter.setPen(QPen(QColor(15, 23, 42), 1.2))
                painter.drawPath(f_pipe)
                fr_lip = QPainterPath()
                fr_lip.addEllipse(QPointF(w * 0.52, h * 0.86), w * 0.045, h * 0.055)
                painter.setBrush(QBrush(QColor(15, 23, 42)))
                painter.drawPath(fr_lip)

            # 4. Pipe 4 (Rear Culvert Inflow for 4-Way Cross Junction)
            if itype == 'manhole_4way':
                b_pipe = QPainterPath()
                b_pipe.moveTo(w * 0.55, h * 0.16)
                b_pipe.lineTo(w * 0.63, h * 0.05)
                b_pipe.lineTo(w * 0.69, h * 0.07)
                b_pipe.lineTo(w * 0.61, h * 0.19)
                b_pipe.closeSubpath()
                painter.setBrush(QBrush(QColor(71, 85, 105)))
                painter.setPen(QPen(QColor(15, 23, 42), 1.0))
                painter.drawPath(b_pipe)

            # --- B. REALISTIC PRECAST CONCRETE CHAMBER WALLS ---
            # 1. Left chamber wall (concrete texture with realistic bevel)
            left_path = QPainterPath()
            left_path.moveTo(p_bl)
            left_path.lineTo(p_tl)
            left_path.lineTo(b_tl)
            left_path.lineTo(b_bl)
            left_path.closeSubpath()
            l_grad = QLinearGradient(p_tl, b_bl)
            l_grad.setColorAt(0.0, QColor(148, 163, 184, 240))
            l_grad.setColorAt(0.5, QColor(100, 116, 139, 245))
            l_grad.setColorAt(1.0, QColor(51, 65, 85, 250))
            painter.setBrush(QBrush(l_grad))
            painter.setPen(QPen(QColor(203, 213, 225), 1.5))
            painter.drawPath(left_path)

            # Concrete wall chamfer line
            painter.setPen(QPen(QColor(241, 245, 249, 140), 1.0))
            painter.drawLine(p_bl, b_bl)

            # 2. Front / Right chamber wall (sun-lit concrete face)
            right_path = QPainterPath()
            right_path.moveTo(p_bl)
            right_path.lineTo(p_br)
            right_path.lineTo(b_br)
            right_path.lineTo(b_bl)
            right_path.closeSubpath()
            r_grad = QLinearGradient(p_bl, b_br)
            r_grad.setColorAt(0.0, QColor(203, 213, 225, 245))
            r_grad.setColorAt(0.4, QColor(148, 163, 184, 250))
            r_grad.setColorAt(1.0, QColor(71, 85, 105, 250))
            painter.setBrush(QBrush(r_grad))
            painter.setPen(QPen(QColor(226, 232, 240), 1.5))
            painter.drawPath(right_path)

            # Far back wall edge in perspective
            far_path = QPainterPath()
            far_path.moveTo(p_tr)
            far_path.lineTo(p_br)
            far_path.lineTo(b_br)
            far_path.lineTo(b_tr)
            far_path.closeSubpath()
            f_grad = QLinearGradient(p_tr, b_br)
            f_grad.setColorAt(0.0, QColor(71, 85, 105, 210))
            f_grad.setColorAt(1.0, QColor(30, 41, 59, 230))
            painter.setBrush(QBrush(f_grad))
            painter.setPen(QPen(QColor(100, 116, 139), 1.2))
            painter.drawPath(far_path)

            # --- C. TOP CONCRETE SLAB & DUCTILE IRON MANHOLE COVER ---
            top_frame = QPainterPath()
            top_frame.moveTo(p_tl)
            top_frame.lineTo(p_tr)
            top_frame.lineTo(p_br)
            top_frame.lineTo(p_bl)
            top_frame.closeSubpath()
            t_grad = QLinearGradient(p_tl, p_br)
            t_grad.setColorAt(0.0, QColor(226, 232, 240))
            t_grad.setColorAt(0.5, QColor(160, 175, 195))
            t_grad.setColorAt(1.0, QColor(100, 116, 139))
            painter.setBrush(QBrush(t_grad))
            painter.setPen(QPen(QColor(248, 250, 252), 1.8))
            painter.drawPath(top_frame)

            cx = (p_tl.x() + p_tr.x() + p_br.x() + p_bl.x()) / 4.0
            cy = (p_tl.y() + p_tr.y() + p_br.y() + p_bl.y()) / 4.0

            # Real Life-Like Ductile Iron Circular Cover (Class D400 heavy duty)
            c_rx, c_ry = w * 0.16, h * 0.08
            cover_outer = QPainterPath()
            cover_outer.addEllipse(QPointF(cx, cy), c_rx, c_ry)
            c_grad = QLinearGradient(cx - c_rx, cy - c_ry, cx + c_rx, cy + c_ry)
            c_grad.setColorAt(0.0, QColor(71, 85, 105))
            c_grad.setColorAt(0.3, QColor(30, 41, 59))
            c_grad.setColorAt(0.8, QColor(15, 23, 42))
            c_grad.setColorAt(1.0, QColor(51, 65, 85))
            painter.setBrush(QBrush(c_grad))
            painter.setPen(QPen(QColor(15, 23, 42), 1.6))
            painter.drawPath(cover_outer)

            # Embossed anti-slip concentric tread ring
            cover_inner = QPainterPath()
            cover_inner.addEllipse(QPointF(cx, cy), c_rx * 0.75, c_ry * 0.75)
            ci_grad = QLinearGradient(cx - c_rx * 0.75, cy - c_ry * 0.75, cx + c_rx * 0.75, cy + c_ry * 0.75)
            ci_grad.setColorAt(0.0, QColor(30, 41, 59))
            ci_grad.setColorAt(0.5, QColor(51, 65, 85))
            ci_grad.setColorAt(1.0, QColor(15, 23, 42))
            painter.setBrush(QBrush(ci_grad))
            painter.setPen(QPen(QColor(100, 116, 139), 1.2))
            painter.drawPath(cover_inner)

            # Cast iron keyhole / lift slot
            painter.setPen(Qt.NoPen)
            painter.setBrush(QBrush(QColor(10, 15, 25)))
            painter.drawEllipse(QRectF(cx - w * 0.015, cy - h * 0.012, w * 0.03, h * 0.024))

            # --- D. DRAINAGE FLOW BENCHING & TURNING CHANNEL VISUALIZATION ---
            if itype == 'manhole_2way':
                # 90-degree curved turn flow badge (Cyan/Amber)
                painter.setPen(QPen(QColor(245, 158, 11), 2.2, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin))
                arc_path = QPainterPath()
                arc_path.moveTo(w * 0.14, h * 0.66)
                arc_path.quadTo(w * 0.36, h * 0.72, w * 0.44, h * 0.86)
                painter.drawPath(arc_path)
                painter.drawLine(QPointF(w * 0.40, h * 0.86), QPointF(w * 0.44, h * 0.86))
                painter.drawLine(QPointF(w * 0.44, h * 0.82), QPointF(w * 0.44, h * 0.86))

                badge_rect = QRectF(w * 0.24, h * 0.38, w * 0.28, h * 0.16)
                painter.setBrush(QBrush(QColor(15, 23, 42, 220)))
                painter.setPen(QPen(QColor(245, 158, 11), 1.2))
                painter.drawRoundedRect(badge_rect, 3.0, 3.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
                painter.setPen(QPen(QColor(251, 191, 36)))
                painter.drawText(badge_rect, Qt.AlignCenter, "90° TURN")

            elif itype == 'manhole_3way':
                badge_rect = QRectF(w * 0.24, h * 0.38, w * 0.28, h * 0.16)
                painter.setBrush(QBrush(QColor(15, 23, 42, 220)))
                painter.setPen(QPen(QColor(56, 189, 248), 1.2))
                painter.drawRoundedRect(badge_rect, 3.0, 3.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
                painter.setPen(QPen(QColor(56, 189, 248)))
                painter.drawText(badge_rect, Qt.AlignCenter, "3-WAY TEE")

            elif itype == 'manhole_4way':
                badge_rect = QRectF(w * 0.24, h * 0.38, w * 0.28, h * 0.16)
                painter.setBrush(QBrush(QColor(15, 23, 42, 220)))
                painter.setPen(QPen(QColor(168, 85, 247), 1.2))
                painter.drawRoundedRect(badge_rect, 3.0, 3.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
                painter.setPen(QPen(QColor(192, 132, 252)))
                painter.drawText(badge_rect, Qt.AlignCenter, "4-WAY +")

            elif itype == 'manhole_drop':
                dp_rect = QRectF(w * 0.74, h * 0.25, w * 0.08, h * 0.52)
                dp_grad = QLinearGradient(dp_rect.topLeft(), dp_rect.topRight())
                dp_grad.setColorAt(0.0, QColor(14, 165, 233))
                dp_grad.setColorAt(0.5, QColor(56, 189, 248))
                dp_grad.setColorAt(1.0, QColor(2, 132, 199))
                painter.setBrush(QBrush(dp_grad))
                painter.setPen(QPen(QColor(2, 132, 199), 1.4))
                painter.drawRoundedRect(dp_rect, 2.0, 2.0)
        # ===== VEDANT CHANGE distinct_3way_4way_cylindrical_manholes START | 28-10-2026 =====
        # Render distinct 3D isometric vector icons for standard, 3-way tee, and 4-way cross cylindrical circular manholes
        elif itype in ('manhole_cylindrical','manhole_cylindrical_2way','manhole_cylindrical_3way', 'manhole_cylindrical_4way'):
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
                rear_lip = QPainterPath()
                rear_lip.addEllipse(QPointF(w * 0.50, h * 0.06), w * 0.06, h * 0.02)
                painter.setBrush(QBrush(QColor(30, 41, 59)))
                painter.drawPath(rear_lip)

            # 1. Connected Inflow and Outflow pipe barrels
            draw_pipe(w * 0.06, w * 0.32, h * 0.65, h * 0.18)
            in_lip = QPainterPath()
            in_lip.addEllipse(QPointF(w * 0.06, h * 0.65), w * 0.03, h * 0.09)
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawPath(in_lip)
            if itype in ('manhole_cylindrical', 'manhole_cylindrical_3way', 'manhole_cylindrical_4way'):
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

            # 4. Pipe 3: Front Branch Pipe (for 2-Way 90° Turn, 3-Way Tee, and 4-Way Cross)
            if itype in ('manhole_cylindrical_2way', 'manhole_cylindrical_3way', 'manhole_cylindrical_4way'):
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
                fr_lip = QPainterPath()
                fr_lip.addEllipse(QPointF(w * 0.50, h * 0.88), w * 0.10, h * 0.045)
                painter.setBrush(QBrush(QColor(30, 41, 59)))
                painter.setPen(QPen(QColor(15, 23, 42), 1.3))
                painter.drawPath(fr_lip)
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
            elif itype == 'manhole_cylindrical_2way':
                badge_rect = QRectF(w * 0.25, h * 0.42, w * 0.50, h * 0.15)
                painter.setBrush(QBrush(QColor(15, 23, 42, 230)))
                painter.setPen(QPen(QColor(245, 158, 11), 1.2))
                painter.drawRoundedRect(badge_rect, 3.0, 3.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
                painter.setPen(QPen(QColor(251, 191, 36)))
                painter.drawText(badge_rect, Qt.AlignCenter, "90° TURN")
            else:
                badge_rect = QRectF(w * 0.27, h * 0.44, w * 0.46, h * 0.14)
                painter.setBrush(QBrush(QColor(15, 23, 42, 225)))
                painter.setPen(QPen(QColor(56, 189, 248), 1.2))
                painter.drawRoundedRect(badge_rect, 3.0, 3.0)
                painter.setFont(QFont("Segoe UI", 7, QFont.Bold))
                painter.setPen(QPen(QColor(56, 189, 248)))
                painter.drawText(badge_rect, Qt.AlignCenter, "CYLINDRICAL")
        # ===== VEDANT CHANGE distinct_3way_4way_cylindrical_manholes END | 28-10-2026 =====
        # ===== VEDANT CHANGE realistic_life_like_manhole_icons END | 27-10-2026 =====


        elif itype == 'mouth_curb':
            curb_path = QPainterPath()
            curb_path.moveTo(w * 0.50, h * 0.20)
            curb_path.lineTo(w * 0.78, h * 0.20)
            curb_path.lineTo(w * 0.78, h * 0.75)
            curb_path.lineTo(w * 0.20, h * 0.75)
            curb_path.lineTo(w * 0.38, h * 0.45)
            curb_path.lineTo(w * 0.50, h * 0.45)
            curb_path.closeSubpath()
            painter.setPen(QPen(QColor(71, 85, 105), 1.8))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawPath(curb_path)

            mouth_rect = QRectF(w * 0.44, h * 0.40, w * 0.26, h * 0.12)
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.setPen(QPen(QColor(245, 158, 11), 1.5))
            painter.drawRoundedRect(mouth_rect, 2.0, 2.0)

            painter.setPen(QPen(QColor(14, 165, 233), 2.0, Qt.SolidLine, Qt.RoundCap))
            painter.drawLine(QPointF(w * 0.24, h * 0.56), QPointF(w * 0.42, h * 0.46))
            painter.drawLine(QPointF(w * 0.28, h * 0.64), QPointF(w * 0.46, h * 0.50))

        elif itype == 'mouth_grate':
            sump_rect = QRectF(w * 0.24, h * 0.42, w * 0.52, h * 0.38)
            painter.setPen(QPen(QColor(71, 85, 105), 1.8))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawRect(sump_rect)

            frame_rect = QRectF(w * 0.20, h * 0.26, w * 0.60, h * 0.18)
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.setPen(QPen(QColor(234, 88, 12), 1.8))
            painter.drawRoundedRect(frame_rect, 3.0, 3.0)

            painter.setPen(QPen(QColor(226, 232, 240), 2.0))
            for gx in [0.28, 0.36, 0.44, 0.52, 0.60, 0.68]:
                painter.drawLine(QPointF(w * gx, h * 0.29), QPointF(w * gx, h * 0.41))

        elif itype == 'mouth_combo':
            curb_rect = QRectF(w * 0.20, h * 0.22, w * 0.26, h * 0.40)
            painter.setPen(QPen(QColor(71, 85, 105), 1.5))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawRoundedRect(curb_rect, 3.0, 3.0)

            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.drawRect(QRectF(w * 0.24, h * 0.34, w * 0.20, h * 0.10))

            grate_rect = QRectF(w * 0.48, h * 0.42, w * 0.38, h * 0.34)
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.setPen(QPen(QColor(234, 88, 12), 1.5))
            painter.drawRoundedRect(grate_rect, 2.0, 2.0)
            painter.setPen(QPen(QColor(226, 232, 240), 1.8))
            for gx in [0.55, 0.63, 0.71, 0.79]:
                painter.drawLine(QPointF(w * gx, h * 0.46), QPointF(w * gx, h * 0.72))

        elif itype == 'chute_drain':
            steps_path = QPainterPath()
            steps_path.moveTo(w * 0.20, h * 0.24)
            steps_path.lineTo(w * 0.38, h * 0.24)
            steps_path.lineTo(w * 0.38, h * 0.42)
            steps_path.lineTo(w * 0.56, h * 0.42)
            steps_path.lineTo(w * 0.56, h * 0.60)
            steps_path.lineTo(w * 0.78, h * 0.60)
            steps_path.lineTo(w * 0.78, h * 0.78)
            steps_path.lineTo(w * 0.62, h * 0.78)
            steps_path.lineTo(w * 0.20, h * 0.38)
            steps_path.closeSubpath()
            painter.setPen(QPen(QColor(71, 85, 105), 1.8))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawPath(steps_path)

            painter.setPen(QPen(QColor(14, 165, 233), 2.2, Qt.SolidLine, Qt.RoundCap))
            painter.drawLine(QPointF(w * 0.24, h * 0.20), QPointF(w * 0.36, h * 0.20))
            painter.drawLine(QPointF(w * 0.36, h * 0.20), QPointF(w * 0.40, h * 0.38))
            painter.drawLine(QPointF(w * 0.40, h * 0.38), QPointF(w * 0.54, h * 0.38))
            painter.drawLine(QPointF(w * 0.54, h * 0.38), QPointF(w * 0.58, h * 0.56))
            painter.drawLine(QPointF(w * 0.58, h * 0.56), QPointF(w * 0.74, h * 0.56))

        elif itype == 'outfall_apron':
            hw_rect = QRectF(w * 0.20, h * 0.24, w * 0.60, h * 0.32)
            painter.setPen(QPen(QColor(71, 85, 105), 1.8))
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawRoundedRect(hw_rect, 3.0, 3.0)

            pm_rect = QRectF(w * 0.40, h * 0.30, w * 0.20, h * 0.20)
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.setPen(QPen(QColor(14, 165, 233), 1.8))
            painter.drawEllipse(pm_rect)

            apron_path = QPainterPath()
            apron_path.moveTo(w * 0.26, h * 0.56)
            apron_path.lineTo(w * 0.74, h * 0.56)
            apron_path.lineTo(w * 0.84, h * 0.76)
            apron_path.lineTo(w * 0.16, h * 0.76)
            apron_path.closeSubpath()
            painter.setBrush(QBrush(QColor(203, 213, 225)))
            painter.setPen(QPen(QColor(100, 116, 139), 1.5))
            painter.drawPath(apron_path)

        elif itype in ('bedding_cradle', 'bedding_granular'):
            pipe_circle = QRectF(w * 0.32, h * 0.18, w * 0.36, h * 0.36)
            painter.setPen(QPen(QColor(71, 85, 105), 1.8))
            painter.setBrush(QBrush(QColor(203, 213, 225)))
            painter.drawEllipse(pipe_circle)

            bore_circle = QRectF(w * 0.38, h * 0.24, w * 0.24, h * 0.24)
            painter.setBrush(QBrush(QColor(14, 165, 233)))
            painter.drawEllipse(bore_circle)

            cradle_path = QPainterPath()
            cradle_path.moveTo(w * 0.22, h * 0.40)
            cradle_path.quadTo(w * 0.50, h * 0.62, w * 0.78, h * 0.40)
            cradle_path.lineTo(w * 0.82, h * 0.76)
            cradle_path.lineTo(w * 0.18, h * 0.76)
            cradle_path.closeSubpath()

            if itype == 'bedding_cradle':
                painter.setBrush(QBrush(QColor(100, 116, 139)))
                painter.setPen(QPen(QColor(51, 65, 85), 1.8))
            else:
                painter.setBrush(QBrush(QColor(217, 119, 6)))
                painter.setPen(QPen(QColor(180, 83, 9), 1.8))
            painter.drawPath(cradle_path)

        # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
        # Render vector icons for road infrastructure assets
        elif itype == 'pole_light':
            # Ground base plate
            bp_rect = QRectF(w * 0.38, h * 0.72, w * 0.24, h * 0.06)
            painter.setBrush(QBrush(QColor(100, 116, 139)))
            painter.setPen(QPen(QColor(51, 65, 85), 1.5))
            painter.drawRoundedRect(bp_rect, 2.0, 2.0)
            # Pole shaft
            pole_path = QPainterPath()
            pole_path.moveTo(w * 0.46, h * 0.72)
            pole_path.lineTo(w * 0.48, h * 0.22)
            pole_path.lineTo(w * 0.52, h * 0.22)
            pole_path.lineTo(w * 0.54, h * 0.72)
            pole_path.closeSubpath()
            p_grad = QLinearGradient(w * 0.46, 0.0, w * 0.54, 0.0)
            p_grad.setColorAt(0.0, QColor(203, 213, 225))
            p_grad.setColorAt(0.5, QColor(241, 245, 249))
            p_grad.setColorAt(1.0, QColor(148, 163, 184))
            painter.setBrush(QBrush(p_grad))
            painter.setPen(QPen(QColor(71, 85, 105), 1.2))
            painter.drawPath(pole_path)
            # Curved bracket arm
            arm_path = QPainterPath()
            arm_path.moveTo(w * 0.50, h * 0.22)
            arm_path.cubicTo(w * 0.50, h * 0.14, w * 0.65, h * 0.14, w * 0.68, h * 0.20)
            painter.setPen(QPen(QColor(148, 163, 184), 2.5))
            painter.setBrush(Qt.NoBrush)
            painter.drawPath(arm_path)
            # Luminaire head
            lum_rect = QRectF(w * 0.64, h * 0.19, w * 0.12, h * 0.05)
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.setPen(QPen(QColor(30, 41, 59), 1.0))
            painter.drawRoundedRect(lum_rect, 2.0, 2.0)
            # Warm light cone
            cone_path = QPainterPath()
            cone_path.moveTo(w * 0.66, h * 0.24)
            cone_path.lineTo(w * 0.58, h * 0.75)
            cone_path.lineTo(w * 0.82, h * 0.75)
            cone_path.lineTo(w * 0.74, h * 0.24)
            cone_path.closeSubpath()
            cone_grad = QLinearGradient(0.0, h * 0.24, 0.0, h * 0.75)
            cone_grad.setColorAt(0.0, QColor(251, 191, 36, 120))
            cone_grad.setColorAt(1.0, QColor(251, 191, 36, 15))
            painter.setBrush(QBrush(cone_grad))
            painter.setPen(Qt.NoPen)
            painter.drawPath(cone_path)

        elif itype == 'barrier_wall':
            # Concrete crash barrier / side wall profile
            bw_path = QPainterPath()
            bw_path.moveTo(w * 0.25, h * 0.76)
            bw_path.lineTo(w * 0.32, h * 0.58)
            bw_path.lineTo(w * 0.38, h * 0.26)
            bw_path.lineTo(w * 0.62, h * 0.26)
            bw_path.lineTo(w * 0.68, h * 0.58)
            bw_path.lineTo(w * 0.75, h * 0.76)
            bw_path.closeSubpath()
            bw_grad = QLinearGradient(w * 0.25, 0.0, w * 0.75, 0.0)
            bw_grad.setColorAt(0.0, QColor(148, 163, 184))
            bw_grad.setColorAt(0.4, QColor(226, 232, 240))
            bw_grad.setColorAt(1.0, QColor(100, 116, 139))
            painter.setBrush(QBrush(bw_grad))
            painter.setPen(QPen(QColor(51, 65, 85), 1.8))
            painter.drawPath(bw_path)
            # Reflector delineator plate
            ref_rect = QRectF(w * 0.45, h * 0.36, w * 0.10, h * 0.08)
            painter.setBrush(QBrush(QColor(234, 88, 12)))
            painter.setPen(QPen(QColor(255, 255, 255), 1.0))
            painter.drawRoundedRect(ref_rect, 1.5, 1.5)

        elif itype == 'footpath_paver':
            # Concrete curb stone
            curb_rect = QRectF(w * 0.16, h * 0.42, w * 0.14, h * 0.34)
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.setPen(QPen(QColor(71, 85, 105), 1.5))
            painter.drawRoundedRect(curb_rect, 2.0, 2.0)
            # Paved sidewalk surface
            pv_rect = QRectF(w * 0.30, h * 0.46, w * 0.54, h * 0.30)
            pv_grad = QLinearGradient(pv_rect.topLeft(), pv_rect.bottomLeft())
            pv_grad.setColorAt(0.0, QColor(245, 158, 11))
            pv_grad.setColorAt(1.0, QColor(180, 83, 9))
            painter.setBrush(QBrush(pv_grad))
            painter.setPen(QPen(QColor(120, 53, 15), 1.4))
            painter.drawRoundedRect(pv_rect, 3.0, 3.0)
            # Paver pattern lines
            painter.setPen(QPen(QColor(254, 243, 199, 140), 1.2))
            for px in [0.44, 0.58, 0.72]:
                painter.drawLine(QPointF(w * px, h * 0.46), QPointF(w * px, h * 0.76))

        elif itype == 'divider_median':
            # Median divider concrete block
            div_path = QPainterPath()
            div_path.moveTo(w * 0.20, h * 0.74)
            div_path.lineTo(w * 0.32, h * 0.54)
            div_path.lineTo(w * 0.40, h * 0.24)
            div_path.lineTo(w * 0.60, h * 0.24)
            div_path.lineTo(w * 0.68, h * 0.54)
            div_path.lineTo(w * 0.80, h * 0.74)
            div_path.closeSubpath()
            div_grad = QLinearGradient(div_path.boundingRect().topLeft(), div_path.boundingRect().topRight())
            div_grad.setColorAt(0.0, QColor(100, 116, 139))
            div_grad.setColorAt(0.5, QColor(203, 213, 225))
            div_grad.setColorAt(1.0, QColor(71, 85, 105))
            painter.setBrush(QBrush(div_grad))
            painter.setPen(QPen(QColor(30, 41, 59), 1.8))
            painter.drawPath(div_path)
            # Yellow hazard stripes
            painter.setPen(QPen(QColor(234, 179, 8), 2.5))
            painter.drawLine(QPointF(w * 0.35, h * 0.46), QPointF(w * 0.45, h * 0.36))
            painter.drawLine(QPointF(w * 0.45, h * 0.46), QPointF(w * 0.55, h * 0.36))
            painter.drawLine(QPointF(w * 0.55, h * 0.46), QPointF(w * 0.65, h * 0.36))

        elif itype == 'signal_pole':
            # Mast pole
            painter.setPen(QPen(QColor(100, 116, 139), 2.5))
            painter.drawLine(QPointF(w * 0.38, h * 0.74), QPointF(w * 0.38, h * 0.24))
            painter.drawLine(QPointF(w * 0.38, h * 0.24), QPointF(w * 0.62, h * 0.24))
            # Signal head housing
            sh_rect = QRectF(w * 0.58, h * 0.24, w * 0.16, h * 0.38)
            painter.setBrush(QBrush(QColor(15, 23, 42)))
            painter.setPen(QPen(QColor(51, 65, 85), 1.5))
            painter.drawRoundedRect(sh_rect, 4.0, 4.0)
            # Red, Yellow, Green lights
            painter.setPen(Qt.NoPen)
            painter.setBrush(QBrush(QColor(239, 68, 68)))
            painter.drawEllipse(QRectF(w * 0.62, h * 0.27, w * 0.08, w * 0.08))
            painter.setBrush(QBrush(QColor(234, 179, 8)))
            painter.drawEllipse(QRectF(w * 0.62, h * 0.37, w * 0.08, w * 0.08))
            painter.setBrush(QBrush(QColor(34, 197, 94)))
            painter.drawEllipse(QRectF(w * 0.62, h * 0.47, w * 0.08, w * 0.08))

        elif itype == 'road_marking':
            # Asphalt road surface
            rd_rect = QRectF(w * 0.18, h * 0.28, w * 0.64, h * 0.46)
            painter.setBrush(QBrush(QColor(30, 41, 59)))
            painter.setPen(QPen(QColor(15, 23, 42), 1.5))
            painter.drawRoundedRect(rd_rect, 4.0, 4.0)
            # White dashed thermoplastic lines
            painter.setPen(QPen(QColor(255, 255, 255), 3.0, Qt.DashLine))
            painter.drawLine(QPointF(w * 0.22, h * 0.51), QPointF(w * 0.78, h * 0.51))
        # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====

        # ===== VEDANT CHANGE angle_fitting_feature_icons START | 27-11-2026 10:23 render distinct vector icons for all 12 Pipe Angles & Fittings =====
        elif itype in (
            'ang_bend_45', 'ang_bend_90', 'ang_bend_90_door',
            'ang_tee_90', 'ang_tee_90_door', 'ang_cross_tee', 'ang_cross_tee_door',
            'ang_wye_45', 'ang_wye_45_door', 'ang_pipe_cowl', 'ang_nahani_trap', 'ang_pipe_clip'
        ):
            cx, cy = w * 0.50, h * 0.50
            u = min(w, h)
            body_pen = QPen(QColor(51, 65, 85), 1.6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            collar_brush = QBrush(QColor(71, 85, 105))

            def _swr_grad(x1, y1, x2, y2):
                g = QLinearGradient(x1, y1, x2, y2)
                g.setColorAt(0.0, QColor(148, 163, 184))
                g.setColorAt(0.35, QColor(226, 232, 240))
                g.setColorAt(0.75, QColor(120, 140, 165))
                g.setColorAt(1.0, QColor(71, 85, 105))
                return QBrush(g)

            def _draw_door_cap(dx, dy, r):
                painter.setPen(QPen(QColor(154, 52, 18), 1.4))
                painter.setBrush(QBrush(QColor(234, 88, 12)))
                painter.drawEllipse(QPointF(dx, dy), r, r)
                painter.setPen(QPen(QColor(254, 215, 170), 1.3, Qt.SolidLine, Qt.RoundCap))
                painter.drawLine(QPointF(dx - r * 0.5, dy), QPointF(dx + r * 0.5, dy))
                painter.drawLine(QPointF(dx, dy - r * 0.5), QPointF(dx, dy + r * 0.5))

            def _draw_collar(rx, ry, rw, rh):
                painter.setPen(body_pen)
                painter.setBrush(collar_brush)
                painter.drawRoundedRect(QRectF(rx, ry, rw, rh), 2.5, 2.5)

            if itype == 'ang_bend_45':
                # 45-degree streamlined elbow
                p = QPainterPath()
                p.moveTo(cx - u * 0.42, cy + u * 0.08)
                p.lineTo(cx - u * 0.06, cy + u * 0.08)
                p.quadTo(cx + u * 0.04, cy + u * 0.08, cx + u * 0.14, cy - u * 0.02)
                p.lineTo(cx + u * 0.34, cy - u * 0.22)
                p.lineTo(cx + u * 0.18, cy - u * 0.38)
                p.lineTo(cx - u * 0.02, cy - u * 0.18)
                p.quadTo(cx - u * 0.08, cy - u * 0.14, cx - u * 0.14, cy - u * 0.14)
                p.lineTo(cx - u * 0.42, cy - u * 0.14)
                p.closeSubpath()
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx - u * 0.4, cy - u * 0.3, cx + u * 0.3, cy + u * 0.2))
                painter.drawPath(p)
                _draw_collar(cx - u * 0.46, cy - u * 0.18, u * 0.09, u * 0.30)
                # Angled outlet collar
                painter.save()
                painter.translate(cx + u * 0.28, cy - u * 0.32)
                painter.rotate(-45.0)
                _draw_collar(-u * 0.045, -u * 0.15, u * 0.09, u * 0.30)
                painter.restore()

            elif itype in ('ang_bend_90', 'ang_bend_90_door'):
                # 90-degree L-bend elbow
                p = QPainterPath()
                p.moveTo(cx - u * 0.40, cy + u * 0.30)
                p.lineTo(cx + u * 0.06, cy + u * 0.30)
                p.quadTo(cx + u * 0.26, cy + u * 0.30, cx + u * 0.26, cy + u * 0.10)
                p.lineTo(cx + u * 0.26, cy - u * 0.34)
                p.lineTo(cx + u * 0.02, cy - u * 0.34)
                p.lineTo(cx + u * 0.02, cy + u * 0.02)
                p.quadTo(cx + u * 0.02, cy + u * 0.06, cx - u * 0.04, cy + u * 0.06)
                p.lineTo(cx - u * 0.40, cy + u * 0.06)
                p.closeSubpath()
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx - u * 0.4, cy - u * 0.3, cx + u * 0.3, cy + u * 0.3))
                painter.drawPath(p)
                _draw_collar(cx - u * 0.44, cy + u * 0.02, u * 0.09, u * 0.32)
                _draw_collar(cx - u * 0.02, cy - u * 0.39, u * 0.32, u * 0.09)
                if itype == 'ang_bend_90_door':
                    _draw_door_cap(cx + u * 0.16, cy + u * 0.18, u * 0.11)

            elif itype in ('ang_tee_90', 'ang_tee_90_door'):
                # 90-degree Tee (horizontal main + top vertical branch)
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx, cy - u * 0.02, cx, cy + u * 0.24))
                painter.drawRoundedRect(QRectF(cx - u * 0.44, cy - u * 0.02, u * 0.88, u * 0.26), 3.0, 3.0)
                painter.setBrush(_swr_grad(cx - u * 0.13, cy, cx + u * 0.13, cy))
                painter.drawRoundedRect(QRectF(cx - u * 0.13, cy - u * 0.36, u * 0.26, u * 0.38), 3.0, 3.0)
                _draw_collar(cx - u * 0.48, cy - u * 0.06, u * 0.09, u * 0.34)
                _draw_collar(cx + u * 0.39, cy - u * 0.06, u * 0.09, u * 0.34)
                _draw_collar(cx - u * 0.17, cy - u * 0.40, u * 0.34, u * 0.09)
                if itype == 'ang_tee_90_door':
                    _draw_door_cap(cx, cy + u * 0.11, u * 0.10)

            elif itype in ('ang_cross_tee', 'ang_cross_tee_door'):
                # 4-way Cross Tee
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx, cy - u * 0.13, cx, cy + u * 0.13))
                painter.drawRoundedRect(QRectF(cx - u * 0.44, cy - u * 0.13, u * 0.88, u * 0.26), 3.0, 3.0)
                painter.setBrush(_swr_grad(cx - u * 0.13, cy, cx + u * 0.13, cy))
                painter.drawRoundedRect(QRectF(cx - u * 0.13, cy - u * 0.38, u * 0.26, u * 0.76), 3.0, 3.0)
                _draw_collar(cx - u * 0.48, cy - u * 0.17, u * 0.09, u * 0.34)
                _draw_collar(cx + u * 0.39, cy - u * 0.17, u * 0.09, u * 0.34)
                _draw_collar(cx - u * 0.17, cy - u * 0.42, u * 0.34, u * 0.09)
                _draw_collar(cx - u * 0.17, cy + u * 0.33, u * 0.34, u * 0.09)
                if itype == 'ang_cross_tee_door':
                    _draw_door_cap(cx, cy, u * 0.11)

            elif itype in ('ang_wye_45', 'ang_wye_45_door'):
                # 45-degree Y-branch (Wye)
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx, cy, cx, cy + u * 0.24))
                painter.drawRoundedRect(QRectF(cx - u * 0.44, cy, u * 0.88, u * 0.24), 3.0, 3.0)
                wye_p = QPainterPath()
                wye_p.moveTo(cx - u * 0.12, cy + u * 0.04)
                wye_p.lineTo(cx + u * 0.18, cy - u * 0.30)
                wye_p.lineTo(cx + u * 0.34, cy - u * 0.16)
                wye_p.lineTo(cx + u * 0.08, cy + u * 0.12)
                wye_p.closeSubpath()
                painter.setBrush(_swr_grad(cx - u * 0.1, cy - u * 0.3, cx + u * 0.3, cy + u * 0.1))
                painter.drawPath(wye_p)
                _draw_collar(cx - u * 0.48, cy - u * 0.04, u * 0.09, u * 0.32)
                _draw_collar(cx + u * 0.39, cy - u * 0.04, u * 0.09, u * 0.32)
                painter.save()
                painter.translate(cx + u * 0.28, cy - u * 0.25)
                painter.rotate(-45.0)
                _draw_collar(-u * 0.045, -u * 0.14, u * 0.09, u * 0.28)
                painter.restore()
                if itype == 'ang_wye_45_door':
                    _draw_door_cap(cx - u * 0.02, cy + u * 0.11, u * 0.10)

            elif itype == 'ang_pipe_cowl':
                # Aerated Terminal Ventilation Cowl
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx - u * 0.14, cy, cx + u * 0.14, cy))
                painter.drawRoundedRect(QRectF(cx - u * 0.14, cy - u * 0.06, u * 0.28, u * 0.44), 3.0, 3.0)
                _draw_collar(cx - u * 0.18, cy + u * 0.32, u * 0.36, u * 0.09)
                # Louvered cage
                painter.setBrush(QBrush(QColor(100, 116, 139)))
                painter.drawRoundedRect(QRectF(cx - u * 0.22, cy - u * 0.24, u * 0.44, u * 0.20), 3.0, 3.0)
                painter.setPen(QPen(QColor(30, 41, 59), 1.6))
                for lx in (-0.12, 0.0, 0.12):
                    painter.drawLine(QPointF(cx + u * lx, cy - u * 0.20), QPointF(cx + u * lx, cy - u * 0.08))
                # Domed cowl cap
                cap = QPainterPath()
                cap.moveTo(cx - u * 0.32, cy - u * 0.22)
                cap.quadTo(cx, cy - u * 0.46, cx + u * 0.32, cy - u * 0.22)
                cap.closeSubpath()
                painter.setPen(body_pen)
                painter.setBrush(collar_brush)
                painter.drawPath(cap)

            elif itype == 'ang_nahani_trap':
                # Nahani Floor Gully Water-Seal Trap with top strainer grate
                trap_p = QPainterPath()
                trap_p.moveTo(cx - u * 0.30, cy - u * 0.26)
                trap_p.lineTo(cx + u * 0.10, cy - u * 0.26)
                trap_p.lineTo(cx + u * 0.10, cy - u * 0.02)
                trap_p.lineTo(cx + u * 0.38, cy - u * 0.02)
                trap_p.lineTo(cx + u * 0.38, cy + u * 0.20)
                trap_p.lineTo(cx + u * 0.06, cy + u * 0.20)
                trap_p.quadTo(cx - u * 0.08, cy + u * 0.36, cx - u * 0.26, cy + u * 0.20)
                trap_p.quadTo(cx - u * 0.32, cy + u * 0.08, cx - u * 0.30, cy - u * 0.26)
                trap_p.closeSubpath()
                painter.setPen(body_pen)
                painter.setBrush(_swr_grad(cx - u * 0.3, cy - u * 0.2, cx + u * 0.3, cy + u * 0.3))
                painter.drawPath(trap_p)
                # Top strainer grate
                painter.setBrush(QBrush(QColor(203, 213, 225)))
                painter.drawRoundedRect(QRectF(cx - u * 0.34, cy - u * 0.34, u * 0.48, u * 0.10), 2.5, 2.5)
                painter.setPen(QPen(QColor(51, 65, 85), 1.4))
                for gx in (-0.24, -0.14, -0.04, 0.06):
                    painter.drawLine(QPointF(cx + u * gx, cy - u * 0.32), QPointF(cx + u * gx, cy - u * 0.26))
                _draw_collar(cx + u * 0.34, cy - u * 0.06, u * 0.09, u * 0.30)

            elif itype == 'ang_pipe_clip':
                # Structural Saddle Pipe Clamp / Clip
                clip_pen = QPen(QColor(71, 85, 105), u * 0.11, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
                painter.setPen(clip_pen)
                painter.setBrush(Qt.NoBrush)
                painter.drawArc(QRectF(cx - u * 0.24, cy - u * 0.26, u * 0.48, u * 0.48), 0, 180 * 16)
                painter.drawLine(QPointF(cx - u * 0.42, cy - u * 0.02), QPointF(cx - u * 0.24, cy - u * 0.02))
                painter.drawLine(QPointF(cx + u * 0.24, cy - u * 0.02), QPointF(cx + u * 0.42, cy - u * 0.02))
                # Inner pipe cross-section hint
                painter.setPen(QPen(QColor(148, 163, 184), 1.4, Qt.DashLine))
                painter.setBrush(QBrush(QColor(226, 232, 240, 120)))
                painter.drawEllipse(QPointF(cx, cy + u * 0.02), u * 0.16, u * 0.16)
                # Mounting bolts on ears
                painter.setPen(QPen(QColor(30, 41, 59), 1.2))
                painter.setBrush(QBrush(QColor(234, 88, 12)))
                painter.drawEllipse(QPointF(cx - u * 0.34, cy - u * 0.02), u * 0.045, u * 0.045)
                painter.drawEllipse(QPointF(cx + u * 0.34, cy - u * 0.02), u * 0.045, u * 0.045)
        # // VEDANT CHANGE angle_fitting_feature_icons END | 27-11-2026 10:23

        # VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 render vector icons for 5 Pipe Support & Stand assets
        elif itype in ('sup_saddle_open', 'sup_saddle_ubolt', 'sup_full_clamp', 'sup_roller_stand', 'sup_fixed_stanchion'):
            cx, cy = w * 0.50, h * 0.52
            u = min(w, h) * 0.78
            steel_pen = QPen(QColor(51, 65, 85), 1.6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            steel_grad = QLinearGradient(cx - u * 0.25, cy, cx + u * 0.25, cy)
            steel_grad.setColorAt(0.0, QColor(148, 163, 184))
            steel_grad.setColorAt(0.5, QColor(226, 232, 240))
            steel_grad.setColorAt(1.0, QColor(100, 116, 139))

            # Common base plate + anchor bolts at bottom
            painter.setPen(steel_pen)
            painter.setBrush(QBrush(QColor(100, 116, 139)))
            painter.drawRoundedRect(QRectF(cx - u * 0.28, cy + u * 0.30, u * 0.56, u * 0.08), 2.0, 2.0)
            painter.setBrush(QBrush(QColor(51, 65, 85)))
            painter.drawRect(QRectF(cx - u * 0.22, cy + u * 0.26, u * 0.05, u * 0.04))
            painter.drawRect(QRectF(cx + u * 0.17, cy + u * 0.26, u * 0.05, u * 0.04))

            if itype == 'sup_fixed_stanchion':
                # Solid welded vertical stanchion pipe + base gussets
                painter.setPen(steel_pen)
                painter.setBrush(QBrush(steel_grad))
                painter.drawRect(QRectF(cx - u * 0.07, cy - u * 0.02, u * 0.14, u * 0.32))
                painter.setBrush(QBrush(QColor(148, 163, 184)))
                gus_l = QPainterPath()
                gus_l.moveTo(cx - u * 0.07, cy + u * 0.30)
                gus_l.lineTo(cx - u * 0.17, cy + u * 0.30)
                gus_l.lineTo(cx - u * 0.07, cy + u * 0.18)
                gus_l.closeSubpath()
                painter.drawPath(gus_l)
                gus_r = QPainterPath()
                gus_r.moveTo(cx + u * 0.07, cy + u * 0.30)
                gus_r.lineTo(cx + u * 0.17, cy + u * 0.30)
                gus_r.lineTo(cx + u * 0.07, cy + u * 0.18)
                gus_r.closeSubpath()
                painter.drawPath(gus_r)
            else:
                # Outer guide sleeve + threaded center column + hex adjusting nut
                painter.setPen(steel_pen)
                painter.setBrush(QBrush(steel_grad))
                painter.drawRect(QRectF(cx - u * 0.08, cy + u * 0.12, u * 0.16, u * 0.18))
                painter.setBrush(QBrush(QColor(203, 213, 225)))
                painter.drawRect(QRectF(cx - u * 0.045, cy - u * 0.03, u * 0.09, u * 0.15))
                painter.setPen(QPen(QColor(71, 85, 105), 1.1))
                for ty in (0.01, 0.04, 0.07, 0.10):
                    painter.drawLine(QPointF(cx - u * 0.045, cy + u * ty), QPointF(cx + u * 0.045, cy + u * ty))
                # Adjusting hex nut collar
                painter.setPen(steel_pen)
                painter.setBrush(QBrush(QColor(234, 88, 12)))
                painter.drawRoundedRect(QRectF(cx - u * 0.10, cy + u * 0.09, u * 0.20, u * 0.06), 1.5, 1.5)

            if itype in ('sup_saddle_open', 'sup_saddle_ubolt', 'sup_fixed_stanchion'):
                # U-shaped curved cradle + black rubber liner
                cradle_pen = QPen(QColor(71, 85, 105), u * 0.075, Qt.SolidLine, Qt.RoundCap)
                painter.setPen(cradle_pen)
                painter.setBrush(Qt.NoBrush)
                painter.drawArc(QRectF(cx - u * 0.22, cy - u * 0.36, u * 0.44, u * 0.40), 205 * 16, 130 * 16)
                # Black rubber liner inside cradle
                painter.setPen(QPen(QColor(24, 24, 27), u * 0.04, Qt.SolidLine, Qt.RoundCap))
                painter.drawArc(QRectF(cx - u * 0.19, cy - u * 0.33, u * 0.38, u * 0.34), 208 * 16, 124 * 16)
                if itype == 'sup_saddle_ubolt':
                    # Over-pipe U-bolt / top strap + side nuts
                    painter.setPen(QPen(QColor(234, 88, 12), u * 0.045, Qt.SolidLine, Qt.RoundCap))
                    painter.drawArc(QRectF(cx - u * 0.21, cy - u * 0.36, u * 0.42, u * 0.40), 0, 180 * 16)
                    painter.setPen(QPen(QColor(30, 41, 59), 1.2))
                    painter.setBrush(QBrush(QColor(71, 85, 105)))
                    painter.drawRect(QRectF(cx - u * 0.26, cy - u * 0.18, u * 0.09, u * 0.05))
                    painter.drawRect(QRectF(cx + u * 0.17, cy - u * 0.18, u * 0.09, u * 0.05))
            elif itype == 'sup_full_clamp':
                # Full-circle 2-piece bolted ring clamp
                painter.setPen(QPen(QColor(51, 65, 85), u * 0.07))
                painter.setBrush(QBrush(QColor(226, 232, 240, 120)))
                painter.drawEllipse(QPointF(cx, cy - u * 0.18), u * 0.19, u * 0.19)
                painter.setPen(QPen(QColor(24, 24, 27), u * 0.028))
                painter.setBrush(Qt.NoBrush)
                painter.drawEllipse(QPointF(cx, cy - u * 0.18), u * 0.155, u * 0.155)
                # Side bolted clamp ears
                painter.setPen(steel_pen)
                painter.setBrush(QBrush(QColor(234, 88, 12)))
                painter.drawRect(QRectF(cx - u * 0.28, cy - u * 0.21, u * 0.09, u * 0.06))
                painter.drawRect(QRectF(cx + u * 0.19, cy - u * 0.21, u * 0.09, u * 0.06))
            elif itype == 'sup_roller_stand':
                # Cross yoke beam + two angled cast-iron rollers
                painter.setPen(steel_pen)
                painter.setBrush(QBrush(QColor(100, 116, 139)))
                painter.drawRoundedRect(QRectF(cx - u * 0.26, cy - u * 0.06, u * 0.52, u * 0.07), 2.0, 2.0)
                painter.setBrush(QBrush(QColor(39, 39, 42)))
                painter.save()
                painter.translate(cx - u * 0.13, cy - u * 0.14)
                painter.rotate(-28)
                painter.drawRoundedRect(QRectF(-u * 0.11, -u * 0.06, u * 0.22, u * 0.12), 3.0, 3.0)
                painter.restore()
                painter.save()
                painter.translate(cx + u * 0.13, cy - u * 0.14)
                painter.rotate(28)
                painter.drawRoundedRect(QRectF(-u * 0.11, -u * 0.06, u * 0.22, u * 0.12), 3.0, 3.0)
                painter.restore()
        # // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05

        painter.end()


# ===== VEDANT CHANGE drainage_asset_oop_class START | 27-10-2026 =====
# First-class OOP class representing infrastructure/drainage components for future direct application integration
class DrainageAsset:
    """First-class OOP Object representing an asset in 3D Bharat.
    Equipped with engineering connection metadata for future direct placement in 3D road/drainage networks."""
    def __init__(self, id, name, category, domain="Road", group="Drainage", icon_type="pipe_np3",
                 standard="", dimensions="", material="", hydraulic="", application="",
                 earth_cover="", bedding="", connection_type="inline", num_ways=2,
                 turn_angles=None, pipe_dia_min_mm=300, pipe_dia_max_mm=1800,
                 is_active=True, **kwargs):
        self.id = id
        self.name = name
        self.category = category
        self.domain = domain
        self.group = group
        self.icon_type = icon_type
        self.standard = standard
        self.dimensions = dimensions
        self.material = material
        self.hydraulic = hydraulic
        self.application = application
        self.earth_cover = earth_cover
        self.bedding = bedding
        self.connection_type = connection_type
        self.num_ways = int(num_ways)
        self.turn_angles = turn_angles or ([0, 180] if num_ways == 2 else [0])
        self.pipe_dia_min_mm = int(pipe_dia_min_mm)
        self.pipe_dia_max_mm = int(pipe_dia_max_mm)
        self.is_active = is_active
        self.metadata = kwargs

    def __getitem__(self, key):
        if hasattr(self, key):
            return getattr(self, key)
        if key in self.metadata:
            return self.metadata[key]
        raise KeyError(key)

    def get(self, key, default=None):
        if hasattr(self, key):
            val = getattr(self, key)
            if val is not None:
                return val
        return self.metadata.get(key, default)

    def __contains__(self, key):
        return hasattr(self, key) or (key in self.metadata)

    def keys(self):
        base_keys = ['id', 'name', 'category', 'domain', 'group', 'icon_type', 'standard',
                     'dimensions', 'material', 'hydraulic', 'application', 'earth_cover',
                     'bedding', 'connection_type', 'num_ways', 'turn_angles',
                     'pipe_dia_min_mm', 'pipe_dia_max_mm', 'is_active']
        return list(dict.fromkeys(base_keys + list(self.metadata.keys())))

    def to_dict(self):
        d = {
            "id": self.id,
            "name": self.name,
            "category": self.category,
            "domain": self.domain,
            "group": self.group,
            "icon_type": self.icon_type,
            "standard": self.standard,
            "dimensions": self.dimensions,
            "material": self.material,
            "hydraulic": self.hydraulic,
            "application": self.application,
            "earth_cover": self.earth_cover,
            "bedding": self.bedding,
            "connection_type": self.connection_type,
            "num_ways": self.num_ways,
            "turn_angles": self.turn_angles,
            "pipe_dia_min_mm": self.pipe_dia_min_mm,
            "pipe_dia_max_mm": self.pipe_dia_max_mm,
            "is_active": self.is_active,
        }
        d.update(self.metadata)
        return d

    def __repr__(self):
        return f"<DrainageAsset {self.id}: {self.name} ({self.num_ways}-Way {self.connection_type})>"
# ===== VEDANT CHANGE drainage_asset_oop_class END | 27-10-2026 =====


# ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 15:55 default drainage json templates and generator =====
import datetime
import time

# VEDANT CHANGE fix_half_drainage_and_full_specification START | 11-11-2026 17:55 support start_km and full civil calculation specifications
def get_default_drainage_system_json(
    asset_id: str = "SYS-DR-001",
    from_ch: float = 0.0,
    to_ch: float = 100.0,
    pipelayer_name: str = "pipelayer1",
    pipeline_folder: str = "",
    side: str = "Right",
    mode: str = "side_of_road",
    lane: str = None,
    dia_mm: float = 1200.0,
    thick_mm: float = 125.0,
    seg_len_m: float = 3.5,
    material_str: str = "Reinforced Concrete (RCC - IS 458)",
    start_km: int = None,
    end_km: int = None
) -> dict:
    """
    Constructs a complete standard default drainage or pipeline system JSON matching
    3D Bharat IRC & MoRTH specifications.
    """
    total_len = max(1.0, float(to_ch - from_ch))
    # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement START | 23-11-2026 11:28 support urban mode in default json =====
    ref_mode = str(mode or "side_of_road").lower()
    if ref_mode == "urban":
        ref_side = "Center"
    else:
        ref_side = str(side or "Right").capitalize()
    # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement END | 23-11-2026 11:28 =====
    pos_key = f"{pipelayer_name}_{ref_mode}_{ref_side.lower()}"
    ts_now = datetime.datetime.now().isoformat()
    uid = f"drainage_{int(time.time())}"

    # Calculate exact km and chainage to prevent half drainage form issue
    f_km = int(start_km if start_km is not None else (from_ch // 1000))
    f_ch = float(from_ch % 1000 if start_km is not None and from_ch >= 1000 else from_ch)
    t_km = int(end_km if end_km is not None else (to_ch // 1000))
    t_ch = float(to_ch % 1000 if end_km is not None and to_ch >= 1000 else to_ch)

    # ===== VEDANT CHANGE pipeline_network_pure_pipe_and_manhole_height_fix START | 16-11-2026 12:21 enforce pipe only on pipeline network and disable manholes/mouths =====
    is_embankment = ("embankment" in str(asset_id).lower() or asset_id == "SYS-DR-002")
    is_pure_pipeline = str(asset_id).startswith("SYS-PIP-") or ("pipeline" in str(material_str).lower() and "drainage" not in str(material_str).lower())
    # ===== VEDANT CHANGE pipeline_network_pure_pipe_and_manhole_height_fix END | 16-11-2026 12:21 =====

    # Resolve pipe material specifics
    mat = material_str
    if asset_id == "SYS-PIP-002" or "steel" in str(asset_id).lower():
        mat = "Carbon Steel Heavy-Duty"
        thick_mm = max(12.0, float(thick_mm)) if thick_mm == 125.0 else float(thick_mm)
        seg_len_m = 6.0 if seg_len_m == 3.5 else float(seg_len_m)
    elif asset_id == "SYS-PIP-003" or "hdpe" in str(asset_id).lower():
        mat = "HDPE Corrugated DWC"
        thick_mm = max(25.0, float(thick_mm)) if thick_mm == 125.0 else float(thick_mm)
        seg_len_m = 6.0 if seg_len_m == 3.5 else float(seg_len_m)
    elif asset_id == "SYS-PIP-004" or "upvc" in str(asset_id).lower() or "pvc" in str(asset_id).lower():
        mat = "uPVC Smooth Bore"
        thick_mm = max(18.0, float(thick_mm)) if thick_mm == 125.0 else float(thick_mm)
        seg_len_m = 6.0 if seg_len_m == 3.5 else float(seg_len_m)
    elif asset_id == "SYS-PIP-005" or "cmp" in str(asset_id).lower():
        mat = "Corrugated Metal Pipe (CMP)"
        thick_mm = max(3.5, float(thick_mm)) if thick_mm == 125.0 else float(thick_mm)
        seg_len_m = 3.5

    out_dia_mm = float(dia_mm + 2.0 * thick_mm)
    hd_m = 1.80
    bd_m = round(max(1.8, (out_dia_mm / 1000.0) + 0.6), 2)
    tb_m = 0.15
    hc_m = round(max(0.20, hd_m - (out_dia_mm / 1000.0) - tb_m), 2)

    # ===== VEDANT CHANGE pipeline_network_pure_pipe_and_manhole_height_fix START | 16-11-2026 12:21 enforce pipe only on pipeline network and disable manholes/mouths =====
    d_sys_type = "embankment_drainage" if is_embankment else ("pipeline_network" if is_pure_pipeline else "closed_drainage")
    d_type = "Pipeline Network" if is_pure_pipeline else "Stormwater Drainage"
    a_name = "Embankment Drainage Network" if is_embankment else (f"{mat} Pipeline Network" if is_pure_pipeline else f"{mat} Drainage Culvert Network")

    data = {
        "asset_type": "pipeline" if is_pure_pipeline else "drainage_culvert",
        "asset_name": a_name,
        "asset_id": uid,
        "source_asset_id": str(asset_id),
        "drainage_system_type": d_sys_type,
        "drainage_type": d_type,
        "pipeline_domain": "urban" if ref_mode == "urban" else "highway",
        "selected_pipeline_layer": pipelayer_name,
        "pipeline_layer_folder": pipeline_folder,
        "created_at": ts_now,
        "alignment": {
            "from_km": f_km,
            "from_chainage_m": f_ch,
            "to_km": t_km,
            "to_chainage_m": t_ch,
            "total_length_m": total_len,
            "longitudinal_slope_pct": 1.0
        },
        "road_reference": {
            "reference_mode": ref_mode,
            "reference_lane": lane,
            "reference_side": ref_side
        },
        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe START | 16-11-2026 16:30 enable all components for drainage culverts and strictly pipe only for pipeline =====
        "excavation": {
            "enabled": False if is_pure_pipeline else True,
            "excavation_depth_m": hd_m,
            "excavation_width_m": bd_m,
            "depth_from_road_m": hd_m,
            "base_width_m": bd_m,
            "earth_cover_height_m": hc_m,
            "bedding_thickness_m": tb_m,
            "excavation_type": "Trench Excavation (Open Cut / Sloped Batter)",
            "side_slope_ratio": 1.0,
            "trench_side_slope_ratio": 1.0,
            "trench_box_clearance_m": 0.20,
            "trench_box_plate_thickness_mm": 100.0,
            "channel_side_slope_z": 1.5,
            "channel_berm_width_m": 0.5,
            "longitudinal_slope_pct": 1.0,
            "slope_start_chainage": f"{int(from_ch//1000)}+{int(from_ch%1000):03d}",
            "slope_direction": "Down Gradient (Falling)"
        },
        "pcc_bedding": {
            "enabled": False if is_pure_pipeline else True,
            "bedding_thickness_m": tb_m,
            "bedding_width_m": bd_m,
            "concrete_mix": "M15 Plain Cement Concrete (PCC)"
        },
        "pipe": {
            "enabled": True,
            "material": mat,
            "internal_diameter_mm": float(dia_mm),
            "wall_thickness_mm": float(thick_mm),
            "outer_diameter_mm": out_dia_mm,
            "segment_length_m": float(seg_len_m),
            "total_joint_units": max(1, int(total_len / seg_len_m)),
            "longitudinal_slope_pct": 1.0,
            "safe_load_kn_m": 65.0,
            "safe_load_tons_m": 6.6,
            "breaking_load_kn_m": 97.5,
            "breaking_load_tons_m": 9.9,
            "clear_distance_between_manholes_m": 28.0,
            "full_pipes_per_span": max(1, int(28.0 / seg_len_m)),
            "flush_cut_pipe_length_m": 2.0
        },
        "manhole": {
            "enabled": False if (is_embankment or is_pure_pipeline) else True,
            "interval_m": 30.0,
            "chamber_length_m": 2.0,
            "chamber_width_m": 2.0,
            "sump_depth_m": 0.2,
            "wall_thickness_mm": 230.0,
            "cover_class": "Class D400 (40 Tonne Heavy Duty - Road Carriageway)"
        },
        "water_mouths": {
            "enabled": False if (is_embankment or is_pure_pipeline) else True,
            "interval_m": 10.0,
            "grate_length_mm": 500.0,
            "grate_width_mm": 350.0,
            "chute_dia_mm": 150.0,
            "open_ratio_pct": 60.0,
            "allowable_gutter_depth_mm": 40.0
        },
        "rebar_cage": {
            "enabled": False if is_pure_pipeline else True,
            "main_bar_dia_mm": 12.0,
            "spacing_mm": 150.0,
            "distribution_bar_dia_mm": 10.0,
            "distribution_spacing_mm": 200.0,
            "bottom_bar_dia_mm": 12.0,
            "bottom_spacing_mm": 150.0,
            "clear_cover_mm": 40.0,
            "steel_grade": "Fe500D TMT Rebar (IS 1786)",
            "double_mesh": False
        },
        "concrete_filling": {
            "enabled": False if is_pure_pipeline else True,
            "concrete_grade": "M25 Structural Concrete Drainage (IRC 112:2011 min)",
            "backfill_height": "Full Trench Depth Backfill",
            "encasement_required": True,
            "encasement_thickness_mm": 150.0,
            "encasement_grade": "M20 Grade Structural Concrete Cradle"
        },
        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe END | 16-11-2026 16:30 =====
        "top_cover": {
            "enabled": False,
            "cover_type": "Precast RCC Concrete Cover Slab (Solid Removable)",
            "cover_thickness_mm": 100.0,
            "cover_width_m": 0.8,
            "main_bar_dia_mm": 10.0,
            "spacing_mm": 150.0,
            "clear_cover_mm": 30.0,
            "steel_grade": "Fe500D TMT Bar (IS 1786)"
        },
        "bed_slope_profile": {
            "enabled": True,
            "slope_percent": 1.0,
            "reference_type": "Start Chainage",
            "reference_chainage": f"{int(from_ch//1000)}+{int(from_ch%1000):03d}",
            "slope_direction": "Down Gradient (Falling)"
        },
        "storm_hydrology": {
            "rainfall_avg_intensity_mm_hr": 50.0,
            "rainfall_peak_intensity_mm_hr": 80.0,
            "runoff_coefficient": 0.85,
            "catchment_width_m": 20.0,
            "catchment_area_ha": round(total_len * 20.0 / 10000.0, 2),
            "normal_runoff_discharge_m3_s": 0.524,
            "peak_runoff_discharge_m3_s": 0.838,
            "pipe_discharge_capacity_m3_s": 3.379,
            "flow_velocity_m_s": 2.99,
            "capacity_safety_factor": 4.03
        },
        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe START | 16-11-2026 16:30 synchronize components_enabled and selected_components =====
        "components_enabled": {
            "excavation": False if is_pure_pipeline else True,
            "bedding": False if is_pure_pipeline else True,
            "pcc_concrete": False if is_pure_pipeline else True,
            "pcc_bedding": False if is_pure_pipeline else True,
            "pipe": True,
            "pipe_wanted": True,
            "pipeline": True,
            "manhole": False if is_pure_pipeline else not is_embankment,
            "manholes": False if is_pure_pipeline else not is_embankment,
            "rebar_cage": False if is_pure_pipeline else True,
            "rcc_excavation": False if is_pure_pipeline else True,
            "concrete_filling": False if is_pure_pipeline else True,
            "concrete_encasement": False if is_pure_pipeline else True,
            "top_cover": False,
            "top_rcc_cover": False,
            "drainage_cover": False,
            "inlets": False if is_pure_pipeline else True,
            "water_mouths": False if is_pure_pipeline else True,
            "embankment": is_embankment,
            "embankment_network": is_embankment,
            "catch_pit": is_embankment
        },
        "selected_components": {
            "excavation": False if is_pure_pipeline else True,
            "bedding": False if is_pure_pipeline else True,
            "pcc_concrete": False if is_pure_pipeline else True,
            "pcc_bedding": False if is_pure_pipeline else True,
            "pipe": True,
            "pipe_wanted": True,
            "pipeline": True,
            "manhole": False if is_pure_pipeline else not is_embankment,
            "manholes": False if is_pure_pipeline else not is_embankment,
            "rebar_cage": False if is_pure_pipeline else True,
            "rcc_excavation": False if is_pure_pipeline else True,
            "concrete_filling": False if is_pure_pipeline else True,
            "concrete_encasement": False if is_pure_pipeline else True,
            "top_cover": False,
            "top_rcc_cover": False,
            "drainage_cover": False,
            "inlets": False if is_pure_pipeline else True,
            "water_mouths": False if is_pure_pipeline else True,
            "embankment": is_embankment,
            "embankment_network": is_embankment,
            "catch_pit": is_embankment
        },
        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe END | 16-11-2026 16:30 =====
        "reference_mode": ref_mode,
        "reference_lane": lane,
        "reference_side": ref_side,
        "placement_position": pos_key,
        "_previous_pos_key": pos_key,
        "from_km": f_km,
        "from_chainage": f_ch,
        "to_km": t_km,
        "to_chainage": t_ch,
        "total_length": total_len,
        "calc_boq": {
            "from_km": float(f_km),
            "from_chainage": float(f_ch),
            "to_km": float(t_km),
            "to_chainage": float(t_ch),
            "total_length": total_len,
            "pipe_joint_units": max(1, int(round(total_len / seg_len_m))),
            "drainage_caps": max(1, int(round(total_len / 30.0))),
            "inflow_pipes_count": max(1, int(round(total_len / 10.0))),
            "segment_length": float(seg_len_m),
            "cap_distance": 30.0,
            "inflow_pipe_distance": 10.0
        },
        "calc_trench": {
            "reference_mode": ref_mode,
            "reference_type": ref_mode,
            "reference_side": ref_side,
            "reference_lane": lane,
            "drain_slope_percent": 1.0,
            "drain_slope_ratio": 0.01,
            "earth_cover_height_m": hc_m,
            "earth_cover_height_mm": hc_m * 1000.0,
            "bedding_thickness_mm": tb_m * 1000.0,
            "pipe_outer_diameter_bc_mm": out_dia_mm,
            "workspace_allowance_x_mm": 600.0,
            "trench_width_bd_mm": bd_m * 1000.0,
            "trench_depth_hd_mm": hd_m * 1000.0,
            "trench_excavation_vol_m3": round(bd_m * hd_m * total_len, 2),
            "encasement_required": True,
            "encasement_width_mm": out_dia_mm + 300.0,
            "encasement_height_mm": hd_m * 1000.0
        },
        "calc_structural": {
            "material": mat,
            "diameter_mm": float(dia_mm),
            "thickness_mm": float(thick_mm),
            "normal_storm_runoff_m3_s": 0.524,
            "peak_storm_runoff_m3_s": 0.838,
            "pipe_discharge_capacity_m3_s": 3.379,
            "flow_velocity_m_s": 2.99
        },
        "material": mat,
        "diameter_mm": float(dia_mm),
        "thickness_mm": float(thick_mm),
        "pipe_diameter_mm": float(dia_mm),
        "pipe_thickness_mm": float(thick_mm),
        "pipe_outer_diameter_bc_mm": out_dia_mm,
        "hydraulic_capacity_m3_s": 3.379,
        "normal_storm_runoff_m3_s": 0.524,
        "peak_storm_runoff_m3_s": 0.838,
        "flow_velocity_m_s": 2.99,
        "storm_velocity_m_s": 0.74,
        "safe_tebs_kn_m": 65.0,
        "safe_tebs_tons_m": 6.6,
        "ult_fail_kn_m": 97.5,
        "ult_fail_tons_m": 9.9,
        "excavation_details": {
            "enabled": True,
            "excavation_depth_m": hd_m,
            "excavation_width_m": bd_m,
            "depth_from_road_m": hd_m,
            "base_width_m": bd_m,
            "earth_cover_height_m": hc_m,
            "bedding_thickness_m": tb_m,
            "excavation_type": "Trench Excavation (Open Cut / Sloped Batter)",
            "side_slope_ratio": 1.0,
            "trench_side_slope_ratio": 1.0,
            "channel_side_slope_z": 1.5,
            "channel_berm_width_m": 0.5,
            "longitudinal_slope_pct": 1.0
        },
        "removed_components": [],
        "edited_components": []
    }
# VEDANT CHANGE fix_half_drainage_and_full_specification END | 11-11-2026 17:55

    if is_embankment:
        data["embankment_drain_network"] = {
            "enabled": True,
            "catch_pit": {
                "enabled": True,
                "inside_length_m": 0.8,
                "inside_width_m": 0.8,
                "wall_thickness_mm": 200.0,
                "sump_depth_m": 0.3
            },
            "chute_drain": {
                "enabled": True,
                "base_width_m": 0.6,
                "depth_m": 0.4,
                "spacing_m": 20.0,
                "lining_thickness_mm": 100.0
            },
            "toe_drain": {
                "enabled": True,
                "base_width_m": 0.8,
                "depth_m": 0.6,
                "lining_thickness_mm": 100.0,
                "pipeline": {
                    "enabled": True,
                    "pipe_diameter_mm": float(dia_mm) if dia_mm <= 600.0 else 450.0,
                    "pipe_thickness_mm": float(thick_mm) if thick_mm <= 60.0 else 50.0,
                    "pipe_segment_length_m": float(seg_len_m) if seg_len_m <= 3.0 else 2.5,
                    "pipe_material": "Perforated RCC Sub-Drain"
                }
            }
        }

    return data
# ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 15:55 =====


DRAINAGE_ASSETS_DATA = [
    # ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 16:15 system assets definitions =====
    {
        "id": "SYS-DR-001",
        "name": "Normal Drainage Culvert System (RCC Pipe + Manhole + Bedding + Trench)",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_drainage_network",
        "standard": "IRC:SP:13 / MoRTH Section 2900",
        "dimensions": "Dia: 1200 mm | Wall: 125 mm | MH Spacing: 30 m",
        "material": "Reinforced Concrete (RCC - IS 458)",
        "hydraulic": "Capacity: 3.38 m³/s | Velocity: 2.99 m/s",
        "application": "Roadside Stormwater Drainage & Cross Drainage Network",
        "earth_cover": "1.0 m Earth Cover (Compacted Granular Soil)",
        "bedding": "150 mm M15 Plain Cement Concrete (Cradle Bedding)",
        "connection_type": "network",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 1200.0,
        "pipe_thick_mm": 125.0,
        "pipe_length_m": 3.5,
    },
    {
        "id": "SYS-DR-002",
        "name": "Embankment Drainage Network (Shoulder + Chutes + Stilling Basins + Toe Drain)",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_embankment_drain",
        "standard": "IRC:SP:42 / MoRTH Section 309",
        "dimensions": "Toe Dia: 450 mm | Chute Spacing: 20 m | Shoulder: 0.8x0.4 m",
        "material": "Precast Concrete & Perforated Sub-Drain",
        "hydraulic": "Velocity Dissipation via Stilling Basin Baffles",
        "application": "High Embankment Slope Protection & Subsurface Groundwater Drainage",
        "earth_cover": "Variable Embankment Slope Height (1V:2H)",
        "bedding": "Geotextile Wrapped Filter Bedding Envelope",
        "connection_type": "network",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 450.0,
        "pipe_thick_mm": 50.0,
        "pipe_length_m": 2.5,
    },
    {
        "id": "SYS-PIP-001",
        "name": "Reinforced Concrete Spun Pipe Line (RCC - IS 458)",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_pipe_rcc",
        "standard": "IS 458 / IRC:SP:13 / MoRTH 2900",
        "dimensions": "Dia: 1200 mm | Wall: 125 mm | Seg: 3.5 m",
        "material": "Reinforced Concrete (RCC - IS 458)",
        "hydraulic": "Manning n: 0.013 | High Gravity Flow Discharge",
        "application": "Heavy-duty Highway Longitudinal Stormwater Carrier Pipeline",
        "earth_cover": "1.0 m Minimum Highway Cover",
        "bedding": "150 mm M15 Cradle Bedding",
        "connection_type": "pipeline",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 1200.0,
        "pipe_thick_mm": 125.0,
        "pipe_length_m": 3.5,
    },
    {
        "id": "SYS-PIP-002",
        "name": "Carbon Steel / Iron Pipeline Network",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_pipe_steel",
        "standard": "IS 3589 / API 5L / MoRTH Section 2900",
        "dimensions": "Dia: 1200 mm | Wall: 12 mm | Seg: 6.0 m",
        "material": "Carbon Steel Heavy-Duty",
        "hydraulic": "Manning n: 0.011 | High Pressure & Deep Cover Capacity",
        "application": "High-Pressure Utility Crossing & Deep Embankment Culvert Pipeline",
        "earth_cover": "Deep Cover & Heavy Live Load IRC Class 70R",
        "bedding": "Compacted Granular / PCC Bedding",
        "connection_type": "pipeline",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 1200.0,
        "pipe_thick_mm": 12.0,
        "pipe_length_m": 6.0,
    },
    {
        "id": "SYS-PIP-003",
        "name": "HDPE Corrugated DWC Pipeline Network",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_pipe_hdpe",
        "standard": "IS 16098 (Part 2) / IRC:SP:13",
        "dimensions": "Dia: 1200 mm | Wall: 25 mm | Seg: 6.0 m",
        "material": "HDPE Corrugated DWC",
        "hydraulic": "Manning n: 0.010 | Extremely Low Friction Smooth Bore",
        "application": "Non-Pressure Stormwater Drainage & Corrosive Soil Runoff",
        "earth_cover": "0.8 m to 3.0 m Flexible Pavement Cover",
        "bedding": "150 mm Well-Graded Granular Bedding",
        "connection_type": "pipeline",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 1200.0,
        "pipe_thick_mm": 25.0,
        "pipe_length_m": 6.0,
    },
    {
        "id": "SYS-PIP-004",
        "name": "uPVC Smooth Bore Pipeline Network",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_pipe_upvc",
        "standard": "IS 4985 / IS 15328",
        "dimensions": "Dia: 600 mm | Wall: 18 mm | Seg: 6.0 m",
        "material": "uPVC Smooth Bore",
        "hydraulic": "Manning n: 0.009 | Maximum Self-Cleansing Velocity",
        "application": "Urban Road Kerb Drain Collector & Storm Sewer Network",
        "earth_cover": "0.9 m Cover with Push-fit Ring Seals",
        "bedding": "100 mm Sand / Pea Gravel Bedding",
        "connection_type": "pipeline",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 600.0,
        "pipe_thick_mm": 18.0,
        "pipe_length_m": 6.0,
    },
    {
        "id": "SYS-PIP-005",
        "name": "Corrugated Metal Pipe (CMP) Pipeline Network",
        "category": "Drainage Systems & Pipelines",
        "domain": "Road",
        "group": "Drainage",
        "icon_type": "sys_pipe_cmp",
        "standard": "AASHTO M36 / IRC:SP:13",
        "dimensions": "Dia: 1200 mm | Wall: 3.5 mm | Seg: 3.5 m",
        "material": "Corrugated Metal Pipe (CMP)",
        "hydraulic": "Manning n: 0.024 | Energy Dissipating Roughness",
        "application": "Hill Roads, High Fills & Cross Drainage Culverts",
        "earth_cover": "1.0 m to 15.0 m Deep Embankment Fill",
        "bedding": "Shaped Granular Foundation Bedding",
        "connection_type": "pipeline",
        "num_ways": 2,
        "is_system_asset": True,
        "default_chainage_from": 0.0,
        "default_chainage_to": 100.0,
        "pipe_dia_mm": 1200.0,
        "pipe_thick_mm": 3.5,
        "pipe_length_m": 3.5,
    },
    # ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 16:15 =====
    # ===== VEDANT CHANGE five_pipe_types_in_assets_library START | 06-10-2026 =====
    # Add all 5 civil drainage pipe types to Assets Library matching Pipe Drainage Configurator
    # VEDANT CHANGE move_pipes_to_utility START | 09-12-2026 10:00 move drainage pipes from Pipes & Conduits to Sewer & Waste Pipes under Utility group
    {
        "id": "DR-PIP-001",
        "name": "RCC Reinforced Concrete Spun Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "pipe_np3",
        "standard": "IRC:SP:42-2014 / IS 458:2021",
        "dimensions": "Dia 1000-1200mm • Length 2.5m • Wall 85-100mm",
        "material": "Precast RCC M35-M40 / Fe500 Reinforcement Cage",
        "hydraulic": "Full Bore Q = 1.34 - 2.18 m³/s • Vel = 1.71 - 1.93 m/s (Slope 1:150)",
        "application": "Standard cross-drainage, median collector and roadside storm culvert",
        "earth_cover": "0.6m to 6.0m Safe Embankment Depth under Highway Carriageway",
        "bedding": "Type 'A' Concrete Cradle or Type 'B' First Class Bedding"
    },
    {
        "id": "DR-PIP-002",
        "name": "Carbon Steel Heavy-Duty Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        #"lod": "LOD 400",
        "icon_type": "pipe_steel",
        "standard": "ASTM A106 Grade B / IS 3589 / IRC:SP:13",
        "dimensions": "Dia 800-1200mm • Length 6.0m • Wall 12-16mm",
        "material": "Seamless / Welded Carbon Steel with Anti-Corrosion Bituminous Coating",
        "hydraulic": "Manning's n = 0.012 • High-Pressure / High-Velocity Safe Conveyance",
        "application": "Trenchless jacking crossings, deep high-fill highway embankments & pressure culverts",
        "earth_cover": "Up to 12.0m Deep Fill with Superior Ring Tensile & Burst Strength",
        "bedding": "Compacted Granular Cradle Bedding with Cathodic Protective Encasement"
    },
    {
        "id": "DR-PIP-003",
        "name": "HDPE Corrugated Subsurface Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "pipe_hdpe",
        "standard": "IS 16098 (Part 2) / IRC:SP:42 Clause 6.8",
        "dimensions": "Dia 600-1000mm • Length 6.0m • Ring Stiffness SN8 / SN10",
        "material": "High-Density Polyethylene Double-Wall Corrugated (DWC / PE100)",
        "hydraulic": "Manning's n = 0.009 • Ultra-Smooth Low Friction Interior Bore",
        "application": "Subsurface drainage, median drainage and chemical-resistant storm run-off",
        "earth_cover": "0.5m to 4.0m Trench Fill with Geotextile Envelope Wrap",
        "bedding": "100-150mm Well-Graded Granular Cushion Bedding"
    },
    {
        "id": "DR-PIP-004",
        "name": "uPVC Smooth Bore Drainage Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        #"lod": "LOD 300",
        "icon_type": "pipe_upvc",
        "standard": "IS 15328 / IS 4985 / IRC:SP:42",
        "dimensions": "Dia 315-630mm • Length 6.0m • Ring Stiffness SN4 / SN8",
        "material": "Unplasticized Polyvinyl Chloride with Rubber Ring Joint (Elasto-Seal)",
        "hydraulic": "Manning's n = 0.010 • High Chemical & Biological Slime Resistance",
        "application": "Longitudinal footpath collector, road surface curb outlet & chute connection",
        "earth_cover": "0.6m to 3.5m Cover Depth in Standard Trench",
        "bedding": "100mm Uniform Sand Bedding with Compacted Side Haunching"
    },
    {
        "id": "DR-PIP-005",
        "name": "Corrugated Metal Pipe (CMP)",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "pipe_cmp",
        "standard": "IRC:SP:13 / IS 9039 / AASHTO M36",
        "dimensions": "Dia 900-1800mm • Pitch 68mm × 13mm • Wall Thickness 2.5-4.0mm",
        "material": "Hot-Dip Galvanized Structural Corrugated Steel / Aluminized Type 2",
        "hydraulic": "Manning's n = 0.024 • Turbulence-Assisted Energy Dissipating Flow",
        "application": "Hill road culverts, rapid construction cross-drainage & flexible embankment conduits",
        "earth_cover": "0.6m to 9.0m Flexible Ring Compression Soil Arch Fill",
        "bedding": "Shaped Granular Soil Cradle Bedding with 95% Modified Proctor Compaction"
    },
    # VEDANT CHANGE move_pipes_to_utility END | 09-12-2026 10:00
    # ===== VEDANT CHANGE add_outflow_pipe_asset START | 28-10-2026 =====
    # Add Outflow Culvert Discharge Pipe to Sewer & Waste Pipes under Utility group
    # VEDANT CHANGE move_pipes_to_utility START | 09-12-2026 10:00 move drainage pipes from Pipes & Conduits to Sewer & Waste Pipes under Utility group
    # {
    #     "id": "DR-PIP-006",
    #     "name": "Outflow Discharge Culvert Pipe",
    #     "category": "Sewer & Waste Pipes",
    #     "group": "Utility",
    #     "domain": "Road",
    #     "icon_type": "pipe_outflow",
    #     "standard": "IRC:SP:13-2004 / IRC:SP:42-2014 / MoRTH Section 2900",
    #     "dimensions": "Dia 900-1600mm • Length 4.0-6.0m • Wall 100-140mm • End Bevel 1:2",
    #     "material": "High-Grade Precast RCC M40 with End Flared Collar & Scour-Resistant Lining",
    #     "hydraulic": "Terminal energy-dissipating discharge • Full bore & free-surface supercritical flow",
    #     "application": "Terminal discharge culvert conveying storm runoff safely out of embankment into outfall channel",
    #     "earth_cover": "Daylighted outlet at embankment toe or road margin ditch terminus",
    #     "bedding": "Type 'A' Reinforced Concrete Cradle Bedding with Anti-Scour Cut-off Wall"
    # },
    # VEDANT CHANGE move_pipes_to_utility END | 09-12-2026 10:00
    # ===== VEDANT CHANGE add_outflow_pipe_asset END | 28-10-2026 =====
    # VEDANT CHANGE utility_pipes_assets_and_simple_nav START | 08-12-2026 16:00 add Water, Gas, Optical Fiber & Sewer pipes with simple names
    {
        "id": "WAT-PIP-001",
        "name": "Ductile Iron Water Main Pipe (DI K9)",
        "category": "Water Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_water_blue",
        "standard": "IS 8329:2000 (Class K9 / K7)",
        "dimensions": "Dia 150-1200mm • Length 5.5-6.0m • Cement Mortar Lined",
        "material": "Centrifugally Cast Ductile Iron with Zinc & Bitumen Coating",
        "hydraulic": "High-Pressure Drinking Water Supply • Hazen-Williams C = 140",
        "application": "Main city drinking water supply line along or under road",
        "earth_cover": "0.9m to 3.0m Underground Trench Cover",
        "bedding": "100-150mm Compacted Sand or Granular Bedding"
    },
    {
        "id": "WAT-PIP-002",
        "name": "HDPE Water Supply Pipe (PE100)",
        "category": "Water Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_water_hdpe",
        "standard": "IS 4984:2016 (PE100 PN10 / PN16)",
        "dimensions": "Dia 63-630mm • Length 6.0-12.0m • Butt/Electrofusion Joint",
        "material": "High-Density Polyethylene PE100 (Black with Blue Stripes)",
        "hydraulic": "Leak-Proof Fused Joints • Smooth Interior (n = 0.009)",
        "application": "Flexible roadside water distribution & house service branches",
        "earth_cover": "0.8m to 2.5m Sand-Cushioned Trench Cover",
        "bedding": "100mm Fine Sand Cushion (Stone-Free)"
    },
    {
        "id": "WAT-PIP-003",
        "name": "uPVC Pressure Water Pipe",
        "category": "Water Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_water_upvc",
        "standard": "IS 4985:2021 (Class 3 / Class 4)",
        "dimensions": "Dia 90-400mm • Length 6.0m • Solvent / Rubber Ring Joint",
        "material": "Unplasticized PVC (Rust-Free Rigid Drinking Water Grade)",
        "hydraulic": "Low Friction Loss • Non-Corrosive Clean Water Flow",
        "application": "Local street water distribution & low-to-medium pressure mains",
        "earth_cover": "0.8m to 2.0m Cover Under Footpath or Shoulder",
        "bedding": "100mm Uniform Sand Bedding"
    },
    {
        "id": "WAT-PIP-004",
        "name": "Mild Steel (MS) Water Main Pipe",
        "category": "Water Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_water_ms",
        "standard": "IS 3589:2001 / AWWA C200",
        "dimensions": "Dia 500-2000mm • Length 6.0-12.0m • Welded Joints",
        "material": "Epoxy / Cement-Mortar Lined Welded Mild Steel",
        "hydraulic": "Very High Flow & Surge Pressure Capacity",
        "application": "Bulk raw water transmission & highway/bridge water crossings",
        "earth_cover": "1.0m to 6.0m Deep Fill or Above-Ground Saddle Support",
        "bedding": "Concrete Saddle Supports or Granular Cradle"
    },
    {
        "id": "GAS-PIP-001",
        "name": "MDPE Yellow City Gas Pipe (PNG)",
        "category": "Gas Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_gas_yellow",
        "standard": "IS 14885:2001 / PNGRB CGD",
        "dimensions": "Dia 32-250mm • Length 6.0m / Coils • Electrofusion Joint",
        "material": "Medium-Density Polyethylene PE80/PE100 (Safety Yellow)",
        "hydraulic": "Low/Medium Pressure Piped Natural Gas (up to 4 Bar)",
        "application": "City Gas Distribution (PNG) along residential & commercial roads",
        "earth_cover": "1.0m Minimum Depth with Yellow Gas Warning Tape Above",
        "bedding": "100mm Sieved Sand Surround (Zero Sharp Stones)"
    },
    {
        "id": "GAS-PIP-002",
        "name": "PE100 High-Pressure Gas Pipe",
        "category": "Gas Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_gas_pe100",
        "standard": "IS 14885 (PE100 SDR 11) / ISO 4437",
        "dimensions": "Dia 110-400mm • Length 6.0-12.0m • Thick Wall SDR 11",
        "material": "PE100 Gas-Grade Polyethylene (Black with Yellow Stripes)",
        "hydraulic": "High Safety Margin Gas Distribution (up to 10 Bar)",
        "application": "Arterial city gas feeder lines & CNG station supply links",
        "earth_cover": "1.2m Cover with Warning Tile & Marker Posts",
        "bedding": "150mm Fine Sand Cushion Bedding"
    },
    {
        "id": "GAS-PIP-003",
        "name": "Carbon Steel Gas Transmission Pipe",
        "category": "Gas Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_gas_steel",
        "standard": "API 5L Grade B / X52 • ASME B31.8",
        "dimensions": "Dia 200-900mm • Length 6.0-12.0m • Butt-Welded",
        "material": "3-Layer Polyethylene (3LPE) Coated Carbon Steel",
        "hydraulic": "High-Pressure Main Gas Trunk Line (19 - 90 Bar)",
        "application": "Cross-country & highway corridor natural gas trunk pipelines",
        "earth_cover": "1.2m - 1.5m Deep Cover with Cathodic Protection",
        "bedding": "Soft Sand Padding with Concrete Warning Slabs"
    },
    {
        "id": "OFC-PIP-001",
        "name": "PLB HDPE Optical Fiber Duct Pipe",
        "category": "Optical Fiber & Telecom Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_ofc_orange",
        "standard": "TEC GR/TX/CDS-008 / IS 4984",
        "dimensions": "Dia 40/33mm or 50/42mm • Coils/6.0m • Silicone Lined",
        "material": "Permanently Lubricated (PLB) HDPE Duct (Telecom Orange)",
        "hydraulic": "Low-Friction Inner Core for High-Speed Fiber Cable Blowing",
        "application": "Underground internet, 5G & telecom optical fiber cable (OFC) lines",
        "earth_cover": "1.2m - 1.65m Standard Telecom Trench with Warning Tape",
        "bedding": "Soft Soil / Sand Cushion Free of Rocks"
    },
    {
        "id": "OFC-PIP-002",
        "name": "DWC Telecom Cable Protection Pipe",
        "category": "Optical Fiber & Telecom Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_ofc_dwc",
        "standard": "IS 16098 (Part 2) / TEC Telecom",
        "dimensions": "Dia 75-160mm • Length 6.0m • Push-Fit Coupler",
        "material": "Double-Wall Corrugated (DWC) HDPE Outer / Smooth Inner",
        "hydraulic": "High Crush Resistance Under Heavy Road Traffic Crossings",
        "application": "Road-crossing sleeve duct protecting optical fiber & power cables",
        "earth_cover": "0.8m - 1.5m Under Carriageway or Shoulder",
        "bedding": "100mm Granular Sand Bedding"
    },
    {
        "id": "OFC-PIP-003",
        "name": "Multi-Duct Microduct Bundle (OFC)",
        "category": "Optical Fiber & Telecom Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_ofc_microduct",
        "standard": "TEC / ITU-T L.109 Microduct",
        "dimensions": "7-Way / 4-Way Bundle (14/10mm Microducts) • Outer Sheath",
        "material": "Color-Coded HDPE Microducts in Outer Protective Jacket",
        "hydraulic": "Allows Multiple Independent Fiber Cables in One Trench",
        "application": "Smart highway, CCTV, traffic signal & multi-ISP fiber corridors",
        "earth_cover": "0.6m - 1.2m Footpath or Median Trench",
        "bedding": "Fine Sand Bedding with Route Markers"
    },
    {
        "id": "OFC-PIP-004",
        "name": "uPVC Telecom & Streetlight Conduit",
        "category": "Optical Fiber & Telecom Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_ofc_conduit",
        "standard": "IS 9537 (Part 3) / IS 4985",
        "dimensions": "Dia 50-110mm • Length 3.0-6.0m • Rigid Conduit",
        "material": "Flame-Retardant Rigid uPVC Conduit",
        "hydraulic": "Smooth Pull-Through Bore for Cables & Earthing Wires",
        "application": "Street light pole wiring, traffic signal cables & roadside OFC",
        "earth_cover": "0.5m - 0.9m Under Footpath / Kerb",
        "bedding": "Sand Cushion or Concrete Encasement at Road Crossings"
    },
    {
        "id": "DR-PIP-007",
        "name": "Vitrified Clay / Stoneware Sewer Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_sewer_brown",
        "standard": "IS 651:2007 (Salt-Glazed Stoneware)",
        "dimensions": "Dia 150-600mm • Length 1.2-1.5m • Spigot & Socket",
        "material": "Glazed Vitrified Clay (Acid & Sewage Corrosion Proof)",
        "hydraulic": "Manning's n = 0.012 • Smooth Glazed Anti-Slime Bore",
        "application": "Underground municipal sewage & corrosive wastewater lines",
        "earth_cover": "0.9m - 4.0m Trench with Concrete Haunching",
        "bedding": "Type 'B' Granular or Concrete Cradle Bedding"
    },
    {
        "id": "DR-PIP-008",
        "name": "Perforated Sub-Soil Drain Pipe",
        "category": "Sewer & Waste Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_perforated_drain",
        "standard": "IRC:SP:42 Clause 6.8 / MoRTH Cl. 309",
        "dimensions": "Dia 150-300mm • Length 6.0m • Slotted Permeable Wall",
        "material": "Perforated HDPE / uPVC Wrapped in Geotextile Filter",
        "hydraulic": "Collects Groundwater & Seepage Below Road Subgrade",
        "application": "Roadside French drain & hill-road groundwater lowering",
        "earth_cover": "0.6m - 2.0m Gravel-Filled Filter Trench",
        "bedding": "Crushed Aggregate Filter Bed with Geotextile Wrap"
    },
    # VEDANT CHANGE stormwater_drainage_pipes_utility START | 09-12-2026 12:00 add Stormwater / Drainage Pipes category under Utility for pipeline_type Stormwater / Drainage
    {
        "id": "SW-PIP-001",
        "name": "RCC Stormwater Spun Pipe (NP3/NP4)",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_np3",
        "standard": "IS 458:2021 / IRC:SP:42-2014 (Class NP3 / NP4)",
        "dimensions": "Dia 300-2000mm • Length 2.5m • Wall 50-150mm",
        "material": "Precast RCC M30-M40 with Fe500 Cage, Spigot & Socket Joint",
        "hydraulic": "Manning's n = 0.013 • High Flow Capacity for Storm Runoff",
        "application": "Main highway stormwater carrier, cross-drainage culverts, median collector",
        "earth_cover": "0.6m to 6.0m under Carriageway / Shoulder",
        "bedding": "Type 'A' Concrete Cradle or Type 'B' Granular Bedding"
    },
    {
        "id": "SW-PIP-002",
        "name": "HDPE Double-Wall Corrugated Storm Pipe (DWC)",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_hdpe",
        "standard": "IS 16098 Part 2 / IRC:SP:42 (SN8 / SN10 / SN16)",
        "dimensions": "Dia 200-1200mm • Length 6.0m • Ring Stiffness SN8-SN16",
        "material": "PE100 HDPE Double-Wall Corrugated (Outer Black, Inner Smooth Blue)",
        "hydraulic": "Manning's n = 0.009 • Ultra-Smooth Bore for High Velocity Flow",
        "application": "Roadside longitudinal storm drain, median drainage, culvert replacement",
        "earth_cover": "0.5m to 4.0m Trench with Geotextile Wrap",
        "bedding": "100-150mm Well-Graded Granular Cushion Bedding"
    },
    {
        "id": "SW-PIP-003",
        "name": "uPVC Smooth Bore Stormwater Pipe",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_upvc",
        "standard": "IS 15328:2016 / IS 4985:2021 (SN4 / SN8)",
        "dimensions": "Dia 160-630mm • Length 6.0m • Rubber Ring Joint (Elasto-Seal)",
        "material": "Unplasticized PVC Rigid Pipe (Grey/Orange for Stormwater)",
        "hydraulic": "Manning's n = 0.010 • Chemical Resistant • Slime-Free Bore",
        "application": "Urban road stormwater network, footpath collector, curb outlet connection",
        "earth_cover": "0.6m to 3.5m Standard Trench Depth",
        "bedding": "100mm Uniform Sand Bedding with Compacted Side Haunching"
    },
    {
        "id": "SW-PIP-004",
        "name": "Corrugated Metal Pipe (CMP) for Stormwater",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_cmp",
        "standard": "IRC:SP:13 / IS 9039 / AASHTO M36 (Galvanized / Aluminized Type 2)",
        "dimensions": "Dia 600-3000mm • Pitch 68×13mm / 125×25mm • Wall 2.5-6.0mm",
        "material": "Hot-Dip Galvanized Steel / Aluminized Type 2 Corrugated Sheets",
        "hydraulic": "Manning's n = 0.024 • Energy Dissipating Corrugated Interior",
        "application": "Hill road cross-drainage, rapid install culverts, flexible embankment conduits",
        "earth_cover": "0.6m to 9.0m Flexible Ring Compression Fill",
        "bedding": "Shaped Granular Soil Cradle 95% Modified Proctor Compaction"
    },
    {
        "id": "SW-PIP-005",
        "name": "PP Twin-Wall Structured Wall Storm Pipe",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_hdpe",
        "standard": "DIN 16961 / EN 13476 (SN8 / SN16) • Polypropylene Twin-Wall",
        "dimensions": "Dia 300-1200mm • Length 6.0m • High Ring Stiffness SN16",
        "material": "Polypropylene (PP) Structured Wall with Smooth Inner Surface",
        "hydraulic": "Manning's n = 0.008 • High Temperature & Chemical Resistance",
        "application": "High-performance highway storm drainage, aggressive soil conditions",
        "earth_cover": "0.5m to 5.0m with Select Granular Surround",
        "bedding": "150mm Angular Granular Bedding with Geotextile Separation"
    },
    {
        "id": "SW-PIP-006",
        "name": "GRP / FRP Jacking Stormwater Pipe",
        "category": "Stormwater / Drainage Pipes",
        "group": "Utility",
        "domain": "Road",
        "icon_type": "pipe_steel",
        "standard": "AWWA C950 / ISO 10467 • Glass/Fiber Reinforced Polymer",
        "dimensions": "Dia 600-3000mm • Length 3-12m • Filament Wound / Centrifugal Cast",
        "material": "Glass Fiber Reinforced Polyester / Vinyl Ester Resin Matrix",
        "hydraulic": "Manning's n = 0.009 • Zero Corrosion • High Jacking Load Capacity",
        "application": "Trenchless road/rail crossing storm culverts, deep embankment carriers",
        "earth_cover": "2.0m to 20.0m Deep Cover with Jacking Frame Support",
        "bedding": "Lean Concrete Encasement or Cellular Concrete Fill"
    },
    # VEDANT CHANGE stormwater_drainage_pipes_utility END | 09-12-2026 12:00
    # // VEDANT CHANGE utility_pipes_assets_and_simple_nav END | 08-12-2026 16:00
    # ===== VEDANT CHANGE five_pipe_types_in_assets_library END | 06-10-2026 =====
    {
        "id": "DR-MNH-001",
        "name": "Precast Inspection Manhole",
        "category": "Manholes & Chambers",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "manhole_std",
        "standard": "IRC:SP:42-2014 / IRC:SP:13",
        "dimensions": "Internal: 1.2m × 1.2m • Depth: 2.0m • Wall: 150mm",
        "material": "Precast RCC M30 + Ductile Iron Cover (Class D400)",
        "hydraulic": "Smooth Invert Channel Benching with 0.05m Gradient Drop",
        "application": "Intermediate inspection chamber spaced at 30m intervals along pipeline",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
    {
        "id": "DR-MNH-002",
        "name": "Deep Drop Junction Manhole",
        "category": "Manholes & Chambers",
        "domain": "Road",
        #"lod": "LOD 400",
        "icon_type": "manhole_drop",
        "standard": "IRC:SP:42-2014 / IRC:SP:13",
        "dimensions": "Internal: 1.5m × 1.5m • Depth: 3.5m • Wall: 200mm",
        "material": "Cast In-situ RCC M35 + Stainless Steel Safety Ladder",
        "hydraulic": "Backdrop Pipe System for Inflow Drops Exceeding 0.6m",
        "application": "Junction nodes accommodating steep grade transitions and pipe drops",
        "earth_cover": "Flush with Formation Ground with Heavy-Duty Frame",
        "bedding": "200mm RCC Raft Slab over 100mm Lean Concrete"
    },
    # ===== VEDANT CHANGE 2way_3way_4way_junction_manholes START | 27-10-2026 =====
    # Add 2-Way (90° Turn), 3-Way (Tee), and 4-Way (Cross) junction manholes for turning and branching drainage networks
    {
        "id": "DR-MNH-003",
        "name": "2-Way Turn Manhole (90° Corner Bend Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_2way",
        "connection_type": "2way_bend",
        "num_ways": 2,
        "turn_angles": [0, 90],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1400,
        "standard": "IRC:SP:42-2014 Clause 6.7 / IS 4111 (Part 1)",
        "dimensions": "Internal: 1.4m × 1.4m • Depth: 2.2m • Wall: 175mm • Turn Angle: 90°",
        "material": "Precast RCC M35 with Curved Invert Flow Benching + Ductile Iron Cover (Class D400)",
        "hydraulic": "Smooth curved invert benching with minimum R = 1.5D to eliminate hydraulic head loss",
        "application": "Turns the drainage line 90° around road corners, curve transitions, and roadside alignment bends",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
    {
        "id": "DR-MNH-004",
        "name": "3-Way Junction Manhole (Tee / Lateral Collector)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_3way",
        "connection_type": "3way_tee",
        "num_ways": 3,
        "turn_angles": [0, 90, 180],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1600,
        "standard": "IRC:SP:42-2014 / IRC:SP:50-2013 / IS 4111",
        "dimensions": "Internal: 1.5m × 1.5m • Depth: 2.5m • Wall: 200mm • Ports: 3-Way Tee",
        "material": "Precast RCC M35 with Dual Invert Channel Benching & Hydraulic Energy Deflector",
        "hydraulic": "Merges lateral branch inflow smoothly into longitudinal collector main with 0.10m bench fall",
        "application": "T-junction chamber merging lateral road surface runoff, chute drains, or catch basins into main pipe",
        "earth_cover": "Flush with Road Verge / Paved Footpath",
        "bedding": "200mm PCC M20 Foundation Slab over 100mm Sand Cushion"
    },
    {
        "id": "DR-MNH-005",
        "name": "4-Way Cross Junction Manhole (Intersection Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_4way",
        "connection_type": "4way_cross",
        "num_ways": 4,
        "turn_angles": [0, 90, 180, 270],
        "pipe_dia_min_mm": 450,
        "pipe_dia_max_mm": 1800,
        "standard": "IRC:SP:13 / IRC:SP:42-2014 / IS 4111",
        "dimensions": "Internal: 1.8m × 1.8m • Depth: 3.0m • Wall: 225mm • Ports: 4-Way Cross",
        "material": "Heavy Precast / Cast In-situ RCC M40 with Silt Sump & Multi-Port Benching",
        "hydraulic": "Central vortex dissipation sump with cross-connecting channel benching",
        "application": "Road intersection crossroad node interconnecting dual longitudinal mains with transverse crossing culverts",
        "earth_cover": "Heavy-Duty Highway Traffic Grade (Class D400 / E600 frame)",
        "bedding": "250mm RCC M25 Raft Slab with Anti-Flotation Key"
    },
    # ===== VEDANT CHANGE add_cylindrical_manhole_asset START | 28-10-2026 =====
    # Add Precast Cylindrical Manhole (Circular Inspection Chamber) to Manholes & Chambers
    {
        "id": "DR-MNH-006",
        "name": "Precast Cylindrical Manhole (Circular Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_cylindrical",
        "connection_type": "inline",
        "num_ways": 2,
        "turn_angles": [0, 180],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1400,
        "standard": "IRC:SP:42-2014 Clause 6.7 / IS 4111 (Part 1) / BS EN 1917",
        "dimensions": "Internal Dia: 1200-1500mm • Depth: 2.0-4.5m • Wall: 150mm",
        "material": "Precast Circular RCC M35 Stacked Rings with Spigot Joints + Ductile Iron Cover (Class D400)",
        "hydraulic": "Precast monolithic circular base with smooth semicircular invert benching channel",
        "application": "Circular deep inspection and access chamber resisting uniform radial hoop soil pressure",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
    {
        "id": "DR-MNH-007",
        "name": "2-way Cylindrical Manhole (90° turn Circular Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_cylindrical_2way",
        "connection_type": "2way_bend",
        "num_ways": 2,
        "turn_angles": [0, 90],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1400,
        "standard": "IRC:SP:42-2014 Clause 6.7 / IS 4111 (Part 1) / BS EN 1917",
        "dimensions": "Internal Dia: 1200-1500mm • Depth: 2.0-4.5m • Wall: 150mm • Turn Angle: 90°",
        "material": "Precast Circular RCC M35 Stacked Rings with Spigot Joints + Ductile Iron Cover (Class D400)",
        "hydraulic": "Precast monolithic circular base with curved 90° invert benching channel to eliminate head loss",
        "application": "Turns circular drainage pipeline flow 90° around road corners and curve alignment transitions",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
      {
        "id": "DR-MNH-008",
        "name": "3-way Cylindrical Manhole (Circular Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_cylindrical_3way",
        "connection_type": "3way_tee",
        "num_ways": 3,
        "turn_angles": [0, 90, 180],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1400,
        "standard": "IRC:SP:42-2014 Clause 6.7 / IS 4111 (Part 1) / BS EN 1917",
        "dimensions": "Internal Dia: 1200-1500mm • Depth: 2.0-4.5m • Wall: 150mm",
        "material": "Precast Circular RCC M35 Stacked Rings with Spigot Joints + Ductile Iron Cover (Class D400)",
        "hydraulic": "Precast monolithic circular base with 3-way confluent benching channels",
        "application": "3-way circular junction chamber merging lateral road runoff into main circular pipeline",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
    {
        "id": "DR-MNH-009",
        "name": "4-way Cylindrical Manhole (Circular Chamber)",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "icon_type": "manhole_cylindrical_4way",
        "connection_type": "4way_cross",
        "num_ways": 4,
        "turn_angles": [0, 90, 180, 270],
        "pipe_dia_min_mm": 300,
        "pipe_dia_max_mm": 1400,
        "standard": "IRC:SP:42-2014 Clause 6.7 / IS 4111 (Part 1) / BS EN 1917",
        "dimensions": "Internal Dia: 1200-1500mm • Depth: 2.0-4.5m • Wall: 150mm",
        "material": "Precast Circular RCC M35 Stacked Rings with Spigot Joints + Ductile Iron Cover (Class D400)",
        "hydraulic": "Precast monolithic circular base with 4-way cross radial benching channels",
        "application": "4-way crossroad circular junction hub interconnecting perpendicular drainage lines",
        "earth_cover": "Flush with Highway Shoulder / Footpath Level",
        "bedding": "150mm PCC M15 Base Slab with Foundation Key"
    },
    # ===== VEDANT CHANGE add_cylindrical_manhole_asset END | 28-10-2026 =====
    # ===== VEDANT CHANGE 2way_3way_4way_junction_manholes END | 27-10-2026 =====
    {
        "id": "DR-MTH-001",
        "name": "Curb Opening Inlet (Water Mouth)",
        "category": "Surface Inlets & Mouths",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "mouth_curb",
        "standard": "IRC:SP:50-2013 / IRC:SP:42",
        "dimensions": "Opening: 1.0m Width × 0.15m Throat Height",
        "material": "Precast M30 Curb Transition Block with Catch Basin",
        "hydraulic": "Peak Intake: 0.045 m³/s per mouth • Continuous Grade Capacity",
        "application": "Road surface stormwater collection spaced at 15m along outer kerbs",
        "earth_cover": "Integrated directly into Highway Kerb and Channel Profile",
        "bedding": "Monolithic with Kerb Concrete Foundation"
    },
    {
        "id": "DR-MTH-002",
        "name": "Grated Stormwater Catch Basin",
        "category": "Surface Inlets & Mouths",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "mouth_grate",
        "standard": "IRC:SP:50-2013 / IS 1726",
        "dimensions": "Grate: 0.6m × 0.45m • Sump Depth: 0.8m",
        "material": "Heavy Duty Ductile Iron Grating (Class D400) + RCC Sump",
        "hydraulic": "Peak Intake: 0.060 m³/s • High Efficiency in Road Sag Curves",
        "application": "Direct gutter depression drainage in pavement sag and parking bays",
        "earth_cover": "Flush with Asphalt Pavement Surface",
        "bedding": "PCC M15 Sump Base with Sand Trap"
    },
    {
        "id": "DR-MTH-003",
        "name": "Combination Curb & Grate Inlet",
        "category": "Surface Inlets & Mouths",
        "domain": "Road",
        #"lod": "LOD 400",
        "icon_type": "mouth_combo",
        "standard": "IRC:SP:50-2013 Urban Road Drainage",
        "dimensions": "1.2m Curb Opening + 0.6m × 0.4m Grate Apron",
        "material": "Cast Iron Bicycle-Safe Grate + Reinforced Kerb Hood",
        "hydraulic": "Peak Intake: 0.085 m³/s • Dual Action Prevention of Debris Clogging",
        "application": "High-volume surface runoff locations and urban expressway verges",
        "earth_cover": "Pavement Surface & Kerb Line Alignment",
        "bedding": "PCC M20 Encasement with Connection Spigot to Pipeline"
    },
    {
        "id": "DR-CHT-001",
        "name": "Embankment Chute Drain",
        "category": "Chutes & Outfalls",
        "domain": "Road",
        #"lod": "LOD 300",
        "icon_type": "chute_drain",
        "standard": "IRC:SP:42-2014 Clause 5.3",
        "dimensions": "0.4m Bottom Width × 0.3m Depth • Side Slope 1:1",
        "material": "Precast Concrete Cascading Pavers M25 / In-situ PCC",
        "hydraulic": "High-Velocity Supercritical Conveyance down Embankment Slope",
        "application": "Discharging carriageway runoff down high embankment fill without slope erosion",
        "earth_cover": "Embedded on Side Slope Surface (1:2 to 1:1.5)",
        "bedding": "100mm Sand-Gravel Cushion Bed with Cut-off Walls"
    },
    {
        "id": "DR-OUTF-001",
        "name": "Outfall Headwall & Dissipator Apron",
        "category": "Chutes & Outfalls",
        "domain": "Road",
        #"lod": "LOD 350",
        "icon_type": "outfall_apron",
        "standard": "IRC:SP:13 / IRC:SP:42 Clause 7.2",
        "dimensions": "Headwall: 2.2m Width × 1.8m Height • Apron: 3.0m Length",
        "material": "Reinforced Concrete M30 + Stone Pitching Rip-rap Apron",
        "hydraulic": "Hydraulic Jump Energy Dissipation into Natural Stream",
        "application": "Pipe terminal outfall preventing scouring and embankment undermining",
        "earth_cover": "Open Riverbank / Natural Channel Interface",
        "bedding": "Deep Cut-off Toe Wall and Geotextile Anti-Scour Filter"
    },
    {
        "id": "DR-BED-001",
        "name": "Concrete Cradle Bedding (Type A)",
        "category": "Beddings & Foundations",
        "domain": "Road",
        #"lod": "LOD 300",
        "icon_type": "bedding_cradle",
        "standard": "IRC:SP:42-2014 Clause 6.4 (Table 6.1)",
        "dimensions": "120° Arc Cradle • Min Thickness Under Barrel: 150mm",
        "material": "Plain Cement Concrete M15 / M20",
        "hydraulic": "Stabilizes Trench Alignment and Eliminates Uneven Settlement",
        "application": "Poor subgrade soil conditions, low bearing capacity, and high earth cover",
        "earth_cover": "Continuous Longitudinal Foundation under Pipe Joints",
        "bedding": "Cast Monolithic on Well-compacted Subgrade Foundation"
    },
    {
        "id": "DR-BED-002",
        "name": "First Class Granular Bedding (Type B)",
        "category": "Beddings & Foundations",
        "domain": "Road",
       # "lod": "LOD 300",
        "icon_type": "bedding_granular",
        "standard": "IRC:SP:42-2014 Clause 6.4 (Table 6.1)",
        "dimensions": "90° Bedding Angle • 100mm Granular Cushion Depth",
        "material": "Well-graded Crushed Stone (10mm to 20mm) or Coarse Sand",
        "hydraulic": "Provides Free Drainage and Uniform Cushioning for Spun Pipes",
        "application": "Standard firm trench bottoms with high soil bearing capacity (>150 kPa)",
        "earth_cover": "Compacted in 150mm Layers to 95% Proctor Density",
        "bedding": "Graded Aggregate Foundation"
    },
    # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
    # Add Road infrastructure assets grouped under Road domain
    {
        "id": "RD-POL-001",
        "name": "Octagonal Street Light Pole (9m/12m)",
        "category": "Street Light Poles",
        "group": "Road",
        "domain": "Road",
        "icon_type": "pole_light",
        "standard": "IRC:SP:73 / IS 2713 / IS 875",
        "dimensions": "Height 9.0m - 12.0m • Dia 70-130mm • Base Plate 300x300mm",
        "material": "Hot-Dip Galvanized High Tensile Steel (Fe410 / Fe510)",
        "hydraulic": "Single/Double Bracket Outreach 1.5m • 120W-250W LED Luminaire",
        "application": "Carriageway illumination, junction lighting & highway median spacing",
        "earth_cover": "1.5m - 2.0m RCC Foundation Pedestal M25 Grade",
        "bedding": "Cast-in-situ RCC M25 Foundation with 4x M24 Anchor Bolts"
    },
    {
        "id": "RD-WAL-001",
        "name": "Precast Concrete Crash Barrier / Side Wall",
        "category": "Side Walls & Barriers",
        "group": "Road",
        "domain": "Road",
        "icon_type": "barrier_wall",
        "standard": "IRC:5-2015 / IRC:SP:84 / MoRTH Section 800",
        "dimensions": "Height 0.9m - 1.2m • Base Width 450mm • Segment 2.0m",
        "material": "High Grade Concrete M40 • Fe500 Reinforcement Cage",
        "hydraulic": "High Containment Level (H2 / H3) Impact Absorption",
        "application": "Shoulder edge containment, bridge approach & steep embankment protection",
        "earth_cover": "Directly seated on PQC/DLC or compact subgrade",
        "bedding": "Continuous 150mm PCC M15 Leveling Bedding"
    },
    {
        "id": "RD-FTP-001",
        "name": "Pedestrian Footpath with Kerb Stone",
        "category": "Footpaths & Walkways",
        "group": "Road",
        "domain": "Road",
        "icon_type": "footpath_paver",
        "standard": "IRC:103-2012 (Guidelines for Pedestrian Facilities)",
        "dimensions": "Width 1.8m - 2.5m • Kerb Height 150mm • Thickness 80mm",
        "material": "M30 Interlocking Concrete Pavers with Precast Concrete Kerbs",
        "hydraulic": "Cross slope 2.0% towards carriageway drainage gutter",
        "application": "Segregated urban pedestrian walkways and non-motorized lane paths",
        "earth_cover": "Surface level sidewalk alongside roadway formation",
        "bedding": "50mm Sand Cushion Bedding over 150mm Compacted GSB Sub-base"
    },
    {
        "id": "RD-DIV-001",
        "name": "New Jersey Concrete Median Divider",
        "category": "Median Dividers",
        "group": "Road",
        "domain": "Road",
        "icon_type": "divider_median",
        "standard": "IRC:119-2015 / IRC:SP:84",
        "dimensions": "Height 0.9m • Base Width 600mm • Top Width 200mm",
        "material": "Precast Reinforced Concrete M40 with Steel Dowel Joints",
        "hydraulic": "Anti-glare screen mounts and median longitudinal drainage",
        "application": "Dual-carriageway traffic separation and head-on impact redirection",
        "earth_cover": "Placed longitudinally along road centerline median",
        "bedding": "Anchor dowels embedded into PQC / DLC roadway foundation"
    },
    {
        "id": "RD-SIG-001",
        "name": "Cantilever Mast-Arm Traffic Signal Pole",
        "category": "Traffic Signal Poles",
        "group": "Road",
        "domain": "Road",
        "icon_type": "signal_pole",
        "standard": "IRC:67-2012 / IRC:93-1985 / IS 1239",
        "dimensions": "Vertical Pole 6.5m • Cantilever Arm 5.0m • Dia 150-250mm",
        "material": "Hot-Dip Galvanized Tubular Steel with 3-Aspect LED Signal Heads",
        "hydraulic": "Wind load resistance up to 160 km/h with vibration dampers",
        "application": "Highway intersections, pedestrian crossings & toll plaza lanes",
        "earth_cover": "1.8m Deep Concrete Foundation Block M25 Grade",
        "bedding": "Heavy-duty Reinforced Concrete Footing with High-Tensile Anchor Bolts"
    },
    {
        "id": "RD-MRK-001",
        "name": "Thermoplastic Retroreflective Road Marking",
        "category": "Road Markings",
        "group": "Road",
        "domain": "Road",
        "icon_type": "road_marking",
        "standard": "IRC:35-2015 (Code of Practice for Road Markings)",
        "dimensions": "Stripe Width 100mm - 150mm • Thickness 2.5mm Hot-Applied",
        "material": "Thermoplastic Resin with Class A Type 1 Retroreflective Glass Beads",
        "hydraulic": "Skid Resistance > 45 BPN • Night Visibility (Luminance Rl > 150 mcd/lx/m²)",
        "application": "Lane dividing lines, edge lines, chevron markings & pedestrian crossings",
        "earth_cover": "Direct heat-bonded application on asphalt or concrete wearing course",
        "bedding": "Tack-coat primer applied on clean, dry bituminous or concrete surface"
    },
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 14:45 =====
    # VEDANT CHANGE angle_fitting_feature_icons START | 27-11-2026 10:23 assign feature-specific icon_type for each DR-ANG fitting
    # Pipe Angles & Directional Fittings matching user SWR/drainage fitting specification
    {
        "id": "DR-ANG-001",
        "name": "Plain Bend 45°",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_bend_45",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "Angle 45° • Dia 300-1200mm • Wall 25-80mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "45-degree smooth streamline directional alignment bend",
        "connection_type": "bend_45",
        "num_ways": 2
    },
    {
        "id": "DR-ANG-002",
        "name": "Plain Bend 87.5° / 90°",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_bend_90",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "Angle 90° (87.5° self-draining) • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "90-degree right angle lateral turn for roadside drainage routing",
        "connection_type": "bend_90",
        "num_ways": 2
    },
    {
        "id": "DR-ANG-003",
        "name": "Door Bend 87.5°",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_bend_90_door",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "Angle 90° with Cleanout Inspection Door • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "Right angle bend with accessible rodding and de-silting door",
        "connection_type": "bend_90_door",
        "num_ways": 2
    },
    {
        "id": "DR-ANG-004",
        "name": "Plain Tee (90°)",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_tee_90",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "90° Equal Lateral Branch Tee • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "Standard 90-degree lateral branch collector connecting shoulder to main",
        "connection_type": "tee_90",
        "num_ways": 3
    },
    {
        "id": "DR-ANG-005",
        "name": "Door Tee",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_tee_90_door",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "90° Lateral Branch Tee with Inspection Cap • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "90-degree lateral branch collector with threaded inspection cap",
        "connection_type": "tee_90_door",
        "num_ways": 3
    },
    {
        "id": "DR-ANG-006",
        "name": "Plain Cross Tee",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_cross_tee",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "4-Way Cross Junction Hub • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "4-way intersection stormwater routing hub",
        "connection_type": "cross_tee",
        "num_ways": 4
    },
    {
        "id": "DR-ANG-007",
        "name": "Door Cross Tee",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_cross_tee_door",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "4-Way Cross Junction Hub with Cleanout Door • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "4-way cross collector hub with central access rodding door",
        "connection_type": "cross_tee_door",
        "num_ways": 4
    },
    {
        "id": "DR-ANG-008",
        "name": "Plain Y (45° Wye)",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_wye_45",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "45° Streamlined Inflow Wye Branch • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "Low-turbulence 45-degree angle merging branch connecting runoff to main line",
        "connection_type": "wye_45",
        "num_ways": 3
    },
    {
        "id": "DR-ANG-009",
        "name": "Door Y (45° Wye)",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_wye_45_door",
        "standard": "IS 15328 / IS 14735 / IRC:SP:42",
        "dimensions": "45° Inflow Wye Branch with Inspection Door • Dia 300-1200mm",
        "material": "High-Impact Rigid uPVC / Precast SWR Polymer Concrete",
        "application": "45-degree angled junction with accessible maintenance cap",
        "connection_type": "wye_45_door",
        "num_ways": 3
    },
    {
        "id": "DR-ANG-010",
        "name": "Pipe Cowl",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_pipe_cowl",
        "standard": "IS 15328 / IS 14735",
        "dimensions": "Aerated Terminal Cowl • Dia 300-800mm",
        "material": "UV-Stabilized Rigid Polymer / Galvanized Steel Screen",
        "application": "Terminal ventilation and pressure relief cowl with slotted louvers",
        "connection_type": "terminal_cowl",
        "num_ways": 1
    },
    {
        "id": "DR-ANG-011",
        "name": "Nahani Trap",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_nahani_trap",
        "standard": "IS 15328 / IS 3989",
        "dimensions": "Floor Gully Water-Seal Trap • Dia 150-400mm",
        "material": "Cast Iron / Precast Rigid SWR Polymer with SS Strainer",
        "application": "Gully water-seal odor trap with removable surface strainer grate",
        "connection_type": "floor_trap",
        "num_ways": 2
    },
    {
        "id": "DR-ANG-012",
        "name": "Pipe Clip",
        "category": "Pipe Angles & Fittings",
        "domain": "Road",
        "icon_type": "ang_pipe_clip",
        "standard": "IS 15328 / IRC:SP:42",
        "dimensions": "Structural Mounting Saddle Clamp • Dia 300-1200mm",
        "material": "Heavy Electro-Galvanized Mild Steel / Ductile Iron",
        "application": "Structural pipe support clamp anchoring pipelines to wingwalls and footings",
        "connection_type": "mounting_clip",
        "num_ways": 0
    },
    # // VEDANT CHANGE angle_fitting_feature_icons END | 27-11-2026 10:23
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 14:45 =====
    # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====
    # VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 add 5 Pipe Support & Stand assets to library
    {
        "id": "DR-SUP-001",
        "name": "Standard Adjustable Pipe Saddle Stand (Open Cradle)",
        "category": "Pipe Supports & Stands",
        "domain": "Road",
        "icon_type": "sup_saddle_open",
        "standard": "MSS SP-58 / IS 15328 / IRC:SP:42",
        "dimensions": "U-Shaped 120° Open Cradle • Threaded Center Column • Square Base Plate",
        "material": "Hot-Dip Galvanized Steel (IS 2062) with Rubber / FRP Wear Pad Liner",
        "hydraulic": "Height Leveling Adjustment Along Uneven Roadside Ground",
        "application": "Supporting heavy water pipes from underneath where pipe weight keeps it seated",
        "earth_cover": "Above-Ground / Trench Pedestal Mount with 4x Anchor Bolts",
        "bedding": "Rubber / FRP Wear Pad Liner Prevents Metal-on-Metal Rust & Vibration"
    },
    {
        "id": "DR-SUP-002",
        "name": "Adjustable Pipe Saddle with U-Bolt / Top Strap",
        "category": "Pipe Supports & Stands",
        "domain": "Road",
        "icon_type": "sup_saddle_ubolt",
        "standard": "MSS SP-58 Type 37 / IS 15328",
        "dimensions": "Curved Cradle + Over-Pipe U-Bolt / Bolted Top Strap • Threaded Column",
        "material": "Galvanized Carbon Steel with Neoprene Liner & Heavy Hex Nuts",
        "hydraulic": "Restrains Lateral & Uplift Forces from Water Hammer Surge",
        "application": "Roadside pipelines needing lock-down against bumps, traffic vibration & surge",
        "earth_cover": "Anchored Square Base Plate on Concrete Pad / Ground",
        "bedding": "Lined Cradle + Bolted Top U-Bolt Strap"
    },
    {
        "id": "DR-SUP-003",
        "name": "Full-Circle Clamp Stand (Riser / Ring Support)",
        "category": "Pipe Supports & Stands",
        "domain": "Road",
        "icon_type": "sup_full_clamp",
        "standard": "MSS SP-58 Type 4 / IS 2062",
        "dimensions": "Two-Piece 360° Bolted Ring Clamp • Adjustable Threaded Post",
        "material": "Heavy Galvanized Steel / Ductile Iron Clamp with Elastomeric Liner",
        "hydraulic": "360° Positive Lateral & Axial Restraint on Sloped / Vertical Runs",
        "application": "Vertical or sloped roadside runs and areas prone to tampering or lateral shift",
        "earth_cover": "Square Base Plate with 4x Expansion Anchor Bolts",
        "bedding": "Full-Circle Bolted Split Ring with Side Clamping Ears"
    },
    {
        "id": "DR-SUP-004",
        "name": "Pipe Roller Stand",
        "category": "Pipe Supports & Stands",
        "domain": "Road",
        "icon_type": "sup_roller_stand",
        "standard": "MSS SP-58 Type 41 / 44 • IS 210 Cast Iron",
        "dimensions": "Dual Angled Cast-Iron Rollers on Steel Axle Yoke • Adjustable Post",
        "material": "Cast-Iron Contoured Rollers with Galvanized Steel Yoke & Base",
        "hydraulic": "Permits Axial Thermal Expansion & Contraction Without Friction Drag",
        "application": "Long runs of exposed roadside HDPE or MS water pipes under thermal cycling",
        "earth_cover": "Heavy Square Base Plate Anchored to Roadside Plinth",
        "bedding": "Low-Friction Dual Angled Roller Cradle"
    },
    {
        "id": "DR-SUP-005",
        "name": "Fixed (Non-Adjustable) Pipe Stanchion",
        "category": "Pipe Supports & Stands",
        "domain": "Road",
        "icon_type": "sup_fixed_stanchion",
        "standard": "IS 2062 / IS 1161 Structural Steel",
        "dimensions": "Solid Welded Pipe Stanchion • Gusseted Base Plate & Curved Saddle",
        "material": "Welded Structural Steel Pipe (Fe410) with Epoxy / HDG Finish",
        "hydraulic": "Rigid Fixed-Elevation Support for Permanent Installations",
        "application": "Lower-cost permanent installations on flat concrete pedestals",
        "earth_cover": "Direct Bolted Base Plate on Flat Concrete Pedestal",
        "bedding": "Welded Gusseted Stanchion & Curved Steel Saddle"
    },
    # // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05
]

# ===== VEDANT CHANGE drainage_asset_instantiation START | 27-10-2026 =====
# Ensure every asset entry in library is an instantiated DrainageAsset object

DRAINAGE_ASSETS_DATA = [a if isinstance(a, DrainageAsset) else DrainageAsset(**a) for a in DRAINAGE_ASSETS_DATA]
# ===== VEDANT CHANGE drainage_asset_instantiation END | 27-10-2026 =====
class DrainageAssetCardWidget(QFrame):
    """Card widget for presenting an individual drainage asset with icon rendered by QPainter."""
    def __init__(self, asset_data, on_select_callback=None, parent=None):
        super().__init__(parent)
        self.asset_data = asset_data
        self.on_select_callback = on_select_callback
        self.is_selected = False
        self.setCursor(Qt.PointingHandCursor)
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
        # Adjust card size for 4-cards-per-row grid layout
        self.setMinimumSize(165, 175)
        self.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row END | 07-10-2026 =====
        self._init_ui()
        self.update_style()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)

        # ===== VEDANT CHANGE remove_lod_tag_from_asset_cards START | 08-10-2026 =====
        # Remove LOD tag from asset cards as requested by user
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        
        id_lbl = QLabel(self.asset_data.get("id", ""))
        id_lbl.setStyleSheet("color: #ea580c; font-weight: bold; font-size: 11px; background: transparent; border: none;")
        top_row.addWidget(id_lbl)
        top_row.addStretch()
        layout.addLayout(top_row)
        # ===== VEDANT CHANGE remove_lod_tag_from_asset_cards END | 08-10-2026 =====

        # Vector Icon rendered by QPainter
        self.icon_widget = DrainageAssetIconWidget(self.asset_data.get("icon_type", "pipe_np3"), self)
        self.icon_widget.setFixedHeight(82)
        layout.addWidget(self.icon_widget)

        # Title
        name_lbl = QLabel(self.asset_data["name"])
        name_lbl.setWordWrap(True)
        name_lbl.setAlignment(Qt.AlignCenter)
        name_lbl.setStyleSheet("color: #0f172a; font-weight: bold; font-size: 11px; line-height: 1.2; background: transparent; border: none;")
        layout.addWidget(name_lbl)

    def mousePressEvent(self, event):
        if event.button() == Qt.LeftButton and self.on_select_callback:
            self.on_select_callback(self.asset_data, self)
        super().mousePressEvent(event)

    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 15:10 =====
    # Double-click asset card to immediately open configuration / angle connection dialog
    def mouseDoubleClickEvent(self, event):
        if event.button() == Qt.LeftButton:
            if self.on_select_callback:
                self.on_select_callback(self.asset_data, self)
            p = self.parent()
            while p and not hasattr(p, '_on_configure_clicked'):
                p = p.parent()
            if p and hasattr(p, '_on_configure_clicked'):
                p._on_configure_clicked()
        super().mouseDoubleClickEvent(event)
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 15:10 =====

    def set_selected(self, selected):
        self.is_selected = selected
        self.update_style()

    def update_style(self):
        if self.is_selected:
            self.setStyleSheet("""
                DrainageAssetCardWidget {
                    background-color: #fefcf8;
                    border: 2px solid #ea580c;
                    border-radius: 8px;
                }
            """)
        else:
            self.setStyleSheet("""
                DrainageAssetCardWidget {
                    background-color: #ffffff;
                    border: 1px solid #e2e8f0;
                    border-radius: 8px;
                }
                DrainageAssetCardWidget:hover {
                    border: 1px solid #cbd5e1;
                    background-color: #f8fafc;
                }
            """)


# ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
# DomainCardButton with photographic background icons for Road, Bridge, Metro, and Tunnel
class DomainCardButton(QPushButton):
    """Domain card button with background photographic icon, dark gradient overlay, and active indicator."""
    def __init__(self, domain_key, label_text, image_filename, parent=None):
        super().__init__(parent)
        self.domain_key = domain_key
        self.label_text = label_text
        self.is_active = False
        self.is_hovered = False
        self.setCursor(Qt.PointingHandCursor)
        self.setFixedHeight(54)
        self.setAttribute(Qt.WA_Hover, True)

        from utils import resource_path
        from PyQt5.QtGui import QPixmap, QFont
        img_path = resource_path(os.path.join("data", image_filename))
        self.pixmap = None
        if os.path.exists(img_path):
            self.pixmap = QPixmap(img_path)

    def set_active(self, active):
        if self.is_active != active:
            self.is_active = active
            self.update()

    def enterEvent(self, event):
        self.is_hovered = True
        self.update()
        super().enterEvent(event)

    def leaveEvent(self, event):
        self.is_hovered = False
        self.update()
        super().leaveEvent(event)

    def paintEvent(self, event):
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)
        w, h = float(self.width()), float(self.height())
        rect = QRectF(0.0, 0.0, w, h)

        path = QPainterPath()
        path.addRoundedRect(rect.adjusted(1.0, 1.0, -1.0, -1.0), 8.0, 8.0)
        painter.save()
        painter.setClipPath(path)

        if self.pixmap and not self.pixmap.isNull():
            scaled = self.pixmap.scaled(self.size(), Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
            sx = max(0, (scaled.width() - self.width()) // 2)
            sy = max(0, (scaled.height() - self.height()) // 2)
            painter.drawPixmap(0, 0, scaled, sx, sy, self.width(), self.height())
        else:
            painter.fillRect(self.rect(), QColor(15, 23, 42))

        # ===== VEDANT CHANGE domain_buttons_left_to_right_gradient START | 08-10-2026 =====
        # Left-to-right shade gradient starting white on the left and transitioning to light black on the right
        grad = QLinearGradient(0.0, 0.0, w, 0.0)
        if self.is_active:
            grad.setColorAt(0.0, QColor(255, 255, 255, 175))
            grad.setColorAt(0.5, QColor(160, 175, 195, 120))
            grad.setColorAt(1.0, QColor(15, 20, 30, 230))
        elif self.is_hovered:
            grad.setColorAt(0.0, QColor(255, 255, 255, 160))
            grad.setColorAt(0.5, QColor(150, 165, 185, 110))
            grad.setColorAt(1.0, QColor(20, 24, 35, 220))
        else:
            grad.setColorAt(0.0, QColor(255, 255, 255, 140))
            grad.setColorAt(0.5, QColor(140, 155, 175, 100))
            grad.setColorAt(1.0, QColor(18, 22, 32, 225))
        painter.fillRect(self.rect(), QBrush(grad))
        painter.restore()
        # ===== VEDANT CHANGE domain_buttons_left_to_right_gradient END | 08-10-2026 =====

        painter.setBrush(Qt.NoBrush)
        if self.is_active:
            painter.setPen(QPen(QColor(234, 88, 12), 2.5))
            painter.drawRoundedRect(rect.adjusted(1.0, 1.0, -1.0, -1.0), 8.0, 8.0)
            painter.setBrush(QBrush(QColor(234, 88, 12)))
            painter.setPen(Qt.NoPen)
            painter.drawRoundedRect(QRectF(w * 0.15, h - 3.5, w * 0.70, 3.5), 2.0, 2.0)
        elif self.is_hovered:
            painter.setPen(QPen(QColor(203, 213, 225), 1.5))
            painter.drawRoundedRect(rect.adjusted(1.0, 1.0, -1.0, -1.0), 8.0, 8.0)
        else:
            painter.setPen(QPen(QColor(71, 85, 105), 1.2))
            painter.drawRoundedRect(rect.adjusted(1.0, 1.0, -1.0, -1.0), 8.0, 8.0)

        from PyQt5.QtGui import QFont
        font = QFont("Segoe UI", 11)
        font.setBold(True)
        painter.setFont(font)
        # Drop shadow for clean text readability against gradient shade
        painter.setPen(QColor(0, 0, 0, 220))
        painter.drawText(QRectF(0.0, 1.2, w, h), Qt.AlignCenter, self.label_text)
        painter.drawText(QRectF(1.0, 0.0, w, h), Qt.AlignCenter, self.label_text)
        if self.is_active:
            painter.setPen(QColor(255, 255, 255))
        elif self.is_hovered:
            painter.setPen(QColor(248, 250, 252))
        else:
            painter.setPen(QColor(241, 245, 249))
        painter.drawText(QRectF(0.0, 0.0, w, h), Qt.AlignCenter, self.label_text)
        painter.end()
        # ===== VEDANT CHANGE domain_buttons_white_to_black_gradient END | 08-10-2026 =====


# ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift START | 04-11-2026 10:48 =====
# Dynamic configuration dialog tailored for selected drainage library asset
# ===== VEDANT CHANGE dedicated_separate_component_edit_dialogs START | 04-11-2026 17:02 =====
# Dedicated separate dialog for Pipe component editing with no value override
class PipeComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Pipe Configuration")
        self.setModal(True)
        self.setMinimumWidth(460)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>DRAINAGE CONDUIT</b> • Pipe Barrel")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Pipe Component Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        btn_box_h = QHBoxLayout()
        btn_box_h.setSpacing(6)

        # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction START | 05-11-2026 16:10 =====
        # Button allowing user to add angle fitting or branch pipe directly from Pipe Edit dialog
        add_angle_btn = QPushButton("📐 Add Angle / Divert Flow", header)
        add_angle_btn.setStyleSheet("""
            QPushButton {
                background-color: #0284c7; color: #ffffff; border: 1px solid #38bdf8;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: bold;
            }
            QPushButton:hover { background-color: #0369a1; }
        """)
        add_angle_btn.clicked.connect(self._on_add_angle_clicked)
        btn_box_h.addWidget(add_angle_btn)
        # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction END | 05-11-2026 16:10 =====

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        btn_box_h.addWidget(open_lib_btn)
        h_outer.addLayout(btn_box_h, 0)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.dia_spin = QDoubleSpinBox()
        self.dia_spin.setRange(150.0, 3500.0)
        self.dia_spin.setSingleStep(50.0)
        self.dia_spin.setSuffix(" mm")
        self.dia_spin.setValue(float(self.current_config.get("internal_diameter_mm", 1200.0)))
        form_layout.addRow("Internal Diameter:", self.dia_spin)

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(10.0, 400.0)
        self.thick_spin.setSingleStep(5.0)
        self.thick_spin.setSuffix(" mm")
        # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot START | 20-11-2026 11:45 default to actual pipe thickness instead of 230
        init_thick = float(self.current_config.get("wall_thickness_mm") or self.current_config.get("pipe_thickness_mm") or 125.0)
        self.thick_spin.setValue(init_thick)
        # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot END | 20-11-2026 11:45
        form_layout.addRow("Wall Thickness:", self.thick_spin)

        self.len_spin = QDoubleSpinBox()
        self.len_spin.setRange(0.5, 12.0)
        self.len_spin.setSingleStep(0.5)
        self.len_spin.setSuffix(" m")
        # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot START | 20-11-2026 11:00 preserve actual slot span length as initial value
        init_seg_len = 2.5
        if self.target_slot and hasattr(self.target_slot, '_pipe_span') and self.target_slot._pipe_span:
            try:
                sp_len = float(self.target_slot._pipe_span[1]) - float(self.target_slot._pipe_span[0])
                if sp_len > 0.2:
                    init_seg_len = round(sp_len, 2)
            except Exception:
                pass
        self.len_spin.setValue(float(self.current_config.get("segment_length_m", init_seg_len)))
        # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot END | 20-11-2026 11:00
        form_layout.addRow("Segment Length:", self.len_spin)

        self.mat_combo = QComboBox()
        mat_opts = [
            "Reinforced Concrete (RCC - IS 458)",
            "Carbon Steel Heavy-Duty",
            "HDPE Corrugated DWC",
            "uPVC Smooth Bore",
            "Corrugated Metal Pipe (CMP)"
        ]
        self.mat_combo.addItems(mat_opts)
        cur_mat = str(self.current_config.get("material", "")).lower()
        for i, opt in enumerate(mat_opts):
            if opt.lower()[:4] in cur_mat:
                self.mat_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Material:", self.mat_combo)
        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe START | 05-11-2026 16:55 =====
    # Handler to open Add Angle & Branch Pipe dialog directly for selected Pipe
    def _on_add_angle_clicked(self):
        try:
            from assetslibrary import AddAngleBranchDialog
            dlg = AddAngleBranchDialog(target_actor=self.target_slot, current_drainage_data=self.current_config, parent=self)
            if dlg.exec_() == QDialog.Accepted and dlg.result_data:
                self.result_data = dlg.result_data
                self.accept()
        except Exception as e:
            print(f"Error opening add angle dialog from pipe edit: {e}")
    # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe END | 05-11-2026 16:55 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for pipe edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "pipe",
            "is_library_asset": False,
            "values": {
                "internal_diameter_mm": self.dia_spin.value(),
                "wall_thickness_mm": self.thick_spin.value(),
                "segment_length_m": self.len_spin.value(),
                "material": self.mat_combo.currentText()
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====


# Dedicated separate dialog for Manhole component editing with no value override
class ManholeComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Manhole Inspection Chamber Configuration")
        self.setModal(True)
        self.setMinimumWidth(480)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>DRAINAGE STRUCTURE</b> • Inspection Chamber")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Manhole Inspection Chamber")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe START | 05-11-2026 16:55 =====
        # Button allowing user to add angle fitting or branch pipe directly from Manhole Edit dialog
        add_angle_btn = QPushButton("📐 Add Angle / Connect Pipe", header)
        add_angle_btn.setStyleSheet("""
            QPushButton {
                background-color: #0284c7; color: #ffffff; border: 1px solid #38bdf8;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #0369a1; color: #ffffff; }
        """)
        add_angle_btn.clicked.connect(self._on_add_angle_clicked)
        h_outer.addWidget(add_angle_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe END | 05-11-2026 16:55 =====

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.len_spin = QDoubleSpinBox()
        self.len_spin.setRange(0.6, 6.0)
        self.len_spin.setSingleStep(0.1)
        self.len_spin.setSuffix(" m")
        self.len_spin.setValue(float(self.current_config.get("chamber_length_m", 1.2)))
        form_layout.addRow("Chamber Length:", self.len_spin)

        self.wid_spin = QDoubleSpinBox()
        self.wid_spin.setRange(0.6, 6.0)
        self.wid_spin.setSingleStep(0.1)
        self.wid_spin.setSuffix(" m")
        self.wid_spin.setValue(float(self.current_config.get("chamber_width_m", 1.2)))
        form_layout.addRow("Chamber Width:", self.wid_spin)

        # ===== VEDANT CHANGE manhole_change_to_real START | 05-11-2026 14:15 =====
        # Add circular diameter control for cylindrical manholes
        self.dia_spin = QDoubleSpinBox()
        self.dia_spin.setRange(0.6, 6.0)
        self.dia_spin.setSingleStep(0.1)
        self.dia_spin.setSuffix(" m")
        init_dia = float(self.current_config.get("chamber_diameter_m") or self.current_config.get("chamber_length_m", 1.5))
        self.dia_spin.setValue(init_dia)
        form_layout.addRow("Chamber Diameter (Cylindrical):", self.dia_spin)
        # ===== VEDANT CHANGE manhole_change_to_real END | 05-11-2026 14:15 =====

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(100.0, 500.0)
        self.thick_spin.setSingleStep(10.0)
        self.thick_spin.setSuffix(" mm")
        self.thick_spin.setValue(float(self.current_config.get("wall_thickness_mm", 230.0)))
        form_layout.addRow("Wall Thickness:", self.thick_spin)

        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 user configurable outlet hole diameter
        self.hole_dia_spin = QDoubleSpinBox()
        self.hole_dia_spin.setRange(150.0, 3000.0)
        self.hole_dia_spin.setSingleStep(50.0)
        self.hole_dia_spin.setSuffix(" mm")
        init_hole = float(self.current_config.get("outlet_hole_dia_mm") or self.current_config.get("internal_diameter_mm", 1200.0))
        self.hole_dia_spin.setValue(init_hole)
        form_layout.addRow("Outlet / Knockout Hole Dia:", self.hole_dia_spin)
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55

        self.sump_spin = QDoubleSpinBox()
        self.sump_spin.setRange(0.1, 3.0)
        self.sump_spin.setSingleStep(0.1)
        self.sump_spin.setSuffix(" m")
        self.sump_spin.setValue(float(self.current_config.get("sump_depth_m", 0.2)))
        form_layout.addRow("Silt Sump Depth:", self.sump_spin)

        self.int_spin = QDoubleSpinBox()
        self.int_spin.setRange(5.0, 100.0)
        self.int_spin.setSingleStep(5.0)
        self.int_spin.setSuffix(" m")
        self.int_spin.setValue(float(self.current_config.get("interval_m", 30.0)))
        form_layout.addRow("Interval Spacing:", self.int_spin)

        self.cover_combo = QComboBox()
        cov_opts = [
            "Class D400 (40 Tonne Heavy Duty - Road Carriageway)",
            "Class C250 (25 Tonne Medium Duty - Kerb & Footpath)",
            "Class B125 (12.5 Tonne Light Duty - Pedestrian)",
            "Class E600 (60 Tonne Extra Heavy Duty - Ports & Airports)"
        ]
        self.cover_combo.addItems(cov_opts)
        cur_cov = str(self.current_config.get("cover_class", "")).lower()
        for i, opt in enumerate(cov_opts):
            if opt.lower()[:10] in cur_cov:
                self.cover_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Cover Rating:", self.cover_combo)
        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE edit_value_remove_object_fix START | 16-11-2026 11:29 preserve cylindrical and custom objects during edit value =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE edit_value_remove_object_fix END | 16-11-2026 11:29 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe START | 05-11-2026 16:55 =====
    # Handler to open Add Angle & Branch Pipe dialog directly for selected Manhole
    def _on_add_angle_clicked(self):
        try:
            from assetslibrary import AddAngleBranchDialog
            dlg = AddAngleBranchDialog(target_actor=self.target_slot, current_drainage_data=self.current_config, parent=self)
            if dlg.exec_() == QDialog.Accepted and dlg.result_data:
                self.result_data = dlg.result_data
                self.accept()
        except Exception as e:
            print(f"Error opening add angle dialog from manhole edit: {e}")
    # ===== VEDANT CHANGE proper_actor_load_for_angle_and_branch_pipe END | 05-11-2026 16:55 =====

    # ===== VEDANT CHANGE edit_value_remove_object_fix START | 16-11-2026 11:29 preserve cylindrical and custom objects during edit value =====
    def _on_save_clicked(self, scope="single"):
        aid = str(self.current_config.get("asset_id", "") or "").upper()
        aname = str(self.current_config.get("asset_name", "Manhole Inspection Chamber"))
        is_cyl = (
            aid in ('DR-MNH-006', 'DR-MNH-007', 'DR-MNH-008', 'DR-MNH-009') or
            'cylind' in aname.lower() or 'circular' in aname.lower() or
            'circular' in str(self.current_config.get('chamber_shape', '')).lower() or
            'cylind' in str(self.current_config.get('chamber_shape', '')).lower() or
            (self.dia_spin.value() > 0 and abs(self.dia_spin.value() - 1.5) > 1e-3 and self.dia_spin.value() != self.len_spin.value())
        )
        if is_cyl and not aid:
            aid = "DR-MNH-006"
            aname = "Precast Cylindrical Manhole (Circular Chamber)"

        vals = {
            "chamber_length_m": self.len_spin.value(),
            "chamber_width_m": self.wid_spin.value(),
            "chamber_diameter_m": self.dia_spin.value(),
            "wall_thickness_mm": self.thick_spin.value(),
            "sump_depth_m": self.sump_spin.value(),
            "interval_m": self.int_spin.value(),
            "cover_class": self.cover_combo.currentText(),
            # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 store outlet hole diameter
            "outlet_hole_dia_mm": float(self.hole_dia_spin.value()),
            # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        }
        if is_cyl:
            vals["chamber_shape"] = "cylindrical"
            vals["is_cylindrical"] = True

        self.result_data = {
            "scope": scope,
            "category": "manhole",
            "is_library_asset": bool(aid),
            "asset_id": aid,
            "asset_name": aname,
            "values": vals,
            "slot": self.target_slot,
            "asset": {
                "id": aid,
                "name": aname,
                "category": "manhole",
                "chamber_shape": "cylindrical" if is_cyl else "rectangular",
                "is_cylindrical": is_cyl
            } if aid else None
        }
        self.accept()
    # ===== VEDANT CHANGE edit_value_remove_object_fix END | 16-11-2026 11:29 =====


# ===== VEDANT CHANGE cylindrical_manhole_edit_and_suppress_isolation_fix START | 20-11-2026 09:46 dedicated edit dialog for precast cylindrical circular manholes =====
class CylindricalManholeComponentEditDialog(QDialog):
    """Dedicated configuration dialog for Precast Cylindrical Manhole (Circular Inspection Chamber)."""
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        aid = str(self.current_config.get("asset_id", "") or "DR-MNH-006").upper()
        aname = str(self.current_config.get("asset_name", "") or "Precast Cylindrical Manhole (Circular Chamber)")
        self.setWindowTitle(f"Configure: {aname}")
        self.setModal(True)
        self.setMinimumWidth(480)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel(f"<b>DRAINAGE STRUCTURE</b> • Circular Chamber ({aid})")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel(aname)
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        add_angle_btn = QPushButton("📐 Add Angle / Connect Pipe", header)
        add_angle_btn.setStyleSheet("""
            QPushButton {
                background-color: #0284c7; color: #ffffff; border: 1px solid #38bdf8;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #0369a1; color: #ffffff; }
        """)
        add_angle_btn.clicked.connect(self._on_add_angle_clicked)
        h_outer.addWidget(add_angle_btn, 0, Qt.AlignVCenter | Qt.AlignRight)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.dia_spin = QDoubleSpinBox()
        self.dia_spin.setRange(0.6, 6.0)
        self.dia_spin.setSingleStep(0.1)
        self.dia_spin.setSuffix(" m")
        init_dia = float(self.current_config.get("chamber_diameter_m") or self.current_config.get("chamber_length_m", 1.5))
        self.dia_spin.setValue(init_dia)
        form_layout.addRow("Chamber Diameter (Cylindrical):", self.dia_spin)

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(50.0, 500.0)
        self.thick_spin.setSingleStep(10.0)
        self.thick_spin.setSuffix(" mm")
        self.thick_spin.setValue(float(self.current_config.get("wall_thickness_mm", 150.0)))
        form_layout.addRow("Wall Thickness:", self.thick_spin)

        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 user configurable outlet hole diameter
        self.hole_dia_spin = QDoubleSpinBox()
        self.hole_dia_spin.setRange(150.0, 3000.0)
        self.hole_dia_spin.setSingleStep(50.0)
        self.hole_dia_spin.setSuffix(" mm")
        init_hole = float(self.current_config.get("outlet_hole_dia_mm") or self.current_config.get("internal_diameter_mm", 1200.0))
        self.hole_dia_spin.setValue(init_hole)
        form_layout.addRow("Outlet / Knockout Hole Dia:", self.hole_dia_spin)
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55

        self.sump_spin = QDoubleSpinBox()
        self.sump_spin.setRange(0.0, 3.0)
        self.sump_spin.setSingleStep(0.1)
        self.sump_spin.setSuffix(" m")
        self.sump_spin.setValue(float(self.current_config.get("sump_depth_m", 0.3)))
        form_layout.addRow("Silt Sump Depth:", self.sump_spin)

        self.int_spin = QDoubleSpinBox()
        self.int_spin.setRange(5.0, 100.0)
        self.int_spin.setSingleStep(5.0)
        self.int_spin.setSuffix(" m")
        self.int_spin.setValue(float(self.current_config.get("interval_m", 30.0)))
        form_layout.addRow("Interval Spacing:", self.int_spin)

        self.cover_combo = QComboBox()
        cov_opts = [
            "Class D400 (40 Tonne Heavy Duty - Road Carriageway)",
            "Class C250 (25 Tonne Medium Duty - Kerb & Footpath)",
            "Class B125 (12.5 Tonne Light Duty - Pedestrian)",
            "Class E600 (60 Tonne Extra Heavy Duty - Ports & Airports)"
        ]
        self.cover_combo.addItems(cov_opts)
        cur_cov = str(self.current_config.get("cover_class", "")).lower()
        for i, opt in enumerate(cov_opts):
            if opt.lower()[:10] in cur_cov:
                self.cover_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Cover Rating:", self.cover_combo)
        layout.addWidget(form_frame)

        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    def _on_add_angle_clicked(self):
        try:
            from assetslibrary import AddAngleBranchDialog
            dlg = AddAngleBranchDialog(target_actor=self.target_slot, current_drainage_data=self.current_config, parent=self)
            if dlg.exec_() == QDialog.Accepted and dlg.result_data:
                self.result_data = dlg.result_data
                self.accept()
        except Exception as e:
            print(f"Error opening add angle dialog from cylindrical manhole edit: {e}")

    def _on_save_clicked(self, scope="single"):
        aid = str(self.current_config.get("asset_id", "") or "").upper()
        if not aid or aid not in ('DR-MNH-006', 'DR-MNH-007', 'DR-MNH-008', 'DR-MNH-009'):
            aid = "DR-MNH-006"
        aname = str(self.current_config.get("asset_name", "") or "Precast Cylindrical Manhole (Circular Chamber)")

        dia_val = float(self.dia_spin.value())
        vals = {
            "chamber_diameter_m": dia_val,
            "chamber_length_m": dia_val,
            "chamber_width_m": dia_val,
            "wall_thickness_mm": self.thick_spin.value(),
            "sump_depth_m": self.sump_spin.value(),
            "interval_m": self.int_spin.value(),
            "cover_class": self.cover_combo.currentText(),
            # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 store outlet hole diameter
            "outlet_hole_dia_mm": float(self.hole_dia_spin.value()),
            # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
            "chamber_shape": "cylindrical",
            "is_cylindrical": True
        }
        # VEDANT CHANGE interactive_mouse_turn_object START | 20-11-2026 10:20 preserve rotation angle
        if "rotation_deg" in self.current_config:
            vals["rotation_deg"] = float(self.current_config.get("rotation_deg", 0.0))
            vals["angle_deg"] = float(self.current_config.get("rotation_deg", 0.0))
        # VEDANT CHANGE interactive_mouse_turn_object END | 20-11-2026 10:20

        self.result_data = {
            "scope": scope,
            "category": "manhole",
            "is_library_asset": True,
            "asset_id": aid,
            "asset_name": aname,
            "values": vals,
            "slot": self.target_slot,
            "asset": {
                "id": aid,
                "name": aname,
                "category": "manhole",
                "chamber_shape": "cylindrical",
                "is_cylindrical": True
            }
        }
        self.accept()
# ===== VEDANT CHANGE cylindrical_manhole_edit_and_suppress_isolation_fix END | 20-11-2026 09:46 =====


# Dedicated separate dialog for Inlet / Mouth component editing with no value override
class InletComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Inlet & Water Mouth Configuration")
        self.setModal(True)
        self.setMinimumWidth(460)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>DRAINAGE INTAKE</b> • Roadside Mouth")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Inlet / Water Mouth Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.g_len_spin = QDoubleSpinBox()
        self.g_len_spin.setRange(200.0, 2000.0)
        self.g_len_spin.setSingleStep(50.0)
        self.g_len_spin.setSuffix(" mm")
        self.g_len_spin.setValue(float(self.current_config.get("grate_length_mm", 600.0)))
        form_layout.addRow("Grate Length:", self.g_len_spin)

        self.g_wid_spin = QDoubleSpinBox()
        self.g_wid_spin.setRange(150.0, 1500.0)
        self.g_wid_spin.setSingleStep(50.0)
        self.g_wid_spin.setSuffix(" mm")
        self.g_wid_spin.setValue(float(self.current_config.get("grate_width_mm", 400.0)))
        form_layout.addRow("Grate Width:", self.g_wid_spin)

        self.chute_spin = QDoubleSpinBox()
        self.chute_spin.setRange(100.0, 600.0)
        self.chute_spin.setSingleStep(25.0)
        self.chute_spin.setSuffix(" mm")
        self.chute_spin.setValue(float(self.current_config.get("chute_dia_mm", 200.0)))
        form_layout.addRow("Chute Drop Diameter:", self.chute_spin)

        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for inlet edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "inlet",
            "is_library_asset": False,
            "values": {
                "grate_length_mm": self.g_len_spin.value(),
                "grate_width_mm": self.g_wid_spin.value(),
                "chute_dia_mm": self.chute_spin.value(),
                "interval_m": float(getattr(self, 'int_spin', None).value()) if hasattr(self, 'int_spin') else 10.0,
                "open_ratio_pct": float(getattr(self, 'open_spin', None).value()) if hasattr(self, 'open_spin') else 60.0,
                "allowable_gutter_depth_mm": float(getattr(self, 'depth_spin', None).value()) if hasattr(self, 'depth_spin') else 40.0
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====
# ===== VEDANT CHANGE dedicated_separate_component_edit_dialogs END | 04-11-2026 17:02 =====

# ===== VEDANT CHANGE comprehensive_drainage_component_edit_dialogs START | 05-11-2026 12:45 =====
# Add dedicated edit dialogs for Excavation Trench, Bedding Foundation, Top Cover Slab, and Catchpit
class ExcavationComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Excavation & Concrete Trench Configuration")
        self.setModal(True)
        self.setMinimumWidth(480)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>DRAINAGE TRENCH & EXCAVATION</b> • Earthwork, Lining & Shoring")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Excavation & Concrete Lining Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(10)

        # 1. Base width
        self.w_spin = QDoubleSpinBox()
        self.w_spin.setRange(0.3, 10.0)
        self.w_spin.setSingleStep(0.1)
        self.w_spin.setSuffix(" m")
        init_w = float(self.current_config.get("base_width_m") or self.current_config.get("excavation_width_m") or 1.2)
        self.w_spin.setValue(init_w)
        form_layout.addRow("Trench Base Width:", self.w_spin)

        # 2. Depth from road
        self.d_spin = QDoubleSpinBox()
        self.d_spin.setRange(0.3, 15.0)
        self.d_spin.setSingleStep(0.1)
        self.d_spin.setSuffix(" m")
        init_d = float(self.current_config.get("excavation_depth_m") or self.current_config.get("depth_m") or self.current_config.get("depth_from_road_m") or 1.8)
        self.d_spin.setValue(init_d)
        form_layout.addRow("Excavation Depth:", self.d_spin)

        # 3. Side slope ratio (H:V)
        self.s_spin = QDoubleSpinBox()
        self.s_spin.setRange(0.0, 5.0)
        self.s_spin.setSingleStep(0.25)
        self.s_spin.setSuffix(" (H:V)")
        init_s = float(self.current_config.get("trench_side_slope_ratio") or self.current_config.get("side_slope_ratio") or self.current_config.get("channel_side_slope_z") or 1.0)
        self.s_spin.setValue(init_s)
        form_layout.addRow("Side Slope Ratio:", self.s_spin)

        # 4. Berm width
        self.berm_spin = QDoubleSpinBox()
        self.berm_spin.setRange(0.0, 3.0)
        self.berm_spin.setSingleStep(0.05)
        self.berm_spin.setSuffix(" m")
        init_berm = float(self.current_config.get("channel_berm_width_m") or 0.50)
        self.berm_spin.setValue(init_berm)
        form_layout.addRow("Working Berm Width:", self.berm_spin)

        # 5. Earth cover height
        self.cover_h_spin = QDoubleSpinBox()
        self.cover_h_spin.setRange(0.0, 5.0)
        self.cover_h_spin.setSingleStep(0.05)
        self.cover_h_spin.setSuffix(" m")
        init_cov_h = float(self.current_config.get("earth_cover_height_m") or 0.25)
        self.cover_h_spin.setValue(init_cov_h)
        form_layout.addRow("Earth Cover Height:", self.cover_h_spin)

        # 6. Excavation method
        self.type_combo = QComboBox()
        t_opts = [
            "Trench Box Excavation (Shoring Shield / Safety Box)",
            "Open Cut Sloped Trench (IS 3764)",
            "Mechanical Bulk Trench Excavation",
            "Concrete Encasement Trench"
        ]
        self.type_combo.addItems(t_opts)
        cur_t = str(self.current_config.get("excavation_type", "")).lower()
        for i, opt in enumerate(t_opts):
            if opt.lower()[:8] in cur_t:
                self.type_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Excavation Method:", self.type_combo)

        # 7. Concrete Grade for Concrete Excavation / Lining / Encasement
        self.conc_grade_combo = QComboBox()
        cg_opts = [
            "M25 Structural Concrete Drainage (IRC 112:2011 min)",
            "M20 Grade Structural Concrete Cradle",
            "M15 Plain Cement Concrete Lining",
            "M10 Lean Concrete Bedding"
        ]
        self.conc_grade_combo.addItems(cg_opts)
        cur_cg = str(self.current_config.get("concrete_grade", "")).lower()
        for i, opt in enumerate(cg_opts):
            if opt.lower()[:3] in cur_cg:
                self.conc_grade_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Concrete Grade / Lining:", self.conc_grade_combo)

        # 8. Concrete Encasement / Lining Thickness (mm)
        self.encase_thick_spin = QDoubleSpinBox()
        self.encase_thick_spin.setRange(50.0, 600.0)
        self.encase_thick_spin.setSingleStep(25.0)
        self.encase_thick_spin.setSuffix(" mm")
        init_encase = float(self.current_config.get("encasement_thickness_mm") or 150.0)
        self.encase_thick_spin.setValue(init_encase)
        form_layout.addRow("Concrete Lining / Encasement:", self.encase_thick_spin)

        # 9. Shoring Box Plate Thickness (mm)
        self.tbox_thick_spin = QDoubleSpinBox()
        self.tbox_thick_spin.setRange(20.0, 300.0)
        self.tbox_thick_spin.setSingleStep(10.0)
        self.tbox_thick_spin.setSuffix(" mm")
        init_tb = float(self.current_config.get("trench_box_plate_thickness_mm") or 100.0)
        self.tbox_thick_spin.setValue(init_tb)
        form_layout.addRow("Shoring Shield Plate:", self.tbox_thick_spin)

        # 10. Shoring Box Clearance (m)
        self.tbox_clear_spin = QDoubleSpinBox()
        self.tbox_clear_spin.setRange(0.05, 1.0)
        self.tbox_clear_spin.setSingleStep(0.05)
        self.tbox_clear_spin.setSuffix(" m")
        init_cl = float(self.current_config.get("trench_box_clearance_m") or 0.20)
        self.tbox_clear_spin.setValue(init_cl)
        form_layout.addRow("Shoring Box Clearance:", self.tbox_clear_spin)

        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for excavation edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "excavation",
            "is_library_asset": False,
            "values": {
                "base_width_m": self.w_spin.value(),
                "excavation_width_m": self.w_spin.value(),
                "excavation_depth_m": self.d_spin.value(),
                "depth_m": self.d_spin.value(),
                "depth_from_road_m": self.d_spin.value(),
                "trench_side_slope_ratio": self.s_spin.value(),
                "side_slope_ratio": self.s_spin.value(),
                "channel_side_slope_z": self.s_spin.value(),
                "channel_berm_width_m": self.berm_spin.value(),
                "earth_cover_height_m": self.cover_h_spin.value(),
                "excavation_type": self.type_combo.currentText(),
                "concrete_grade": self.conc_grade_combo.currentText(),
                "encasement_thickness_mm": self.encase_thick_spin.value(),
                "trench_box_plate_thickness_mm": self.tbox_thick_spin.value(),
                "trench_box_clearance_m": self.tbox_clear_spin.value()
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====


class BeddingComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Bedding Foundation Configuration")
        self.setModal(True)
        self.setMinimumWidth(460)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>FOUNDATION LAYER</b> • Concrete Bedding / Cradle")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Bedding Layer Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(0.05, 1.0)
        self.thick_spin.setSingleStep(0.05)
        self.thick_spin.setSuffix(" m")
        init_thick = float(self.current_config.get("bedding_thickness_m") or self.current_config.get("thickness_m") or 0.15)
        self.thick_spin.setValue(init_thick)
        form_layout.addRow("Bedding Thickness:", self.thick_spin)

        self.wid_spin = QDoubleSpinBox()
        self.wid_spin.setRange(0.4, 8.0)
        self.wid_spin.setSingleStep(0.1)
        self.wid_spin.setSuffix(" m")
        init_wid = float(self.current_config.get("bedding_width_m") or self.current_config.get("width_m") or 1.40)
        self.wid_spin.setValue(init_wid)
        form_layout.addRow("Bedding Width:", self.wid_spin)

        self.mix_combo = QComboBox()
        mix_opts = [
            "M15 (1:2:4 PCC Plain Concrete)",
            "M10 (1:3:6 Lean Concrete Bedding)",
            "M20 (1:1.5:3 Structural Bedding)",
            "PCC 1:4:8 Subgrade Stabilization"
        ]
        self.mix_combo.addItems(mix_opts)
        cur_mix = str(self.current_config.get("concrete_mix", "")).lower()
        for i, opt in enumerate(mix_opts):
            if opt.lower()[:3] in cur_mix:
                self.mix_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Concrete Mix Grade:", self.mix_combo)

        self.cradle_combo = QComboBox()
        cradle_opts = [
            "Flat Concrete Bed (Class D)",
            "90° Concrete Cradle (Class C)",
            "120° Concrete Cradle (Class B)",
            "Full 360° Concrete Encasement (Class A)"
        ]
        self.cradle_combo.addItems(cradle_opts)
        cur_crd = str(self.current_config.get("cradle_type", "")).lower()
        for i, opt in enumerate(cradle_opts):
            if opt.lower()[:4] in cur_crd:
                self.cradle_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Bedding / Cradle Type:", self.cradle_combo)
        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for bedding edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "bedding",
            "is_library_asset": False,
            "values": {
                "bedding_thickness_m": self.thick_spin.value(),
                "bedding_width_m": self.wid_spin.value(),
                "concrete_mix": self.mix_combo.currentText(),
                "cradle_type": self.cradle_combo.currentText()
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====


class CoverSlabComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Top Cover Slab Configuration")
        self.setModal(True)
        self.setMinimumWidth(460)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>DRAINAGE PROTECTION</b> • Top Cover Slab")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Top Cover Slab Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(40.0, 500.0)
        self.thick_spin.setSingleStep(10.0)
        self.thick_spin.setSuffix(" mm")
        init_thick = float(self.current_config.get("cover_thickness_mm") or (float(self.current_config.get("cover_thickness_m", 0.12)) * 1000.0 if "cover_thickness_m" in self.current_config else 120.0))
        self.thick_spin.setValue(init_thick)
        form_layout.addRow("Cover Thickness:", self.thick_spin)

        self.wid_spin = QDoubleSpinBox()
        self.wid_spin.setRange(0.3, 6.0)
        self.wid_spin.setSingleStep(0.05)
        self.wid_spin.setSuffix(" m")
        init_wid = float(self.current_config.get("cover_width_m") or 1.20)
        self.wid_spin.setValue(init_wid)
        form_layout.addRow("Cover Slab Width:", self.wid_spin)

        self.type_combo = QComboBox()
        type_opts = [
            "Precast RCC Slab (IS 458)",
            "Heavy-Duty Cast Iron Slotted Grate (Class D400)",
            "Ductile Iron Grate (Class C250)",
            "Solid Steel Checkered Plate"
        ]
        self.type_combo.addItems(type_opts)
        cur_t = str(self.current_config.get("cover_type", "")).lower()
        for i, opt in enumerate(type_opts):
            if opt.lower()[:4] in cur_t:
                self.type_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Cover Material / Type:", self.type_combo)

        self.steel_combo = QComboBox()
        steel_opts = [
            "Fe500D TMT Reinforcement Bar",
            "Fe550D High Tensile Rebar",
            "Fe415 Structural Grade Rebar",
            "SG Iron Grade 500/7"
        ]
        self.steel_combo.addItems(steel_opts)
        cur_s = str(self.current_config.get("steel_grade", "")).lower()
        for i, opt in enumerate(steel_opts):
            if opt.lower()[:5] in cur_s:
                self.steel_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Reinforcement / Steel Grade:", self.steel_combo)
        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for cover slab edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "cover",
            "is_library_asset": False,
            "values": {
                "cover_thickness_mm": self.thick_spin.value(),
                "cover_thickness_m": self.thick_spin.value() / 1000.0,
                "cover_width_m": self.wid_spin.value(),
                "cover_type": self.type_combo.currentText(),
                "steel_grade": self.steel_combo.currentText()
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====


class CatchpitComponentEditDialog(QDialog):
    def __init__(self, current_config=None, target_slot=None, parent=None):
        super().__init__(parent)
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Highway Catchpit Drop Inlet Configuration")
        self.setModal(True)
        self.setMinimumWidth(460)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; }
            QDoubleSpinBox, QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 4px; padding: 5px 8px; font-size: 13px;
            }
            QPushButton { border-radius: 4px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)
        h_layout = QVBoxLayout()
        tag_lbl = QLabel("<b>EMBANKMENT DRAINAGE</b> • Highway Catchpit Drop Inlet")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl = QLabel("Catchpit Sump Configuration")
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        h_outer.addLayout(h_layout, 1)

        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068; color: #e0e6ed; border: 1px solid #2b588e;
                border-radius: 4px; font-size: 11px; padding: 6px 12px; font-weight: 600;
            }
            QPushButton:hover { background-color: #1a73e8; color: #ffffff; }
        """)
        open_lib_btn.clicked.connect(self._on_open_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)

        self.len_spin = QDoubleSpinBox()
        self.len_spin.setRange(0.4, 4.0)
        self.len_spin.setSingleStep(0.05)
        self.len_spin.setSuffix(" m")
        init_l = float(self.current_config.get("inside_length_m") or self.current_config.get("chamber_length_m") or 1.20)
        self.len_spin.setValue(init_l)
        form_layout.addRow("Inside Length:", self.len_spin)

        self.wid_spin = QDoubleSpinBox()
        self.wid_spin.setRange(0.3, 3.0)
        self.wid_spin.setSingleStep(0.05)
        self.wid_spin.setSuffix(" m")
        init_w = float(self.current_config.get("inside_width_m") or self.current_config.get("chamber_width_m") or 0.90)
        self.wid_spin.setValue(init_w)
        form_layout.addRow("Inside Width:", self.wid_spin)

        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(50.0, 500.0)
        self.thick_spin.setSingleStep(10.0)
        self.thick_spin.setSuffix(" mm")
        init_t = float(self.current_config.get("wall_thickness_mm") or 150.0)
        self.thick_spin.setValue(init_t)
        form_layout.addRow("Wall Thickness:", self.thick_spin)

        self.sump_spin = QDoubleSpinBox()
        self.sump_spin.setRange(0.1, 3.0)
        self.sump_spin.setSingleStep(0.05)
        self.sump_spin.setSuffix(" m")
        init_sump = float(self.current_config.get("sump_depth_m") or 0.60)
        self.sump_spin.setValue(init_sump)
        form_layout.addRow("Silt Sump Depth:", self.sump_spin)

        self.grate_combo = QComboBox()
        grate_opts = [
            "Slotted Heavy-Duty Cast Iron Grate (IRC:SP:42)",
            "Perforated Steel Kerb Inlet Grate",
            "Open Chute Flume Throat"
        ]
        self.grate_combo.addItems(grate_opts)
        cur_g = str(self.current_config.get("grate_type", "")).lower()
        for i, opt in enumerate(grate_opts):
            if opt.lower()[:5] in cur_g:
                self.grate_combo.setCurrentIndex(i)
                break
        form_layout.addRow("Drop Inlet Grate:", self.grate_combo)

        self.feeder_spin = QDoubleSpinBox()
        self.feeder_spin.setRange(100.0, 1200.0)
        self.feeder_spin.setSingleStep(50.0)
        self.feeder_spin.setSuffix(" mm")
        init_feeder = float(self.current_config.get("feeder_dia_mm") or 300.0)
        self.feeder_spin.setValue(init_feeder)
        form_layout.addRow("Feeder Pipe Diameter:", self.feeder_spin)
        layout.addWidget(form_frame)

        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 allow applying pipe edits to single object or entire series =====
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_single_btn = QPushButton("✔ Apply to This Object Only")
        save_single_btn.setStyleSheet("background-color: #00897b; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_single_btn.clicked.connect(lambda: self._on_save_clicked(scope="single"))
        btn_box.addWidget(save_single_btn)

        save_btn = QPushButton("✔ Apply to Entire Series")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff; padding: 8px 14px; font-weight: bold; border-radius: 4px;")
        save_btn.clicked.connect(lambda: self._on_save_clicked(scope="all"))
        btn_box.addWidget(save_btn)
        layout.addLayout(btn_box)
        # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====

    def _on_open_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=True)
            self.hide()
            if lib_dlg.exec_() == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening library: {e}")
            self.show()

    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync START | 16-11-2026 15:27 support single object or series scope for catchpit edits =====
    def _on_save_clicked(self, scope="single"):
        self.result_data = {
            "scope": scope,
            "category": "catchpit",
            "is_library_asset": False,
            "values": {
                "inside_length_m": self.len_spin.value(),
                "inside_width_m": self.wid_spin.value(),
                "wall_thickness_mm": self.thick_spin.value(),
                "sump_depth_m": self.sump_spin.value(),
                "grate_type": self.grate_combo.currentText(),
                "feeder_dia_mm": self.feeder_spin.value()
            },
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE single_edit_and_temp_remove_component_json_sync END | 16-11-2026 15:27 =====
# ===== VEDANT CHANGE comprehensive_drainage_component_edit_dialogs END | 05-11-2026 12:45 =====


class AssetQuickConfigDialog(QDialog):
    """Dynamic configuration dialog tailored for selected drainage library asset."""
    # ===== VEDANT CHANGE hud_edit_value_series_flow START | 04-11-2026 15:07 =====
    # Accept forced_scope to enforce series-wide updates when triggered from Edit button
    def __init__(self, asset, current_config=None, target_slot=None, parent=None, forced_scope=None):
        super().__init__(parent)
        self.asset = asset
        self.current_config = current_config or {}
        self.target_slot = target_slot
        self.forced_scope = forced_scope
        self.result_data = None
        self._init_ui()
    # ===== VEDANT CHANGE hud_edit_value_series_flow END | 04-11-2026 15:07 =====

    def _init_ui(self):
        asset_name = getattr(self.asset, 'name', str(self.asset.get('name', 'Asset') if isinstance(self.asset, dict) else 'Asset'))
        asset_id = getattr(self.asset, 'id', str(self.asset.get('id', '—') if isinstance(self.asset, dict) else '—'))
        category = getattr(self.asset, 'category', str(self.asset.get('category', '') if isinstance(self.asset, dict) else ''))
        standard = getattr(self.asset, 'standard', str(self.asset.get('standard', 'IRC / IS Standard') if isinstance(self.asset, dict) else 'IRC / IS Standard'))

        self.setWindowTitle(f"Configure: {asset_name}")
        self.setModal(True)
        self.setMinimumWidth(480)
        self.setStyleSheet("""
            QDialog {
                background-color: #0b1329;
                color: #ffffff;
                font-family: 'Segoe UI', Arial, sans-serif;
            }
            QLabel {
                color: #e0e6ed;
                font-size: 12px;
            }
            QDoubleSpinBox, QSpinBox, QComboBox, QLineEdit {
                background-color: #16213e;
                color: #ffffff;
                border: 1px solid #1f4068;
                border-radius: 4px;
                padding: 5px 8px;
                font-size: 13px;
                selection-background-color: #1a73e8;
            }
            QDoubleSpinBox:focus, QSpinBox:focus, QComboBox:focus {
                border: 1px solid #1a73e8;
            }
            QPushButton {
                border-radius: 4px;
                font-weight: 600;
                font-size: 13px;
                padding: 8px 16px;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 20, 20, 20)
        layout.setSpacing(14)

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_outer = QHBoxLayout(header)
        h_outer.setContentsMargins(10, 8, 10, 8)

        h_layout = QVBoxLayout()
        h_layout.setContentsMargins(0, 0, 0, 0)
        h_layout.setSpacing(4)

        tag_lbl = QLabel(f"<b>{category.upper()}</b>  •  {asset_id}")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px; letter-spacing: 0.5px;")
        h_layout.addWidget(tag_lbl)

        title_lbl = QLabel(asset_name)
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        title_lbl.setWordWrap(True)
        h_layout.addWidget(title_lbl)

        std_lbl = QLabel(f"Standard: {standard}")
        std_lbl.setStyleSheet("color: #8da4be; font-size: 11px;")
        h_layout.addWidget(std_lbl)
        h_outer.addLayout(h_layout, 1)

        # ===== VEDANT CHANGE direct_component_edit_and_open_assets_option START | 04-11-2026 16:42 =====
        # Small option on dialog box to open Assets Library if user needs to choose a different asset
        open_lib_btn = QPushButton("📦 Open Assets Library", header)
        open_lib_btn.setStyleSheet("""
            QPushButton {
                background-color: #1f4068;
                color: #e0e6ed;
                border: 1px solid #2b588e;
                border-radius: 4px;
                font-size: 11px;
                padding: 6px 12px;
                font-weight: 600;
            }
            QPushButton:hover {
                background-color: #1a73e8;
                color: #ffffff;
            }
        """)
        open_lib_btn.setToolTip("Browse and choose a different asset from Assets Library")
        open_lib_btn.clicked.connect(self._on_open_assets_library_clicked)
        h_outer.addWidget(open_lib_btn, 0, Qt.AlignVCenter | Qt.AlignRight)
        # ===== VEDANT CHANGE direct_component_edit_and_open_assets_option END | 04-11-2026 16:42 =====

        layout.addWidget(header)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(12)
        form_layout.setLabelAlignment(Qt.AlignLeft)

        self.inputs = {}
        cat_lower = category.lower()

        # VEDANT CHANGE saddle_actor_edit_and_json_save START | 08-12-2026 12:48 do not match Pipe Supports & Stands as pipe conduit
        if "pipe" in cat_lower and "support" not in cat_lower and "stand" not in cat_lower:
        # // VEDANT CHANGE saddle_actor_edit_and_json_save END | 08-12-2026 12:48
            self.inputs["internal_diameter_mm"] = QDoubleSpinBox()
            self.inputs["internal_diameter_mm"].setRange(150.0, 3500.0)
            self.inputs["internal_diameter_mm"].setSingleStep(50.0)
            self.inputs["internal_diameter_mm"].setSuffix(" mm")
            self.inputs["internal_diameter_mm"].setValue(float(self.current_config.get("internal_diameter_mm", 1200.0)))
            form_layout.addRow("Internal Diameter:", self.inputs["internal_diameter_mm"])

            self.inputs["wall_thickness_mm"] = QDoubleSpinBox()
            self.inputs["wall_thickness_mm"].setRange(10.0, 400.0)
            self.inputs["wall_thickness_mm"].setSingleStep(5.0)
            self.inputs["wall_thickness_mm"].setSuffix(" mm")
            self.inputs["wall_thickness_mm"].setValue(float(self.current_config.get("wall_thickness_mm", 100.0)))
            form_layout.addRow("Wall Thickness:", self.inputs["wall_thickness_mm"])

            self.inputs["segment_length_m"] = QDoubleSpinBox()
            self.inputs["segment_length_m"].setRange(0.5, 12.0)
            self.inputs["segment_length_m"].setSingleStep(0.5)
            self.inputs["segment_length_m"].setSuffix(" m")
            default_l = 2.5 if "rcc" in asset_name.lower() else (6.0 if any(k in asset_name.lower() for k in ["steel", "hdpe", "pvc"]) else 2.5)
            self.inputs["segment_length_m"].setValue(float(self.current_config.get("segment_length_m", default_l)))
            form_layout.addRow("Segment Length:", self.inputs["segment_length_m"])

            # VEDANT CHANGE single_dialog_is_branch_and_no_material START | 09-12-2026 10:28 remove Material field, remove Dialog 2/3, and add Is Branch + Main Pipe dropdown
            # VEDANT CHANGE design_pipeline_have_digging_checkbox START | 30-11-2026 11:10 add Pipeline Name and Target Pipelayer (design without digging) when placing new pipe
            if self.target_slot is None or isinstance(self.target_slot, bool):
                required_pipeline_type = self._get_pipeline_type_for_category(category)

                self.inputs["pipeline_name"] = QLineEdit()
                self.inputs["pipeline_name"].setPlaceholderText("Enter pipeline name (e.g., Main Storm Line)")
                self.inputs["pipeline_name"].setText(str(self.current_config.get("pipeline_name", "Pipeline 1")))
                form_layout.addRow("Pipeline Name:", self.inputs["pipeline_name"])

                self.inputs["target_pipelayer"] = QComboBox()
                matching_layers = self._populate_design_draw_pipelayers(self.inputs["target_pipelayer"], required_pipeline_type)
                if not matching_layers and required_pipeline_type:
                    from PyQt5.QtWidgets import QMessageBox
                    msg = QMessageBox(self)
                    msg.setIcon(QMessageBox.Warning)
                    msg.setWindowTitle("No Matching Pipelayer Found")
                    msg.setText(f"No {required_pipeline_type} Pipelayer exists for this worksheet.")
                    msg.setInformativeText(
                        f"To create a {required_pipeline_type} pipeline, you need a pipelayer with pipeline type '{required_pipeline_type}'.\n\n"
                        f"Steps to create:\n"
                        f"1. Close this dialog\n"
                        f"2. Click 'New Design Layer' or 'New Layer' in the main toolbar\n"
                        f"3. Select 'Pipeline' checkbox\n"
                        f"4. Select 'Urban' radio button\n"
                        f"5. Select '{required_pipeline_type}' from Pipeline Category dropdown\n"
                        f"6. Enter layer name and click OK\n"
                        f"7. Return here and select the new pipelayer"
                    )
                    msg.setStandardButtons(QMessageBox.Ok)
                    msg.exec_()
                form_layout.addRow("Target Pipelayer:", self.inputs["target_pipelayer"])

                # Is Branch checkbox + Main Pipe dropdown (shows all pipelines inside selected Target Pipelayer)
                self.inputs["is_branch"] = QCheckBox("Is Branch Pipe")
                self.inputs["is_branch"].setChecked(bool(self.current_config.get("is_branch", False)))
                form_layout.addRow("Branch Option:", self.inputs["is_branch"])

                self._parent_pipe_label = QLabel("Main Pipe:")
                self.inputs["parent_pipeline"] = QComboBox()
                form_layout.addRow(self._parent_pipe_label, self.inputs["parent_pipeline"])

                def _refresh_parent_pipelines():
                    cb = self.inputs["parent_pipeline"]
                    cb.clear()
                    tp_data = self.inputs["target_pipelayer"].currentData()
                    tp_path = tp_data.get("layer_path") if isinstance(tp_data, dict) else ""
                    found_pipes = []
                    if tp_path and os.path.exists(tp_path):
                        tp_json = os.path.join(tp_path, "pipeline_material_config.json")
                        if os.path.exists(tp_json) and os.path.getsize(tp_json) > 0:
                            try:
                                import json as _jp
                                with open(tp_json, "r", encoding="utf-8") as _pf:
                                    _d = _jp.load(_pf)
                                if isinstance(_d, dict):
                                    for _c in (_d.get("pipe_connections") or []):
                                        if isinstance(_c, dict) and (_c.get("pipeline_name") or _c.get("asset_name")):
                                            _pn = str(_c.get("pipeline_name") or _c.get("asset_name")).strip()
                                            if _pn and not any(x[0] == _pn for x in found_pipes):
                                                found_pipes.append((_pn, _c.get("id", "")))
                                    _dc_l = _d.get("drainage_culvert")
                                    if isinstance(_dc_l, dict):
                                        _dc_l = [_dc_l]
                                    if isinstance(_dc_l, list):
                                        for _dc in _dc_l:
                                            if isinstance(_dc, dict):
                                                _dn = str(_dc.get("pipeline_name") or _dc.get("asset_name") or "").strip()
                                                if _dn and not any(x[0] == _dn for x in found_pipes):
                                                    found_pipes.append((_dn, _dc.get("asset_id") or _dc.get("id") or ""))
                            except Exception:
                                pass
                    if found_pipes:
                        for _pn, _pid in found_pipes:
                            cb.addItem(_pn, {"id": _pid, "name": _pn})
                    else:
                        cb.addItem("No Pipeline in Selected Pipelayer", None)

                def _on_is_branch_toggled(checked):
                    self._parent_pipe_label.setVisible(bool(checked))
                    self.inputs["parent_pipeline"].setVisible(bool(checked))
                    if checked:
                        _refresh_parent_pipelines()

                self.inputs["is_branch"].toggled.connect(_on_is_branch_toggled)
                self.inputs["target_pipelayer"].currentIndexChanged.connect(lambda _idx: _refresh_parent_pipelines())
                _refresh_parent_pipelines()
                _on_is_branch_toggled(self.inputs["is_branch"].isChecked())
            # // VEDANT CHANGE single_dialog_is_branch_and_no_material END | 09-12-2026 10:28
            # // VEDANT CHANGE design_pipeline_have_digging_checkbox END | 30-11-2026 11:10

        elif "manhole" in cat_lower or "chamber" in cat_lower:
            is_cyl = any(w in asset_name.lower() for w in ["cylindrical", "circular"])
            if is_cyl:
                self.inputs["chamber_diameter_m"] = QDoubleSpinBox()
                self.inputs["chamber_diameter_m"].setRange(0.8, 5.0)
                self.inputs["chamber_diameter_m"].setSingleStep(0.1)
                self.inputs["chamber_diameter_m"].setSuffix(" m")
                self.inputs["chamber_diameter_m"].setValue(float(self.current_config.get("chamber_diameter_m", 1.5)))
                form_layout.addRow("Chamber Diameter:", self.inputs["chamber_diameter_m"])
            else:
                self.inputs["chamber_length_m"] = QDoubleSpinBox()
                self.inputs["chamber_length_m"].setRange(0.8, 5.0)
                self.inputs["chamber_length_m"].setSingleStep(0.1)
                self.inputs["chamber_length_m"].setSuffix(" m")
                self.inputs["chamber_length_m"].setValue(float(self.current_config.get("chamber_length_m", 1.5)))
                form_layout.addRow("Chamber Length:", self.inputs["chamber_length_m"])

                self.inputs["chamber_width_m"] = QDoubleSpinBox()
                self.inputs["chamber_width_m"].setRange(0.8, 4.0)
                self.inputs["chamber_width_m"].setSingleStep(0.1)
                self.inputs["chamber_width_m"].setSuffix(" m")
                self.inputs["chamber_width_m"].setValue(float(self.current_config.get("chamber_width_m", 1.2)))
                form_layout.addRow("Chamber Width:", self.inputs["chamber_width_m"])

            self.inputs["sump_depth_m"] = QDoubleSpinBox()
            self.inputs["sump_depth_m"].setRange(0.0, 2.0)
            self.inputs["sump_depth_m"].setSingleStep(0.05)
            self.inputs["sump_depth_m"].setSuffix(" m")
            self.inputs["sump_depth_m"].setValue(float(self.current_config.get("sump_depth_m", 0.3)))
            form_layout.addRow("Sump Depth:", self.inputs["sump_depth_m"])

            self.inputs["wall_thickness_mm"] = QDoubleSpinBox()
            self.inputs["wall_thickness_mm"].setRange(50.0, 500.0)
            self.inputs["wall_thickness_mm"].setSingleStep(10.0)
            self.inputs["wall_thickness_mm"].setSuffix(" mm")
            self.inputs["wall_thickness_mm"].setValue(float(self.current_config.get("wall_thickness_mm", 200.0)))
            form_layout.addRow("Wall Thickness:", self.inputs["wall_thickness_mm"])

            self.inputs["cover_class"] = QComboBox()
            self.inputs["cover_class"].addItems(["Class D400", "Class C250", "Class B125"])
            form_layout.addRow("Cover Class:", self.inputs["cover_class"])

        elif "inlet" in cat_lower or "mouth" in cat_lower:
            self.inputs["grate_length_mm"] = QDoubleSpinBox()
            self.inputs["grate_length_mm"].setRange(200.0, 2000.0)
            self.inputs["grate_length_mm"].setSingleStep(50.0)
            self.inputs["grate_length_mm"].setSuffix(" mm")
            self.inputs["grate_length_mm"].setValue(float(self.current_config.get("grate_length_mm", 600.0)))
            form_layout.addRow("Grate Length:", self.inputs["grate_length_mm"])

            self.inputs["grate_width_mm"] = QDoubleSpinBox()
            self.inputs["grate_width_mm"].setRange(150.0, 1500.0)
            self.inputs["grate_width_mm"].setSingleStep(50.0)
            self.inputs["grate_width_mm"].setSuffix(" mm")
            self.inputs["grate_width_mm"].setValue(float(self.current_config.get("grate_width_mm", 450.0)))
            form_layout.addRow("Grate Width:", self.inputs["grate_width_mm"])

            self.inputs["chute_dia_mm"] = QDoubleSpinBox()
            self.inputs["chute_dia_mm"].setRange(100.0, 600.0)
            self.inputs["chute_dia_mm"].setSingleStep(25.0)
            self.inputs["chute_dia_mm"].setSuffix(" mm")
            self.inputs["chute_dia_mm"].setValue(float(self.current_config.get("chute_dia_mm", 250.0)))
            form_layout.addRow("Drop Chute Dia:", self.inputs["chute_dia_mm"])

            self.inputs["open_ratio_pct"] = QDoubleSpinBox()
            self.inputs["open_ratio_pct"].setRange(20.0, 95.0)
            self.inputs["open_ratio_pct"].setSingleStep(5.0)
            self.inputs["open_ratio_pct"].setSuffix(" %")
            self.inputs["open_ratio_pct"].setValue(float(self.current_config.get("open_ratio_pct", 65.0)))
            form_layout.addRow("Open Area Ratio:", self.inputs["open_ratio_pct"])

        elif "bedding" in cat_lower or "foundation" in cat_lower:
            self.inputs["bedding_thickness_m"] = QDoubleSpinBox()
            self.inputs["bedding_thickness_m"].setRange(0.05, 1.0)
            self.inputs["bedding_thickness_m"].setSingleStep(0.05)
            self.inputs["bedding_thickness_m"].setSuffix(" m")
            self.inputs["bedding_thickness_m"].setValue(float(self.current_config.get("bedding_thickness_m", 0.15)))
            form_layout.addRow("Bedding Thickness:", self.inputs["bedding_thickness_m"])

            self.inputs["bedding_width_m"] = QDoubleSpinBox()
            self.inputs["bedding_width_m"].setRange(0.5, 5.0)
            self.inputs["bedding_width_m"].setSingleStep(0.1)
            self.inputs["bedding_width_m"].setSuffix(" m")
            self.inputs["bedding_width_m"].setValue(float(self.current_config.get("bedding_width_m", 1.6)))
            form_layout.addRow("Bedding Width:", self.inputs["bedding_width_m"])

            self.inputs["concrete_mix"] = QComboBox()
            self.inputs["concrete_mix"].addItems(["M15 Concrete Cradle", "M20 Concrete Cradle", "Granular Cushion Type B"])
            form_layout.addRow("Material Type:", self.inputs["concrete_mix"])

        # VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 add config fields for Pipe Supports & Stands
        elif "support" in cat_lower or "stand" in cat_lower:
            self.inputs["internal_diameter_mm"] = QDoubleSpinBox()
            self.inputs["internal_diameter_mm"].setRange(100.0, 2400.0)
            self.inputs["internal_diameter_mm"].setSingleStep(50.0)
            self.inputs["internal_diameter_mm"].setSuffix(" mm")
            self.inputs["internal_diameter_mm"].setValue(float(self.current_config.get("internal_diameter_mm", 400.0)))
            form_layout.addRow("Supported Pipe Dia:", self.inputs["internal_diameter_mm"])

            self.inputs["stand_height_m"] = QDoubleSpinBox()
            self.inputs["stand_height_m"].setRange(0.15, 3.0)
            self.inputs["stand_height_m"].setSingleStep(0.05)
            self.inputs["stand_height_m"].setSuffix(" m")
            self.inputs["stand_height_m"].setValue(float(self.current_config.get("stand_height_m", 0.55)))
            form_layout.addRow("Stand Height:", self.inputs["stand_height_m"])

            self.inputs["base_width_m"] = QDoubleSpinBox()
            self.inputs["base_width_m"].setRange(0.20, 1.50)
            self.inputs["base_width_m"].setSingleStep(0.05)
            self.inputs["base_width_m"].setSuffix(" m")
            self.inputs["base_width_m"].setValue(float(self.current_config.get("base_width_m", 0.40)))
            form_layout.addRow("Base Plate Width:", self.inputs["base_width_m"])

            self.inputs["material"] = QComboBox()
            self.inputs["material"].addItems([
                "Hot-Dip Galvanized Steel (IS 2062)",
                "Stainless Steel (SS 304 / 316)",
                "Epoxy Coated Mild Steel"
            ])
            form_layout.addRow("Stand Material:", self.inputs["material"])
        # // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05

        elif "chute" in cat_lower or "outfall" in cat_lower:
            self.inputs["chute_width_m"] = QDoubleSpinBox()
            self.inputs["chute_width_m"].setRange(0.3, 4.0)
            self.inputs["chute_width_m"].setSingleStep(0.1)
            self.inputs["chute_width_m"].setSuffix(" m")
            self.inputs["chute_width_m"].setValue(float(self.current_config.get("chute_width_m", 0.8)))
            form_layout.addRow("Channel Width:", self.inputs["chute_width_m"])

            self.inputs["drop_depth_m"] = QDoubleSpinBox()
            self.inputs["drop_depth_m"].setRange(0.3, 5.0)
            self.inputs["drop_depth_m"].setSingleStep(0.1)
            self.inputs["drop_depth_m"].setSuffix(" m")
            self.inputs["drop_depth_m"].setValue(float(self.current_config.get("drop_depth_m", 1.2)))
            form_layout.addRow("Drop / Dissipator Depth:", self.inputs["drop_depth_m"])

            self.inputs["apron_length_m"] = QDoubleSpinBox()
            self.inputs["apron_length_m"].setRange(0.5, 10.0)
            self.inputs["apron_length_m"].setSingleStep(0.5)
            self.inputs["apron_length_m"].setSuffix(" m")
            self.inputs["apron_length_m"].setValue(float(self.current_config.get("apron_length_m", 2.0)))
            form_layout.addRow("Apron Length:", self.inputs["apron_length_m"])

        else:
            self.inputs["width_m"] = QDoubleSpinBox()
            self.inputs["width_m"].setRange(0.1, 10.0)
            self.inputs["width_m"].setSingleStep(0.1)
            self.inputs["width_m"].setSuffix(" m")
            self.inputs["width_m"].setValue(float(self.current_config.get("width_m", 1.0)))
            form_layout.addRow("Width / Footprint:", self.inputs["width_m"])

            self.inputs["height_m"] = QDoubleSpinBox()
            self.inputs["height_m"].setRange(0.1, 25.0)
            self.inputs["height_m"].setSingleStep(0.5)
            self.inputs["height_m"].setSuffix(" m")
            self.inputs["height_m"].setValue(float(self.current_config.get("height_m", 1.2 if "barrier" in asset_name.lower() else (9.0 if "pole" in asset_name.lower() else 0.5))))
            form_layout.addRow("Height / Clearance:", self.inputs["height_m"])

            self.inputs["spacing_m"] = QDoubleSpinBox()
            self.inputs["spacing_m"].setRange(1.0, 100.0)
            self.inputs["spacing_m"].setSingleStep(5.0)
            self.inputs["spacing_m"].setSuffix(" m")
            self.inputs["spacing_m"].setValue(float(self.current_config.get("spacing_m", 15.0)))
            form_layout.addRow("Interval Spacing:", self.inputs["spacing_m"])

        layout.addWidget(form_frame)

        btn_box = QHBoxLayout()
        btn_box.setSpacing(10)

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        save_btn = QPushButton("✔  Save & Configure")
        save_btn.setStyleSheet("background-color: #1a73e8; color: #ffffff;")
        save_btn.clicked.connect(self._on_save_clicked)
        btn_box.addWidget(save_btn)

        layout.addLayout(btn_box)

    # VEDANT CHANGE design_pipeline_have_digging_checkbox START | 30-11-2026 11:10 list only Design pipelayers without Have Digging
    # VEDANT CHANGE pipeline_type_filter_target_pipelayer START | 08-12-2026 18:00 filter target pipelayer by pipeline_type matching asset category
    def _get_pipeline_type_for_category(self, category):
        """Map asset category to pipeline_type value."""
        mapping = {
            "Water Pipes": "Water Supply",
            "Gas Pipes": "Gas Distribution",
            "Optical Fiber & Telecom Pipes": "Optical Fiber / Telecom",
            "Sewer & Waste Pipes": "Sewer / Wastewater",
            # VEDANT CHANGE stormwater_drainage_pipes_utility START | 09-12-2026 12:20 map Stormwater / Drainage Pipes category to pipeline_type
            "Stormwater / Drainage Pipes": "Stormwater / Drainage",
            # VEDANT CHANGE stormwater_drainage_pipes_utility END | 09-12-2026 12:20
        }
        return mapping.get(category, "")

    def _populate_design_draw_pipelayers(self, combo, required_pipeline_type=None):
        import os, json
        combo.clear()
        p = self.parent()
        while p and not (hasattr(p, 'WORKSHEETS_BASE_DIR') and hasattr(p, 'current_worksheet_name')):
            p = getattr(p, 'parent', lambda: None)()
        ws_dir = None
        if p and getattr(p, 'WORKSHEETS_BASE_DIR', None) and getattr(p, 'current_worksheet_name', None):
            ws_dir = os.path.join(p.WORKSHEETS_BASE_DIR, p.current_worksheet_name)
        # VEDANT CHANGE design_pipeline_have_digging_checkbox START | 30-11-2026 11:20 scan pipeline (and designs fallback) for Design pipelayers without Have Digging
        seen_paths = set()
        matching_layers = []
        if ws_dir:
            for sub_name in ("pipeline", "designs"):
                sub_dir = os.path.join(ws_dir, sub_name)
                if not os.path.exists(sub_dir):
                    continue
                for lyr_name in sorted(os.listdir(sub_dir)):
                    lyr_path = os.path.join(sub_dir, lyr_name)
                    if not os.path.isdir(lyr_path) or lyr_path in seen_paths:
                        continue
                    seen_paths.add(lyr_path)
                    meta = {}
                    for cfg_name in ("pipeline_material_config.json", "design_layer_config.txt"):
                        cp = os.path.join(lyr_path, cfg_name)
                        if os.path.exists(cp):
                            try:
                                with open(cp, "r", encoding="utf-8") as f:
                                    d = json.load(f)
                                if isinstance(d, dict):
                                    meta.update(d)
                            except Exception:
                                pass
                    if not meta.get("is_pipeline"):
                        continue
                    # VEDANT CHANGE urban_reference_target_pipelayer START | 01-12-2026 11:42 show Urban (and Design) reference pipelayers in Target Pipelayer dropdown while keeping Highway excluded
                    dom = str(meta.get("pipeline_domain", "")).strip().lower()
                    ptype = str(meta.get("pipeline_type", "")).strip().lower()
                    ref_mode = str(meta.get("pipeline_reference_mode", "")).strip().lower()
                    is_urban_or_design = (dom == "urban" or ptype == "urban" or ref_mode in ("urban", "design_draw_pipeline", "design_digging"))
                    if not is_urban_or_design:
                        continue
                    # VEDANT CHANGE pipeline_type_filter_target_pipelayer START | 08-12-2026 18:00 filter by required pipeline_type
                    if required_pipeline_type:
                        layer_pipeline_type = str(meta.get("pipeline_type", "")).strip()
                        if layer_pipeline_type.lower() != required_pipeline_type.lower():
                            continue
                    # VEDANT CHANGE pipeline_type_filter_target_pipelayer END | 08-12-2026 18:00
                    matching_layers.append((lyr_name, lyr_path))
                    combo.addItem(lyr_name, {"layer_name": lyr_name, "layer_path": lyr_path})
                    # // VEDANT CHANGE urban_reference_target_pipelayer END | 01-12-2026 11:42
        # // VEDANT CHANGE design_pipeline_have_digging_checkbox END | 30-11-2026 11:20
        if combo.count() == 0:
            if required_pipeline_type:
                combo.addItem(f"No {required_pipeline_type} Pipelayer Available", None)
            else:
                combo.addItem("No Urban Pipelayer Available", None)
        return matching_layers
    # VEDANT CHANGE pipeline_type_filter_target_pipelayer END | 08-12-2026 18:00
    # // VEDANT CHANGE design_pipeline_have_digging_checkbox END | 30-11-2026 11:10

    def _collect_values(self):
        vals = {}
        for k, w in self.inputs.items():
            if isinstance(w, (QDoubleSpinBox, QSpinBox)):
                vals[k] = w.value()
            elif isinstance(w, QCheckBox):
                vals[k] = w.isChecked()
            elif isinstance(w, QComboBox):
                if k == "target_pipelayer":
                    vals[k] = w.currentData()
                elif k == "parent_pipeline":
                    vals[k] = w.currentText()
                    vals["parent_pipeline_data"] = w.currentData()
                else:
                    vals[k] = w.currentText()
            elif isinstance(w, QLineEdit):
                vals[k] = w.text()
        if "material" not in vals:
            vals["material"] = str(
                getattr(self.asset, "material", None)
                or (self.asset.get("material") if isinstance(self.asset, dict) else None)
                or self.current_config.get("material", "Reinforced Concrete (RCC - IS 458)")
            )
        if not vals.get("is_branch"):
            vals.pop("parent_pipeline", None)
            vals.pop("parent_pipeline_data", None)
        return vals

    # ===== VEDANT CHANGE direct_component_edit_and_open_assets_option START | 04-11-2026 16:42 =====
    # Open Assets Library dialog if user clicks the option to choose a different asset
    def _on_open_assets_library_clicked(self):
        try:
            from assetslibrary import DrainageAssetsLibraryDialog
            lib_dlg = DrainageAssetsLibraryDialog(parent=self)
            # VEDANT CHANGE design_pipeline_have_digging_checkbox START | 30-11-2026 11:40 only set edit_mode when target_slot is a real actor
            has_real_slot = not (self.target_slot is None or isinstance(self.target_slot, bool))
            if hasattr(lib_dlg, 'set_target_slot'):
                lib_dlg.set_target_slot(self.target_slot, is_edit_mode=has_real_slot)
            elif hasattr(lib_dlg, 'target_slot'):
                lib_dlg.target_slot = self.target_slot
                lib_dlg.is_edit_mode = has_real_slot
            # // VEDANT CHANGE design_pipeline_have_digging_checkbox END | 30-11-2026 11:40

            self.hide()
            res = lib_dlg.exec_()
            if res == QDialog.Accepted and getattr(lib_dlg, 'config_result', None):
                self.result_data = lib_dlg.config_result
                self.accept()
                return
            self.show()
        except Exception as e:
            print(f"Error opening assets library: {e}")
            self.show()
    # ===== VEDANT CHANGE direct_component_edit_and_open_assets_option END | 04-11-2026 16:42 =====

    # ===== VEDANT CHANGE hud_edit_value_series_flow START | 04-11-2026 15:07 =====
    # If forced_scope is set (e.g. 'all' from Edit button), directly apply to all objects in series without prompt
    def _on_save_clicked(self):
        values = self._collect_values()

        if self.forced_scope:
            scope = self.forced_scope
        else:
            # VEDANT CHANGE pipeline_line_draw_scope_option START | 30-11-2026 10:38 show Draw Pipeline option when adding new pipe from Assets Library without affecting existing edit scope
            cat_str = str(getattr(self.asset, 'category', '') or (self.asset.get('category', '') if isinstance(self.asset, dict) else '')).lower()
            is_new_pipe_from_library = ((self.target_slot is None or isinstance(self.target_slot, bool)) and "pipe" in cat_str)
            msg = QMessageBox(self)
            msg.setWindowTitle("Apply Configuration Scope")
            if is_new_pipe_from_library:
                msg.setText("<b>Draw a new pipeline on the 3D design?</b>")
                msg.setInformativeText(
                    "• <b>Draw Pipeline</b>: Activates the cursor to draw the pipeline line on the 3D design and form the pipeline when you click Stop."
                )
                btn_draw = msg.addButton("Draw Pipeline", QMessageBox.YesRole)
                btn_cancel = msg.addButton("Cancel", QMessageBox.RejectRole)
                btn_draw.setStyleSheet("background-color: #0ea5e9; color: white; padding: 6px 14px; font-weight: bold; border-radius: 4px;")
                btn_cancel.setStyleSheet("background-color: #444; color: white; padding: 6px 12px; border-radius: 4px;")
                msg.exec_()
                clicked = msg.clickedButton()
                if clicked != btn_draw:
                    return
                if not values.get("target_pipelayer"):
                    QMessageBox.warning(self, "No Target Pipelayer", "Please create a Design Pipelayer (without 'Have Digging') first to store this pipeline.")
                    QMessageBox.warning(self, "No Target Pipelayer", "Please create an Urban or Design Pipelayer first to store this pipeline.")
                    return
                if not str(values.get("pipeline_name", "")).strip():
                    values["pipeline_name"] = "Pipeline 1"
                # VEDANT CHANGE prevent_duplicate_pipeline_name START | 08-12-2026 12:26 block duplicate pipeline name in target pipelayer
                _p_name_new = str(values.get("pipeline_name", "")).strip()
                _tp_dict = values.get("target_pipelayer") if isinstance(values.get("target_pipelayer"), dict) else {}
                _tp_path = str(_tp_dict.get("layer_path") or "").strip()
                if _tp_path and os.path.exists(_tp_path):
                    _tp_json = os.path.join(_tp_path, "pipeline_material_config.json")
                    if os.path.exists(_tp_json) and os.path.getsize(_tp_json) > 0:
                        try:
                            import json as _json_dup
                            with open(_tp_json, "r", encoding="utf-8") as _pf:
                                _tp_data = _json_dup.load(_pf)
                            if isinstance(_tp_data, dict):
                                _existing_names = set()
                                for _c in (_tp_data.get("pipe_connections") or []):
                                    if isinstance(_c, dict) and _c.get("pipeline_name"):
                                        _existing_names.add(str(_c["pipeline_name"]).strip().lower())
                                _dc_list = _tp_data.get("drainage_culvert")
                                if isinstance(_dc_list, dict):
                                    _dc_list = [_dc_list]
                                if isinstance(_dc_list, list):
                                    for _dc in _dc_list:
                                        if isinstance(_dc, dict):
                                            _dn = _dc.get("pipeline_name") or _dc.get("asset_name")
                                            if _dn:
                                                _existing_names.add(str(_dn).strip().lower())
                                if _p_name_new.lower() in _existing_names:
                                    QMessageBox.warning(
                                        self,
                                        "Duplicate Pipeline Name",
                                        f"Pipeline name '{_p_name_new}' already exists in '{_tp_dict.get('layer_name', 'selected pipelayer')}'.\n"
                                        "Please enter a different pipeline name."
                                    )
                                    return
                        except Exception:
                            pass
                # // VEDANT CHANGE prevent_duplicate_pipeline_name END | 08-12-2026 12:26
                scope = "place_pipeline"
            else:
                msg.setText("<b>Apply configuration to all similar connected objects or only this object?</b>")
                msg.setInformativeText(
                    "• <b>Apply to All Similar</b>: Updates the default design parameters for all connected components of this category.<br>"
                    "• <b>Only This Object</b>: Keeps other objects unchanged and applies this configuration only to this individual component."
                )
                btn_all = msg.addButton("Apply to All Similar", QMessageBox.YesRole)
                btn_single = msg.addButton("Only This Object", QMessageBox.NoRole)
                btn_cancel = msg.addButton("Cancel", QMessageBox.RejectRole)

                btn_all.setStyleSheet("background-color: #1a73e8; color: white; padding: 6px 12px; font-weight: bold; border-radius: 4px;")
                btn_single.setStyleSheet("background-color: #00897b; color: white; padding: 6px 12px; font-weight: bold; border-radius: 4px;")
                btn_cancel.setStyleSheet("background-color: #444; color: white; border-radius: 4px;")

                msg.exec_()
                clicked = msg.clickedButton()
                if clicked == btn_cancel:
                    return

                scope = "all" if clicked == btn_all else "single"
            # // VEDANT CHANGE pipeline_line_draw_scope_option END | 30-11-2026 10:31

        self.result_data = {
            "scope": scope,
            "values": values,
            "asset": self.asset,
            "slot": self.target_slot
        }
        self.accept()
    # ===== VEDANT CHANGE hud_edit_value_series_flow END | 04-11-2026 15:07 =====
# ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift END | 04-11-2026 10:48 =====


# ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 16:35 simplified dialog and dynamic lane selection =====
class AddDrainageSystemDialog(QDialog):
    """
    Simplified direct placement dialog for standard drainage and pipeline systems.
    Prompts user for available target pipelayer, chainage range, pipe type, and 
    2-field road placement (Side of Road -> Left/Right vs Below Lane -> Available Lanes / No Lane Available).
    All engineering dimensions and specifications default automatically according to IRC / MoRTH standards.
    """
    def __init__(self, asset_data, parent=None):
        super().__init__(parent)
        self.asset_data = asset_data or {}
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        aid = str(self.asset_data.get("id", ""))
        aname = str(self.asset_data.get("name", "Drainage System"))

        self.setWindowTitle(f"Add to Design: {aname}")
        self.setModal(True)
        self.resize(580, 480)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; font-weight: 500; }
            QDoubleSpinBox, QSpinBox, QLineEdit {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 5px; padding: 6px 8px; font-size: 13px;
            }
            QDoubleSpinBox:focus, QSpinBox:focus, QLineEdit:focus {
                border-color: #3b82f6;
            }
            QComboBox {
                background-color: #16213e; color: #ffffff; border: 1px solid #2563eb;
                border-radius: 5px; padding: 6px 10px; font-size: 13px; min-height: 26px;
            }
            QComboBox:hover { border-color: #38bdf8; background-color: #1a2744; }
            QComboBox:disabled {
                background-color: #0d162b; color: #64748b; border-color: #1e293b;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding; subcontrol-position: top right;
                width: 26px; border-left: 1px solid #1e3a5f;
                border-top-right-radius: 5px; border-bottom-right-radius: 5px;
                background-color: #0f1c3f;
            }
            QComboBox QAbstractItemView {
                background-color: #0d1b38; color: #ffffff;
                selection-background-color: #2563eb; selection-color: #ffffff;
                border: 1px solid #2563eb; border-radius: 4px; padding: 4px;
            }
            QGroupBox {
                border: 1px solid #1e3a5f; border-radius: 8px;
                margin-top: 14px; padding-top: 14px; font-weight: bold; color: #38bdf8;
            }
            QGroupBox::title {
                subcontrol-origin: margin; subcontrol-position: top left;
                left: 12px; padding: 0 4px;
            }
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #2563eb, stop:1 #1d4ed8);
                color: #ffffff; font-weight: bold; border-radius: 6px; padding: 10px 20px; font-size: 13px; border: none;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #3b82f6, stop:1 #2563eb);
            }
            QPushButton#cancel_btn {
                background: #334155; color: #cbd5e1;
            }
            QPushButton#cancel_btn:hover {
                background: #475569; color: #ffffff;
            }
        """)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(20, 18, 20, 18)
        layout.setSpacing(12)

        # Header Banner
        hdr_w = QWidget()
        hdr_w.setStyleSheet("background: #111e3b; border-radius: 8px; padding: 10px; border: 1px solid #1d4ed8;")
        hdr_l = QVBoxLayout(hdr_w)
        hdr_l.setContentsMargins(12, 8, 12, 8)
        hdr_l.setSpacing(3)

        title_lbl = QLabel(f"🌐 {aname}")
        title_lbl.setStyleSheet("font-size: 14px; font-weight: bold; color: #60a5fa;")
        hdr_l.addWidget(title_lbl)

        sub_desc = QLabel(f"Category: {self.asset_data.get('category', 'Drainage Systems')} | Standard: {self.asset_data.get('standard', 'IRC / MoRTH')}")
        sub_desc.setStyleSheet("font-size: 11px; color: #94a3b8;")
        hdr_l.addWidget(sub_desc)
        layout.addWidget(hdr_w)

        # Locate existing pipeline layers and road design info from parent viewer
        viewer = self.parent()
        while viewer and not hasattr(viewer, 'current_worksheet_name') and not hasattr(viewer, 'WORKSHEETS_BASE_DIR'):
            viewer = getattr(viewer, 'parent', lambda: None)()
        self.viewer = viewer

        # ===== VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet START | 18-11-2026 14:47 do not hardcode pipelayer1 or pipelayer2, show only worksheet layers =====
        avail_pipelayers = []
        default_pipelayer = ""
        ws_name = getattr(viewer, 'current_worksheet_name', '') if viewer else ''
        base_dir = getattr(viewer, 'WORKSHEETS_BASE_DIR', '') if viewer else ''
        user_id = str(getattr(viewer, 'current_user_id', '126158')) if viewer else '126158'

        pipe_dir_cand = []
        if base_dir and ws_name:
            pipe_dir_cand.append(os.path.join(base_dir, ws_name, "pipeline"))
            pipe_dir_cand.append(os.path.join(base_dir, ws_name, "pipelines"))
        if ws_name:
            pipe_dir_cand.append(os.path.join(r"C:\3D_Tool\user", user_id, "road", ws_name, "pipeline"))
            pipe_dir_cand.append(os.path.join(r"C:\3D_Tool\user", user_id, "road", ws_name, "pipelines"))

        for pd in pipe_dir_cand:
            if os.path.exists(pd):
                try:
                    for d in os.listdir(pd):
                        sub_p = os.path.join(pd, d)
                        if os.path.isdir(sub_p) and d not in avail_pipelayers:
                            avail_pipelayers.append(d)
                except Exception:
                    pass

        # Also discover direct pipeline folders in worksheet root containing pipeline_material_config.json
        if base_dir and ws_name:
            ws_root = os.path.join(base_dir, ws_name)
            if os.path.exists(ws_root):
                try:
                    for d in os.listdir(ws_root):
                        sub_p = os.path.join(ws_root, d)
                        if os.path.isdir(sub_p) and d not in ["designs", "construction", "merger", "measurements", "pipeline", "pipelines"]:
                            if os.path.exists(os.path.join(sub_p, "pipeline_material_config.json")) or "pipe" in d.lower():
                                if d not in avail_pipelayers:
                                    avail_pipelayers.append(d)
                except Exception:
                    pass

        # Sort pipelayers naturally
        def _sort_key(name):
            import re
            m = re.search(r'\d+', name)
            return (int(m.group()) if m else 999, name)
        avail_pipelayers.sort(key=_sort_key)
        self.avail_pipelayers = avail_pipelayers

        cur_layer_name = str(getattr(viewer, 'current_layer_name', '') or getattr(viewer, 'current_pipeline_layer_name', ''))
        if cur_layer_name and cur_layer_name in avail_pipelayers:
            default_pipelayer = cur_layer_name
        elif avail_pipelayers:
            default_pipelayer = avail_pipelayers[0]
        else:
            default_pipelayer = ""
        # // VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet END | 18-11-2026 14:47

        # Scan road length and available lanes
        self.road_start_km, self.road_end_km, road_start_ch, max_road_ch, available_lanes = self._scan_road_design_lanes_and_length(viewer)
        self.available_lanes = available_lanes

        # Group 1: Pipeline Layer & Scope
        grp_align = QGroupBox("1. Target Pipeline Layer & Chainage Scope")
        f_align = QFormLayout(grp_align)
        f_align.setContentsMargins(14, 16, 14, 14)
        f_align.setSpacing(10)

        # ===== VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet START | 18-11-2026 14:47 populate strictly available pipelayers or disable if none =====
        # Target Pipelayer (strictly available pipelayers dropdown)
        self.cmb_pipelayer = QComboBox()
        self.cmb_pipelayer.setEditable(False)
        if avail_pipelayers:
            for pl in avail_pipelayers:
                self.cmb_pipelayer.addItem(pl)
            idx = self.cmb_pipelayer.findText(default_pipelayer)
            if idx >= 0:
                self.cmb_pipelayer.setCurrentIndex(idx)
        else:
            self.cmb_pipelayer.addItem("No Pipeline Layer Available")
            self.cmb_pipelayer.setEnabled(False)
        f_align.addRow("Target Pipelayer:", self.cmb_pipelayer)
        # // VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet END | 18-11-2026 14:47

        # Chainage range
        ch_box = QHBoxLayout()
        self.spn_from_ch = QDoubleSpinBox()
        self.spn_from_ch.setRange(0.0, 500000.0)
        self.spn_from_ch.setDecimals(1)
        self.spn_from_ch.setSingleStep(10.0)
        self.spn_from_ch.setValue(road_start_ch)
        self.spn_from_ch.setSuffix(" m")

        self.spn_to_ch = QDoubleSpinBox()
        self.spn_to_ch.setRange(0.0, 500000.0)
        self.spn_to_ch.setDecimals(1)
        self.spn_to_ch.setSingleStep(10.0)
        def_to = max_road_ch if max_road_ch > 0.0 else float(self.asset_data.get("default_chainage_to", 100.0))
        self.spn_to_ch.setValue(def_to)
        self.spn_to_ch.setSuffix(" m")

        ch_box.addWidget(QLabel("From:"))
        ch_box.addWidget(self.spn_from_ch)
        ch_box.addWidget(QLabel("To:"))
        ch_box.addWidget(self.spn_to_ch)
        f_align.addRow("Chainage Range:", ch_box)

        # Pipe Type selection (replaces full cross-section specs)
        self.cmb_pipe_type = QComboBox()
        self.pipe_types_list = [
            ("Reinforced Concrete (RCC - IS 458)", "SYS-PIP-001"),
            ("Carbon Steel / Iron Pipe", "SYS-PIP-002"),
            ("HDPE Corrugated DWC Pipe", "SYS-PIP-003"),
            ("uPVC Smooth Bore Pipe", "SYS-PIP-004"),
            ("Corrugated Metal Pipe (CMP)", "SYS-PIP-005"),
        ]
        is_embankment = ("embankment" in aid.lower() or "embankment" in aname.lower())
        if is_embankment:
            self.pipe_types_list.insert(0, ("Perforated Sub-Drain (Embankment Toe & Shoulder Network)", "SYS-DR-002"))

        for label, pid in self.pipe_types_list:
            self.cmb_pipe_type.addItem(label, pid)

        # Preselect pipe type matching current asset
        sel_idx = 0
        for i, (label, pid) in enumerate(self.pipe_types_list):
            if pid == aid or pid in aid:
                sel_idx = i
                break
            elif "steel" in aid.lower() and "steel" in label.lower():
                sel_idx = i
                break
            elif "hdpe" in aid.lower() and "hdpe" in label.lower():
                sel_idx = i
                break
            elif "upvc" in aid.lower() and "upvc" in label.lower():
                sel_idx = i
                break
            elif "cmp" in aid.lower() and "cmp" in label.lower():
                sel_idx = i
                break
        self.cmb_pipe_type.setCurrentIndex(sel_idx)
        f_align.addRow("Select Pipe Type:", self.cmb_pipe_type)

        layout.addWidget(grp_align)

        # Group 2: Road Placement Reference (Only 2 fields with dynamic updates)
        grp_ref = QGroupBox("2. Road Placement Reference")
        f_ref = QFormLayout(grp_ref)
        f_ref.setContentsMargins(14, 16, 14, 14)
        f_ref.setSpacing(10)

        # Field 1: Placement Mode ("Side of Road" vs "Below Lane")
        self.cmb_placement_mode = QComboBox()
        self.cmb_placement_mode.addItem("Side of Road", "side_of_road")
        self.cmb_placement_mode.addItem("Below Lane", "lane")
        f_ref.addRow("Placement Mode:", self.cmb_placement_mode)

        # Field 2: Dynamic placement target (Side: Left/Right or Lane: Available Lanes / No Lane Available)
        self.lbl_placement_target = QLabel("Placement Side:")
        self.cmb_placement_target = QComboBox()
        f_ref.addRow(self.lbl_placement_target, self.cmb_placement_target)

        self.available_lanes = available_lanes
        self.cmb_placement_mode.currentIndexChanged.connect(self._on_placement_mode_changed)
        self._on_placement_mode_changed(0)

        self.grp_ref = grp_ref
        layout.addWidget(grp_ref)

        # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement START | 23-11-2026 11:28 hide road reference for urban pipelayer =====
        self.lbl_urban_info = QLabel("🌐 Urban Free Placement: Placed directly in 3D Point Cloud scene (No road reference required).")
        self.lbl_urban_info.setWordWrap(True)
        self.lbl_urban_info.setStyleSheet("color: #38bdf8; font-size: 12px; font-weight: bold; padding: 10px; background-color: #0f2744; border: 1px solid #0288d1; border-radius: 6px;")
        layout.addWidget(self.lbl_urban_info)
        self.cmb_pipelayer.currentIndexChanged.connect(self._on_pipelayer_changed)
        self._on_pipelayer_changed(self.cmb_pipelayer.currentIndex())
        # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement END | 23-11-2026 11:28 =====

        # Action Buttons
        btn_box = QHBoxLayout()
        btn_box.setSpacing(12)
        btn_box.addStretch()

        cancel_btn = QPushButton("Cancel")
        cancel_btn.setObjectName("cancel_btn")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        self.btn_save = QPushButton("✔ Create & Load in 3D Scene")
        self.btn_save.clicked.connect(self._on_save_clicked)
        btn_box.addWidget(self.btn_save)

        layout.addLayout(btn_box)

    def _on_placement_mode_changed(self, index):
        mode_data = self.cmb_placement_mode.currentData()
        self.cmb_placement_target.clear()

        if mode_data == "side_of_road":
            self.lbl_placement_target.setText("Placement Side:")
            self.cmb_placement_target.addItem("Right", "Right")
            self.cmb_placement_target.addItem("Left", "Left")
            self.cmb_placement_target.setEnabled(True)
        else:
            # Below Lane
            self.lbl_placement_target.setText("Select Lane:")
            if self.available_lanes:
                for lane_label, lane_id in self.available_lanes:
                    self.cmb_placement_target.addItem(lane_label, lane_id)
                self.cmb_placement_target.setEnabled(True)
            else:
                self.cmb_placement_target.addItem("No Lane Available", None)
                self.cmb_placement_target.setEnabled(False)

    # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement START | 23-11-2026 11:28 check if pipelayer is urban and toggle road reference UI =====
    def _is_pipelayer_urban(self, pipelayer_name: str) -> bool:
        if not pipelayer_name or pipelayer_name == "No Pipeline Layer Available":
            return False
        viewer = getattr(self, 'viewer', None)
        base_dir = getattr(viewer, 'WORKSHEETS_BASE_DIR', '') if viewer else ''
        ws_name = getattr(viewer, 'current_worksheet_name', '') if viewer else ''
        user_id = str(getattr(viewer, 'current_user_id', '126158')) if viewer else '126158'
        cand_dirs = []
        if base_dir and ws_name:
            cand_dirs.append(os.path.join(base_dir, ws_name, "pipeline", pipelayer_name))
            cand_dirs.append(os.path.join(base_dir, ws_name, pipelayer_name))
        if ws_name:
            cand_dirs.append(os.path.join(r"C:\3D_Tool\user", user_id, "road", ws_name, "pipeline", pipelayer_name))
            cand_dirs.append(os.path.join(r"C:\3D_Tool\user", user_id, "road", ws_name, pipelayer_name))
        for p_dir in cand_dirs:
            if os.path.exists(p_dir):
                # VEDANT CHANGE fix_highway_vs_urban_pipelayer_detection START | 30-11-2026 09:55 inspect both config files so explicit urban or design_digging always hides road placement reference
                found_highway = False
                for cfg_cand in ["design_layer_config.txt", "pipeline_material_config.json"]:
                    cf_p = os.path.join(p_dir, cfg_cand)
                    if os.path.exists(cf_p) and os.path.getsize(cf_p) > 0:
                        try:
                            with open(cf_p, 'r', encoding='utf-8') as cf:
                                dj = json.load(cf)
                            _dom = str(dj.get("pipeline_domain", "")).strip().lower()
                            _ptype = str(dj.get("pipeline_type", "")).strip().lower()
                            _ref_mode = str(dj.get("pipeline_reference_mode", "")).strip().lower()
                            _des_ref = str(dj.get("selected_design_layer") or dj.get("pipeline_design_layer") or "").strip().lower()
                            if _dom == "urban" or _ptype == "urban" or _ref_mode == "design_digging":
                                return True
                            if _dom == "highway" and _des_ref not in ("", "none", "null"):
                                found_highway = True
                            elif _des_ref in ("", "none", "null") and not found_highway:
                                return True
                        except Exception:
                            pass
                if found_highway:
                    return False
                # // VEDANT CHANGE fix_highway_vs_urban_pipelayer_detection END | 30-11-2026 09:55
        return False

    def _on_pipelayer_changed(self, index=0):
        pipelayer_name = str(self.cmb_pipelayer.currentText()).strip()
        is_urban = self._is_pipelayer_urban(pipelayer_name)
        if hasattr(self, 'grp_ref') and self.grp_ref:
            self.grp_ref.setVisible(not is_urban)
        if hasattr(self, 'lbl_urban_info') and self.lbl_urban_info:
            self.lbl_urban_info.setVisible(is_urban)
    # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement END | 23-11-2026 11:28 =====

    def _scan_road_design_lanes_and_length(self, viewer):
        """Scans the active road worksheet to find maximum road chainage and available road lanes."""
        road_start_km = None
        road_end_km = None
        road_start_ch = 0.0
        max_ch = 100.0
        lanes = []
        if not viewer:
            return road_start_km, road_end_km, road_start_ch, max_ch, lanes

        # 1. Check in-memory viewer properties
        if getattr(viewer, 'zero_start_km', None) is not None:
            try: road_start_km = int(viewer.zero_start_km)
            except Exception: pass
        if getattr(viewer, 'zero_end_km', None) is not None:
            try: road_end_km = int(viewer.zero_end_km)
            except Exception: pass
        road_len = getattr(viewer, 'road_length', None) or getattr(viewer, 'total_chainage', None)
        if road_len and float(road_len) > 0:
            max_ch = round(float(road_len), 1)

        # 2. Check design_construction_config.json on disk
        base_dir = getattr(viewer, 'WORKSHEETS_BASE_DIR', '')
        ws_name = getattr(viewer, 'current_worksheet_name', '')
        user_id = str(getattr(viewer, 'current_user_id', '126158'))

        cand_dirs = []
        if base_dir and ws_name:
            cand_dirs.append(os.path.join(base_dir, ws_name, "designs"))
        if ws_name:
            cand_dirs.append(os.path.join(r"C:\3D_Tool\user", user_id, "road", ws_name, "designs"))

        for d_root in cand_dirs:
            if os.path.exists(d_root):
                try:
                    for sub in os.listdir(d_root):
                        cfg_path = os.path.join(d_root, sub, "design_construction_config.json")
                        if os.path.exists(cfg_path):
                            with open(cfg_path, 'r', encoding='utf-8') as f:
                                djson = json.load(f)
                                lm = djson.get('lane_marking', {})
                                if isinstance(lm, dict):
                                    if road_start_km is None and 'from_km' in lm:
                                        try: road_start_km = int(lm['from_km'])
                                        except Exception: pass
                                    if road_end_km is None and 'to_km' in lm:
                                        try: road_end_km = int(lm['to_km'])
                                        except Exception: pass
                                    if 'from_chainage' in lm:
                                        try: road_start_ch = float(lm['from_chainage'])
                                        except Exception: pass
                                    if 'to_chainage' in lm and float(lm['to_chainage']) > 0:
                                        max_ch = max(max_ch, float(lm['to_chainage']))
                                    # Extract lanes e.g. L1, L2, R1, R2, F1, F2, main
                                    for k, v in lm.items():
                                        if ('lane' in k.lower() or 'shoulder' in k.lower()) and 'name' in k.lower() and v:
                                            clean_k = k.replace(' Name', '').replace(' name', '').strip()
                                            label = f"{v} ({clean_k})"
                                            if not any(v == item[1] for item in lanes):
                                                lanes.append((label, str(v)))
                                    if not lanes:
                                        nl = lm.get('lanes_left', 0)
                                        nr = lm.get('lanes_right', 0)
                                        for i in range(1, int(nl) + 1):
                                            lanes.append((f"Left Lane {i} (L{i})", f"L{i}"))
                                        for i in range(1, int(nr) + 1):
                                            lanes.append((f"Right Lane {i} (R{i})", f"R{i}"))

                                zl = djson.get('design', {}).get('zero_line_config') or djson.get('zero_line_config') or {}
                                if isinstance(zl, dict):
                                    p1 = zl.get('point1', {})
                                    p2 = zl.get('point2', {})
                                    if road_start_km is None and 'from_km' in p1:
                                        try: road_start_km = int(p1['from_km'])
                                        except Exception: pass
                                    if road_end_km is None and 'to_km' in p2:
                                        try: road_end_km = int(p2['to_km'])
                                        except Exception: pass
                except Exception:
                    pass

        return road_start_km, road_end_km, road_start_ch, max_ch, lanes

    def _on_save_clicked(self):
        from_ch = float(self.spn_from_ch.value())
        to_ch = float(self.spn_to_ch.value())
        if to_ch <= from_ch:
            QMessageBox.warning(self, "Invalid Chainage", "To Chainage must be greater than From Chainage.")
            return

        # ===== VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet START | 18-11-2026 14:47 validate pipelayer strictly from worksheet =====
        sel_pipe_txt = str(self.cmb_pipelayer.currentText()).strip()
        if not getattr(self, 'avail_pipelayers', []) or not sel_pipe_txt or sel_pipe_txt == "No Pipeline Layer Available":
            QMessageBox.warning(
                self,
                "Pipeline Layer Required",
                "No pipeline layer is available in the current worksheet.\nPlease create a pipeline layer first before adding a pipeline or drainage system."
            )
            return
        pipelayer_name = sel_pipe_txt
        # // VEDANT CHANGE pipelayer_show_only_if_available_in_worksheet END | 18-11-2026 14:47

        # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement START | 23-11-2026 11:28 bypass road placement reference when pipelayer is urban =====
        is_urban = self._is_pipelayer_urban(pipelayer_name)
        if is_urban:
            mode_data = "urban"
            lane = None
            side = "Center"
        else:
            mode_data = self.cmb_placement_mode.currentData() or "side_of_road"
            target_val = self.cmb_placement_target.currentData()

            if mode_data == "lane":
                if not target_val:
                    QMessageBox.warning(
                        self,
                        "No Lane Available",
                        "No lane is available in the current road design.\n"
                        "Please select 'Side of Road' or configure road lanes first."
                    )
                    return
                lane = str(target_val)
                side = "Left" if any(w in lane.lower() for w in ("left", "l1", "l2", "l3", "l4", "f1")) else "Right"
            else:
                lane = None
                side = str(target_val or "Right")
        # ===== VEDANT CHANGE urban_pipelayer_hide_road_placement END | 23-11-2026 11:28 =====

        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe START | 16-11-2026 16:30 preserve drainage culvert vs pipeline system identity =====
        orig_aid = str(self.asset_data.get("id", "SYS-DR-001"))
        is_drainage_system = orig_aid.startswith("SYS-DR-") or "drainage" in str(self.asset_data.get("name", "")).lower()
        selected_pid = self.cmb_pipe_type.currentData() or orig_aid
        target_asset_id = orig_aid if is_drainage_system else selected_pid

        # Resolve standard default engineering dimensions directly based on selected pipe type
        if selected_pid == "SYS-PIP-002" or "steel" in selected_pid.lower():
            dia = 1200.0
            thick = 12.0
            seg_len = 6.0
            mat = "Carbon Steel Heavy-Duty"
        elif selected_pid == "SYS-PIP-003" or "hdpe" in selected_pid.lower():
            dia = 1200.0
            thick = 25.0
            seg_len = 6.0
            mat = "HDPE Corrugated DWC"
        elif selected_pid == "SYS-PIP-004" or "upvc" in selected_pid.lower():
            dia = 600.0
            thick = 18.0
            seg_len = 6.0
            mat = "uPVC Smooth Bore"
        elif selected_pid == "SYS-PIP-005" or "cmp" in selected_pid.lower():
            dia = 1200.0
            thick = 3.5
            seg_len = 3.5
            mat = "Corrugated Metal Pipe (CMP)"
        elif "embankment" in selected_pid.lower():
            dia = 450.0
            thick = 50.0
            seg_len = 2.5
            mat = "Precast Concrete & Perforated Sub-Drain"
        else:
            dia = 1200.0
            thick = 125.0
            seg_len = 3.5
            mat = "Reinforced Concrete (RCC - IS 458)"

        # Generate standard default JSON
        default_json = get_default_drainage_system_json(
            asset_id=target_asset_id,
            from_ch=from_ch,
            to_ch=to_ch,
            pipelayer_name=pipelayer_name,
            side=side,
            mode=mode_data,
            lane=lane,
            dia_mm=dia,
            thick_mm=thick,
            seg_len_m=seg_len,
            material_str=mat,
            start_km=self.road_start_km,
            end_km=self.road_end_km
        )
        # ===== VEDANT CHANGE drainage_culvert_all_components_and_pipeline_only_pipe END | 16-11-2026 16:30 =====

        self.result_data = {
            "system_json": default_json,
            "pipelayer_name": pipelayer_name,
            "asset": self.asset_data
        }
        self.accept()
# ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 16:35 =====

class DrainageAssetsLibraryDialog(QDialog):
    """Assets Library dialog displaying drainage component assets with QPainter vector graphics."""
    # ===== VEDANT CHANGE fix_duplicate_dialog_init_layout START | 04-11-2026 11:23 =====
    # Avoid duplicate _init_ui calls and prevent layout collisions in DrainageAssetsLibraryDialog
        # ===== VEDANT CHANGE hud_edit_value_series_flow START | 04-11-2026 15:07 =====
    # Track is_edit_mode to enforce whole-series direct application when opened via Edit button
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 15:10 =====
    # Support is_angle_mode to pre-filter assets library to Pipe Angles & Fittings and allow direct angle branch connection
    # VEDANT CHANGE pipeline_saddle_assets_library_picker START | 01-12-2026 15:47 support is_saddle_mode to pick a Pipe Support & Stand directly from Assets Library
    def __init__(self, parent=None, target_slot=None, is_edit_mode=False, is_angle_mode=False, is_saddle_mode=False, *args, **kwargs):
        super().__init__(parent)
        self.setWindowTitle("Assets Library - 3D Bharat")
        self.setModal(True)
        self.target_slot = None
        self.is_edit_mode = is_edit_mode
        self.is_angle_mode = is_angle_mode
        self.is_saddle_mode = is_saddle_mode
        self.config_result = None

        self.current_domain = "Road"
        if self.is_saddle_mode:
            self.current_category = "Pipe Supports & Stands"
            self.setWindowTitle("Assets Library - Select Pipe Saddle / Support")
        elif self.is_angle_mode:
            self.current_category = "Pipe Angles & Fittings"
            self.setWindowTitle("Assets Library - Select Pipe Angle / Fitting")
        else:
            self.current_category = "All Categories"
        self.search_filter = ""
        if self.is_saddle_mode:
            self.selected_asset = next((a for a in DRAINAGE_ASSETS_DATA if a.get('category') == 'Pipe Supports & Stands'), (DRAINAGE_ASSETS_DATA[0] if DRAINAGE_ASSETS_DATA else None))
        elif self.is_angle_mode:
            self.selected_asset = next((a for a in DRAINAGE_ASSETS_DATA if a.get('category') == 'Pipe Angles & Fittings'), (DRAINAGE_ASSETS_DATA[0] if DRAINAGE_ASSETS_DATA else None))
        else:
            self.selected_asset = DRAINAGE_ASSETS_DATA[0] if DRAINAGE_ASSETS_DATA else None
        # // VEDANT CHANGE pipeline_saddle_assets_library_picker END | 01-12-2026 15:47
        self.card_widgets = []

        if target_slot is not None:
            if self.is_angle_mode:
                self.target_slot = target_slot
            else:
                self._apply_slot_category(target_slot)

        self._init_window_geometry()
        self._init_ui()
        self._populate_cards()
        self._update_inspector()

    def _apply_slot_category(self, target_slot):
        self.target_slot = target_slot
        if target_slot:
            orig_name = str(getattr(target_slot, '_slot_orig_comp_name', '') or getattr(target_slot, '_drainage_component_name', '')).lower()
            if 'pipe' in orig_name:
                # VEDANT CHANGE move_pipes_to_utility START | 09-12-2026 10:00 default to Sewer & Waste Pipes since Pipes & Conduits removed
                self.current_category = "Sewer & Waste Pipes"
                # VEDANT CHANGE move_pipes_to_utility END | 09-12-2026 10:00
            elif 'manhole' in orig_name or 'chamber' in orig_name or 'pit' in orig_name or 'grate' in orig_name:
                self.current_category = "Manholes & Chambers"
            elif 'mouth' in orig_name or 'inlet' in orig_name or 'catch' in orig_name:
                self.current_category = "Surface Inlets & Mouths"
            elif 'bedding' in orig_name:
                self.current_category = "Beddings & Foundations"

    def set_target_slot(self, target_slot, is_edit_mode=None, is_angle_mode=None):
        if is_edit_mode is not None:
            self.is_edit_mode = is_edit_mode
        if is_angle_mode is not None:
            self.is_angle_mode = is_angle_mode
        if getattr(self, 'is_angle_mode', False):
            self.target_slot = target_slot
            self.current_category = "Pipe Angles & Fittings"
            self.selected_asset = next((a for a in DRAINAGE_ASSETS_DATA if a.get('category') == 'Pipe Angles & Fittings'), (DRAINAGE_ASSETS_DATA[0] if DRAINAGE_ASSETS_DATA else None))
        else:
            self._apply_slot_category(target_slot)
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 15:10 =====
    # ===== VEDANT CHANGE hud_edit_value_series_flow END | 04-11-2026 15:07 =====
        if hasattr(self, 'cat_buttons') and self.cat_buttons:
            for c_name, item_data in self.cat_buttons.items():
                frame = item_data[0]
                is_grp = item_data[3]
                is_sub = item_data[4]
                is_active = (c_name == self.current_category)
                frame.setStyleSheet(self._get_cat_btn_style(is_active, is_grp, is_sub))
        if hasattr(self, 'cards_grid'):
            self._populate_cards()
    # ===== VEDANT CHANGE fix_duplicate_dialog_init_layout END | 04-11-2026 11:23 =====

    def _init_window_geometry(self):
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
        # Adjust dialog size to accommodate 4 cards per row comfortably
        screen = QApplication.primaryScreen()
        if screen:
            geom = screen.availableGeometry()
            sw, sh = geom.width(), geom.height()
            dw = min(1360, max(1050, int(sw * 0.88)))
            dh = min(840, max(660, int(sh * 0.85)))
            self.resize(dw, dh)
        else:
            self.resize(1240, 740)
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row END | 07-10-2026 =====

    def _init_ui(self):
        self.setStyleSheet("""
            QDialog {
                background-color: #0b1329;
                color: #ffffff;
                font-family: "Segoe UI", Arial, sans-serif;
            }
        """)

        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # -----------------------------------------------------------------
        # TOP HEADER BAR
        # -----------------------------------------------------------------
        header_frame = QFrame()
        header_frame.setFixedHeight(60)
        header_frame.setStyleSheet("""
            QFrame {
                background-color: #091024;
                border-bottom: 1px solid #1e293b;
            }
        """)
        header_layout = QHBoxLayout(header_frame)
        header_layout.setContentsMargins(18, 10, 18, 10)
        header_layout.setSpacing(16)

        # Logo / Title
        title_box = QHBoxLayout()
        title_box.setSpacing(8)
        title_icon = QLabel("📐")
        title_icon.setStyleSheet("font-size: 20px; background: transparent; border: none;")
        title_lbl = QLabel("ASSETS LIBRARY")
        title_lbl.setStyleSheet("font-weight: 900; font-size: 17px; letter-spacing: 1.5px; color: #ffffff; background: transparent; border: none;")
        title_box.addWidget(title_icon)
        title_box.addWidget(title_lbl)
        header_layout.addLayout(title_box)

        header_layout.addSpacing(20)

        # Search Bar
        self.search_edit = QLineEdit()
        self.search_edit.setPlaceholderText("🔍  Search assets by name, code, material, standard...")
        self.search_edit.setFixedHeight(38)
        self.search_edit.setStyleSheet("""
            QLineEdit {
                background-color: #f8fafc;
                color: #0f172a;
                font-size: 13px;
                border: 1px solid #cbd5e1;
                border-radius: 6px;
                padding-left: 12px;
                padding-right: 12px;
            }
            QLineEdit:focus {
                border: 2px solid #38bdf8;
                background-color: #ffffff;
            }
        """)
        self.search_edit.textChanged.connect(self._on_search_changed)
        header_layout.addWidget(self.search_edit, stretch=1)

        # Close button
        close_btn = QPushButton("✕")
        close_btn.setFixedSize(36, 36)
        close_btn.setCursor(Qt.PointingHandCursor)
        close_btn.setStyleSheet("""
            QPushButton {
                background: #1e293b;
                color: #94a3b8;
                font-size: 16px;
                font-weight: bold;
                border: 1px solid #334155;
                border-radius: 6px;
            }
            QPushButton:hover {
                background: #ef4444;
                color: #ffffff;
                border-color: #ef4444;
            }
        """)
        close_btn.clicked.connect(self.close)
        header_layout.addWidget(close_btn)

        main_layout.addWidget(header_frame)

        # -----------------------------------------------------------------
        # DOMAIN TABS (Road, Bridge, Metro, Tunnel)
        # -----------------------------------------------------------------
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
        # Use DomainCardButton with background icon images for Road, Bridge, Metro, Tunnel
        domain_frame = QFrame()
        domain_frame.setFixedHeight(74)
        domain_frame.setStyleSheet("""
            QFrame {
                background-color: #070d1d;
                border-bottom: 2px solid #0f172a;
            }
        """)
        domain_layout = QHBoxLayout(domain_frame)
        domain_layout.setContentsMargins(14, 8, 14, 8)
        domain_layout.setSpacing(12)

        self.domain_buttons = {}
        domain_configs = [
            ("Road", "🛣️  Road (Drainage Active)", "road_icon.jpeg"),
            ("Tunnel", "🚇  Tunnel", "Tunnel_icon.jpeg")
        ]

        for d_key, d_label, d_img in domain_configs:
            btn = DomainCardButton(d_key, d_label, d_img)
            btn.set_active(d_key == self.current_domain)
            btn.clicked.connect(lambda ch, k=d_key: self._on_domain_selected(k))
            self.domain_buttons[d_key] = btn
            domain_layout.addWidget(btn, stretch=1)
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row END | 07-10-2026 =====

        main_layout.addWidget(domain_frame)

        # -----------------------------------------------------------------
        # CONTENT SPLIT (Left Categories, Center Grid, Right Inspector)
        # -----------------------------------------------------------------
        content_frame = QFrame()
        content_frame.setStyleSheet("background-color: #0c1427;")
        content_layout = QHBoxLayout(content_frame)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(0)

        # LEFT SIDEBAR - CATEGORIES
        cat_sidebar = QFrame()
        cat_sidebar.setFixedWidth(240)
        cat_sidebar.setStyleSheet("""
            QFrame {
                background-color: #091022;
                border-right: 1px solid #1a2744;
            }
        """)
        cat_layout = QVBoxLayout(cat_sidebar)
        cat_layout.setContentsMargins(10, 14, 10, 14)
        cat_layout.setSpacing(6)

        self.cat_title_lbl = QLabel(f"CATEGORIES ({self.current_domain.upper()})")
        self.cat_title_lbl.setStyleSheet("color: #64748b; font-size: 11px; font-weight: 800; letter-spacing: 1px; padding-bottom: 6px;")
        cat_layout.addWidget(self.cat_title_lbl)

        # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
        # Format categories as: All Categories first, then Drainage (with subcategories), then Road (with road assets categories)
        cat_scroll = QScrollArea()
        cat_scroll.setWidgetResizable(True)
        cat_scroll.setStyleSheet("""
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:vertical {
                background: #091022;
                width: 6px;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical {
                background: #1e293b;
                border-radius: 3px;
            }
            QScrollBar::handle:vertical:hover {
                background: #ea580c;
            }
        """)
        cat_container = QWidget()
        cat_container.setStyleSheet("background: transparent;")
        cat_scroll_layout = QVBoxLayout(cat_container)
        cat_scroll_layout.setContentsMargins(0, 0, 4, 0)
        cat_scroll_layout.setSpacing(3)

        self.cat_buttons = {}
        # Structured list: (cat_name, cat_icon, count, is_group, is_sub)
        categories = [
            # 1. First: All Categories
            ("All Categories", "📁", len(DRAINAGE_ASSETS_DATA), False, False),
            
            # 2. Next: Drainage parent category and sub-categories
            ("Drainage", "💧", sum(1 for a in DRAINAGE_ASSETS_DATA if a.get("group", "Drainage") == "Drainage"), True, False),
            # ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 16:15 visual category for systems =====
            ("Drainage Systems & Pipelines", "🌐", sum(1 for a in DRAINAGE_ASSETS_DATA if a.get('category') == 'Drainage Systems & Pipelines'), False, True),
            # ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 16:15 =====
            # VEDANT CHANGE move_pipes_to_utility START | 09-12-2026 10:00 removed Pipes & Conduits category - pipes moved to Utility Pipelines
            ("Manholes & Chambers", "🧱", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Manholes & Chambers'), False, True),
            # VEDANT CHANGE move_pipes_to_utility END | 09-12-2026 10:00
            # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 15:10 =====
            # Add Pipe Angles & Fittings category to visual library sidebar
            ("Pipe Angles & Fittings", "📐", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Pipe Angles & Fittings'), False, True),
            # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 15:10 =====
            # VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 add Pipe Supports & Stands category
            ("Pipe Supports & Stands", "🛠️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Pipe Supports & Stands'), False, True),
            # // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05
            ("Surface Inlets & Mouths", "🕳️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Surface Inlets & Mouths'), False, True),
            ("Chutes & Outfalls", "⛰️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Chutes & Outfalls'), False, True),
            ("Beddings & Foundations", "🏗️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Beddings & Foundations'), False, True),

            # VEDANT CHANGE utility_pipes_assets_and_simple_nav START | 08-12-2026 16:00 simple non-technical Utility Pipelines navigation group
            ("Utility Pipelines", "🌐", sum(1 for a in DRAINAGE_ASSETS_DATA if a.get("group") == "Utility"), True, False),
            ("Water Pipes", "🚰", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Water Pipes'), False, True),
            ("Gas Pipes", "🔥", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Gas Pipes'), False, True),
            ("Optical Fiber & Telecom Pipes", "📡", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Optical Fiber & Telecom Pipes'), False, True),
            ("Sewer & Waste Pipes", "🌧️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Sewer & Waste Pipes'), False, True),
            # VEDANT CHANGE stormwater_drainage_pipes_utility START | 09-12-2026 12:15 add Stormwater / Drainage Pipes to navigation
            ("Stormwater / Drainage Pipes", "💧", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Stormwater / Drainage Pipes'), False, True),
            # VEDANT CHANGE stormwater_drainage_pipes_utility END | 09-12-2026 12:15
            # // VEDANT CHANGE utility_pipes_assets_and_simple_nav END | 08-12-2026 16:00

            # 3. Then: Road parent category and road assets sub-categories
            ("Road Assets", "🛣️", sum(1 for a in DRAINAGE_ASSETS_DATA if a.get("group", "Drainage") == "Road"), True, False),
            ("Street Light Poles", "💡", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Street Light Poles'), False, True),
            ("Side Walls & Barriers", "🧱", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Side Walls & Barriers'), False, True),
            ("Footpaths & Walkways", "🚶", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Footpaths & Walkways'), False, True),
            ("Median Dividers", "🚧", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Median Dividers'), False, True),
            ("Traffic Signal Poles", "🚦", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Traffic Signal Poles'), False, True),
            ("Road Markings", "🛣️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Road Markings'), False, True),
        ]

        for cat_name, cat_icon, cat_cnt, is_grp, is_sub in categories:
            if is_grp:
                cat_scroll_layout.addSpacing(6)

            btn_w = QWidget()
            btn_l = QHBoxLayout(btn_w)
            if is_sub:
                btn_l.setContentsMargins(18, 5, 8, 5)
            else:
                btn_l.setContentsMargins(8, 7, 8, 7)
            btn_l.setSpacing(6)

            if is_sub:
                txt_label = f"↳ {cat_icon}  {cat_name}"
            else:
                txt_label = f"{cat_icon}  {cat_name}"

            txt = QLabel(txt_label)
            txt_color = "#f8fafc" if is_grp else ("#cbd5e1" if is_sub else "#e2e8f0")
            txt_weight = "700" if is_grp else "600"
            txt_size = "12px" if not is_sub else "11.5px"
            txt.setStyleSheet(f"color: {txt_color}; font-size: {txt_size}; font-weight: {txt_weight}; background: transparent; border: none;")

            badge = QLabel(str(cat_cnt))
            badge_bg = "#1e293b" if not is_grp else "#334155"
            badge.setStyleSheet(f"color: #94a3b8; background: {badge_bg}; font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")

            btn_l.addWidget(txt, stretch=1)
            btn_l.addWidget(badge)

            btn_frame = QFrame()
            btn_frame.setCursor(Qt.PointingHandCursor)
            btn_frame.setLayout(btn_l)
            is_active = (cat_name == self.current_category)
            btn_frame.setStyleSheet(self._get_cat_btn_style(is_active, is_grp, is_sub))

            def make_click_handler(c_name=cat_name):
                def handler(event):
                    self._on_category_selected(c_name)
                return handler

            btn_frame.mousePressEvent = make_click_handler(cat_name)
            self.cat_buttons[cat_name] = (btn_frame, txt, badge, is_grp, is_sub)
            cat_scroll_layout.addWidget(btn_frame)

        cat_scroll_layout.addStretch()
        cat_scroll.setWidget(cat_container)
        cat_layout.addWidget(cat_scroll)
        # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====

        content_layout.addWidget(cat_sidebar)

        # CENTER - ASSET CARDS GRID
        center_frame = QFrame()
        center_frame.setStyleSheet("background-color: #f1f5f9;")
        center_layout = QVBoxLayout(center_frame)
        center_layout.setContentsMargins(14, 14, 14, 14)
        center_layout.setSpacing(10)

        self.scroll_area = QScrollArea()
        self.scroll_area.setWidgetResizable(True)
        self.scroll_area.setStyleSheet("""
            QScrollArea {
                background-color: #f1f5f9;
                border: none;
            }
            QScrollBar:vertical {
                background: #e2e8f0;
                width: 8px;
                border-radius: 4px;
            }
            QScrollBar::handle:vertical {
                background: #94a3b8;
                min-height: 20px;
                border-radius: 4px;
            }
        """)

        self.cards_container = QWidget()
        self.cards_container.setStyleSheet("background-color: #f1f5f9;")
        self.cards_grid = QGridLayout(self.cards_container)
        self.cards_grid.setContentsMargins(6, 6, 6, 6)
        self.cards_grid.setSpacing(12)
        self.cards_grid.setAlignment(Qt.AlignTop | Qt.AlignLeft)

        self.scroll_area.setWidget(self.cards_container)
        center_layout.addWidget(self.scroll_area)
        content_layout.addWidget(center_frame, stretch=1)

        # RIGHT - INSPECTOR PANEL
        self.inspector_panel = QFrame()
        self.inspector_panel.setFixedWidth(290)
        self.inspector_panel.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-left: 1px solid #cbd5e1;
            }
        """)
        insp_layout = QVBoxLayout(self.inspector_panel)
        insp_layout.setContentsMargins(14, 14, 14, 14)
        insp_layout.setSpacing(10)

        insp_title = QLabel("INSPECTOR")
        insp_title.setAlignment(Qt.AlignCenter)
        insp_title.setStyleSheet("color: #0f172a; font-weight: 900; font-size: 13px; letter-spacing: 1.5px; border: none; padding-bottom: 4px;")
        insp_layout.addWidget(insp_title)

        self.insp_preview_frame = QFrame()
        self.insp_preview_frame.setFixedHeight(120)
        self.insp_preview_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #f8fafc, stop:1 #e2e8f0);
                border: 1px solid #cbd5e1;
                border-radius: 8px;
            }
        """)
        insp_prev_layout = QVBoxLayout(self.insp_preview_frame)
        insp_prev_layout.setContentsMargins(8, 6, 8, 6)
        self.insp_icon = DrainageAssetIconWidget(self.selected_asset.get("icon_type", "pipe_np3") if self.selected_asset else "pipe_np3")
        insp_prev_layout.addWidget(self.insp_icon)
        insp_layout.addWidget(self.insp_preview_frame)

        insp_scroll = QScrollArea()
        insp_scroll.setWidgetResizable(True)
        insp_scroll.setStyleSheet("QScrollArea { border: none; background: transparent; }")

        insp_scroll_content = QWidget()
        insp_scroll_content.setStyleSheet("background: transparent;")
        self.insp_fields_layout = QVBoxLayout(insp_scroll_content)
        self.insp_fields_layout.setContentsMargins(0, 0, 0, 0)
        self.insp_fields_layout.setSpacing(8)

        self.insp_name_lbl = QLabel("")
        self.insp_name_lbl.setWordWrap(True)
        self.insp_name_lbl.setStyleSheet("color: #0f172a; font-weight: 800; font-size: 14px; border: none;")
        self.insp_fields_layout.addWidget(self.insp_name_lbl)

        # ===== VEDANT CHANGE add_asset_id_to_inspector START | 08-10-2026 =====
        # Include Asset ID alongside user-friendly asset details in Inspector
        self.insp_field_widgets = {}
        field_keys = [
            ("🆔  ASSET ID", "id"),
            ("🏷️  ASSET TYPE", "type"),
            ("🧱  MATERIAL & BUILD", "material"),
            ("🎯  PRIMARY PURPOSE", "purpose"),
           # ("⭐  KEY BENEFIT", "benefit")
        ]

        for title, key in field_keys:
            box = QFrame()
            box.setStyleSheet("""
                QFrame {
                    background-color: #f8fafc;
                    border: 1px solid #e2e8f0;
                    border-radius: 6px;
                    padding: 4px;
                }
            """)
            blayout = QVBoxLayout(box)
            blayout.setContentsMargins(8, 6, 8, 6)
            blayout.setSpacing(3)

            tlbl = QLabel(title)
            tlbl.setStyleSheet("color: #64748b; font-size: 10px; font-weight: bold; letter-spacing: 0.5px; border: none;")
            vlbl = QLabel("")
            vlbl.setWordWrap(True)
            if key == "id":
                vlbl.setStyleSheet("color: #ea580c; font-size: 12px; font-weight: 800; border: none;")
            else:
                vlbl.setStyleSheet("color: #0f172a; font-size: 11px; font-weight: 600; line-height: 1.3; border: none;")
            blayout.addWidget(tlbl)
            blayout.addWidget(vlbl)

            self.insp_fields_layout.addWidget(box)
            self.insp_field_widgets[key] = vlbl

        # Helpful hint informing user that dimensions and technical sizes are configured in the dialog
        hint_box = QFrame()
        hint_box.setStyleSheet("""
            QFrame {
                background-color: #eff6ff;
                border: 1px solid #bfdbfe;
                border-radius: 6px;
            }
        """)
        hint_layout = QHBoxLayout(hint_box)
        hint_layout.setContentsMargins(8, 6, 8, 6)
        hint_layout.setSpacing(6)
        hint_icon = QLabel("💡")
        hint_icon.setStyleSheet("font-size: 13px; border: none; background: transparent;")
        hint_lbl = QLabel("Size, depth, and slopes can be adjusted in the configuration dialog.")
        hint_lbl.setWordWrap(True)
        hint_lbl.setStyleSheet("color: #1e40af; font-size: 10px; font-weight: 500; border: none; background: transparent;")
        hint_layout.addWidget(hint_icon)
        hint_layout.addWidget(hint_lbl, stretch=1)
        self.insp_fields_layout.addWidget(hint_box)
        # ===== VEDANT CHANGE user_friendly_assets_inspector END | 08-10-2026 =====

        self.insp_fields_layout.addStretch()
        insp_scroll.setWidget(insp_scroll_content)
        insp_layout.addWidget(insp_scroll, stretch=1)

        self.configure_btn = QPushButton("⚙  Configure in Design")
        self.configure_btn.setFixedHeight(38)
        self.configure_btn.setCursor(Qt.PointingHandCursor)
        self.configure_btn.setStyleSheet("""
            QPushButton {
                background-color: #ea580c;
                color: #ffffff;
                font-weight: bold;
                font-size: 12px;
                border: none;
                border-radius: 6px;
            }
            QPushButton:hover {
                background-color: #c2410c;
            }
        """)
        self.configure_btn.clicked.connect(self._on_configure_clicked)
        insp_layout.addWidget(self.configure_btn)

        content_layout.addWidget(self.inspector_panel)
        main_layout.addWidget(content_frame, stretch=1)

        # -----------------------------------------------------------------
        # BOTTOM STATUS BAR
        # -----------------------------------------------------------------
        status_bar = QFrame()
        status_bar.setFixedHeight(34)
        status_bar.setStyleSheet("""
            QFrame {
                background-color: #ffffff;
                border-top: 1px solid #e2e8f0;
            }
        """)
        status_layout = QHBoxLayout(status_bar)
        status_layout.setContentsMargins(16, 0, 16, 0)

        self.status_left_lbl = QLabel("")
        self.status_left_lbl.setStyleSheet("color: #64748b; font-size: 11px; font-weight: 500; border: none;")
        self.status_right_lbl = QLabel("")
        self.status_right_lbl.setStyleSheet("color: #0f172a; font-size: 11px; font-weight: bold; border: none;")

        status_layout.addWidget(self.status_left_lbl)
        status_layout.addStretch()
        status_layout.addWidget(self.status_right_lbl)

        main_layout.addWidget(status_bar)

    def _get_domain_btn_style(self, active):
        if active:
            return """
                QPushButton {
                    background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #1e293b, stop:1 #0f172a);
                    color: #fb923c;
                    font-weight: 900;
                    font-size: 13px;
                    border: 2px solid #ea580c;
                    border-radius: 6px;
                    padding: 4px 14px;
                }
            """
        else:
            return """
                QPushButton {
                    background-color: #091024;
                    color: #94a3b8;
                    font-weight: bold;
                    font-size: 13px;
                    border: 1px solid #1e293b;
                    border-radius: 6px;
                    padding: 4px 14px;
                }
                QPushButton:hover {
                    background-color: #162038;
                    color: #ffffff;
                    border-color: #334155;
                }
            """

    # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
    # Support styling for category groups (Drainage, Road) and sub-categories
    def _get_cat_btn_style(self, active, is_group=False, is_sub=False):
        if active:
            return """
                QFrame {
                    background-color: #ea580c;
                    border: none;
                    border-radius: 6px;
                }
            """
        elif is_group:
            return """
                QFrame {
                    background-color: #0d182f;
                    border: 1px solid #1e293b;
                    border-radius: 6px;
                }
                QFrame:hover {
                    background-color: #1a2744;
                    border-color: #38bdf8;
                }
            """
        elif is_sub:
            return """
                QFrame {
                    background-color: transparent;
                    border: none;
                    border-radius: 6px;
                }
                QFrame:hover {
                    background-color: #141f36;
                }
            """
        else:
            return """
                QFrame {
                    background-color: transparent;
                    border: none;
                    border-radius: 6px;
                }
                QFrame:hover {
                    background-color: #16223e;
                }
            """

    def _on_domain_selected(self, domain_key):
        # Update domain selection and active state on DomainCardButton widgets
        self.current_domain = domain_key
        for d_key, btn in self.domain_buttons.items():
            btn.set_active(d_key == self.current_domain)
        self.cat_title_lbl.setText(f"CATEGORIES ({self.current_domain.upper()})")
        self._populate_cards()

    def _on_category_selected(self, cat_name):
        self.current_category = cat_name
        for c_name, item_data in self.cat_buttons.items():
            if len(item_data) == 5:
                frame, txt, badge, is_grp, is_sub = item_data
            else:
                frame, txt, badge = item_data[:3]
                is_grp, is_sub = False, False
            is_active = (c_name == self.current_category)
            frame.setStyleSheet(self._get_cat_btn_style(is_active, is_grp, is_sub))
            if is_active:
                txt.setStyleSheet("color: #ffffff; font-size: 12px; font-weight: 700; background: transparent; border: none;")
                badge.setStyleSheet("color: #ffffff; background: rgba(0,0,0,0.3); font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")
            else:
                txt_col = "#f8fafc" if is_grp else ("#cbd5e1" if is_sub else "#e2e8f0")
                txt_wt = "700" if is_grp else "600"
                txt_sz = "12px" if not is_sub else "11.5px"
                badge_bg = "#334155" if is_grp else "#1e293b"
                txt.setStyleSheet(f"color: {txt_col}; font-size: {txt_sz}; font-weight: {txt_wt}; background: transparent; border: none;")
                badge.setStyleSheet(f"color: #94a3b8; background: {badge_bg}; font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")
        self._populate_cards()
    # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====

    def _on_search_changed(self, text):
        self.search_filter = text.strip().lower()
        self._populate_cards()

    def _populate_cards(self):
        # ===== VEDANT CHANGE five_pipe_types_in_assets_library START | 06-10-2026 =====
        # Immediately detach old cards visually from container when switching categories
        while self.cards_grid.count():
            item = self.cards_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.setParent(None)
                widget.deleteLater()
        self.card_widgets.clear()
    # ===== VEDANT CHANGE five_pipe_types_in_assets_library END | 06-10-2026 =====

        if self.current_domain != "Road":
            msg_box = QFrame()
            msg_box.setStyleSheet("background: white; border: 1px dashed #cbd5e1; border-radius: 12px; padding: 40px;")
            msg_l = QVBoxLayout(msg_box)
            msg_l.setAlignment(Qt.AlignCenter)
            msg_l.setSpacing(12)

            ico = QLabel("📦")
            ico.setStyleSheet("font-size: 40px; border: none; background: transparent;")
            ico.setAlignment(Qt.AlignCenter)
            msg_l.addWidget(ico)

            info_lbl = QLabel(f"No {self.current_domain} Assets Configured Yet")
            info_lbl.setStyleSheet("color: #0f172a; font-size: 16px; font-weight: bold; border: none; background: transparent;")
            info_lbl.setAlignment(Qt.AlignCenter)
            msg_l.addWidget(info_lbl)

            sub_lbl = QLabel("Drainage component assets are located under the Road domain.")
            sub_lbl.setStyleSheet("color: #64748b; font-size: 13px; border: none; background: transparent;")
            sub_lbl.setAlignment(Qt.AlignCenter)
            msg_l.addWidget(sub_lbl)

            switch_btn = QPushButton("Go to Road Drainage Assets")
            switch_btn.setFixedSize(220, 36)
            switch_btn.setCursor(Qt.PointingHandCursor)
            switch_btn.setStyleSheet("background: #ea580c; color: white; font-weight: bold; border-radius: 6px; border: none;")
            switch_btn.clicked.connect(lambda: self._on_domain_selected("Road"))
            msg_l.addWidget(switch_btn, alignment=Qt.AlignCenter)

            # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
            # Span 4 columns for empty domain message box
            self.cards_grid.addWidget(msg_box, 0, 0, 1, 4)
            # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row END | 07-10-2026 =====
            self.status_left_lbl.setText(f"Domain: {self.current_domain}")
            self.status_right_lbl.setText("Showing 0 assets")
            return

        # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
        # Filter cards based on All Categories, Drainage group, Road Assets group, or sub-category
        filtered = []
        for asset in DRAINAGE_ASSETS_DATA:
            if self.current_category != "All Categories":
                if self.current_category == "Drainage":
                    if asset.get("group", "Drainage") != "Drainage":
                        continue
                elif self.current_category == "Road Assets":
                    if asset.get("group") != "Road":
                        continue
                # VEDANT CHANGE utility_pipes_assets_and_simple_nav START | 08-12-2026 16:00 filter Utility Pipelines group
                elif self.current_category == "Utility Pipelines":
                    if asset.get("group") != "Utility":
                        continue
                # // VEDANT CHANGE utility_pipes_assets_and_simple_nav END | 08-12-2026 16:00
                elif asset["category"] != self.current_category:
                    continue
            if self.search_filter:
                match_str = f"{asset['name']} {asset['id']} {asset['material']} {asset['standard']} {asset['category']}".lower()
                if self.search_filter not in match_str:
                    continue
            filtered.append(asset)
        # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====

        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row START | 07-10-2026 =====
        # Arrange 4 cards per row in the assets grid layout
        cols = 4
        for idx, asset in enumerate(filtered):
            card = DrainageAssetCardWidget(asset, on_select_callback=self._on_card_selected)
            if self.selected_asset and self.selected_asset["id"] == asset["id"]:
                card.set_selected(True)
            r, c = divmod(idx, cols)
            self.cards_grid.addWidget(card, r, c)
            self.card_widgets.append(card)
        # ===== VEDANT CHANGE domain_cards_icon_background_and_4_cards_per_row END | 07-10-2026 =====

        # ===== VEDANT CHANGE categories_format_all_drainage_road START | 08-10-2026 =====
        # Update status bar labels dynamically based on selected asset group and current filter
        if self.selected_asset:
            cat_grp = self.selected_asset.get("group", "Drainage")
            self.status_left_lbl.setText(f"Selected: {self.selected_asset['name']} ({self.selected_asset['id']}) • Road > {cat_grp}")
        else:
            self.status_left_lbl.setText(f"Domain: Road • Assets Library")
        self.status_right_lbl.setText(f"Showing {len(filtered)} assets ({self.current_category})")

    def _on_card_selected(self, asset_data, card_widget):
        self.selected_asset = asset_data
        for c in self.card_widgets:
            c.set_selected(c is card_widget)
        self._update_inspector()
        cat_grp = self.selected_asset.get("group", "Drainage")
        self.status_left_lbl.setText(f"Selected: {self.selected_asset['name']} ({self.selected_asset['id']}) • Road > {cat_grp}")
        # ===== VEDANT CHANGE categories_format_all_drainage_road END | 08-10-2026 =====

    # ===== VEDANT CHANGE user_friendly_assets_inspector START | 08-10-2026 =====
    # Provide simple, non-civil friendly descriptions of assets and populate inspector fields
    def _get_user_friendly_asset_info(self, asset):
        """Map asset data to simplified, non-civil friendly descriptions."""
        asset_id = asset.get("id", "")
        friendly_map = {
            "DR-PIP-001": {
                "type": "Road Drainage Pipe",
                "material": "Strong Reinforced Concrete (Spun Pipe)",
                "purpose": "Carries stormwater underground across roads and medians",
                "benefit": "Withstands heavy highway traffic and lasts for decades"
            },
            "DR-PIP-002": {
                "type": "Heavy-Duty Steel Pipe",
                "material": "Coated Carbon Steel with Rust Protection",
                "purpose": "Deep underground road crossings and high-pressure culverts",
                "benefit": "Superior strength under deep soil embankments and heavy loads"
            },
            "DR-PIP-003": {
                "type": "Subsurface Flexible Pipe",
                "material": "High-Density Plastic (HDPE Corrugated)",
                "purpose": "Drains subsurface ground water and highway median runoff",
                "benefit": "Smooth interior, easy to install, and 100% rust-proof"
            },
            "DR-PIP-004": {
                "type": "Smooth Roadside Pipe",
                "material": "Rigid Plastic (uPVC with Leak-Proof Seals)",
                "purpose": "Footpath collector lines and road curb outlet connections",
                "benefit": "Lightweight, corrosion-resistant, and prevents sludge buildup"
            },
            "DR-PIP-005": {
                "type": "Corrugated Metal Pipe",
                "material": "Galvanized Corrugated Steel (CMP)",
                "purpose": "Hill road culverts and rapid cross-drainage conduits",
                "benefit": "Quick installation and flexible settlement on uneven ground"
            },
            "DR-MNH-001": {
                "type": "Inspection Chamber / Manhole",
                "material": "Precast Concrete Chamber + Iron Cover",
                "purpose": "Provides surface access along the pipeline for cleaning",
                "benefit": "Easy inspection, silt cleaning, and pipeline maintenance"
            },
            "DR-MNH-002": {
                "type": "Deep Drop Manhole",
                "material": "Reinforced Concrete with Built-in Ladder",
                "purpose": "Connects pipes at steep slopes or different ground depths",
                "benefit": "Handles large height drops smoothly without splashing"
            },
            # ===== VEDANT CHANGE 2way_3way_4way_junction_manholes START | 27-10-2026 =====
            "DR-MNH-003": {
                "type": "2-Way Turn Manhole (90° Corner Bend)",
                "material": "Precast Concrete Chamber with Smooth Curved Invert Floor",
                "purpose": "Turns underground drainage flow 90° around road corners and curve bends",
                "benefit": "Prevents water backup and smoothly guides flow around road turns without clogging"
            },
            "DR-MNH-004": {
                "type": "3-Way Junction Manhole (Tee Collector)",
                "material": "Reinforced Concrete Chamber with 3 Pipe Connecting Ports",
                "purpose": "Merges lateral side-road and surface drain water into the main highway pipeline",
                "benefit": "Seamlessly combines two incoming water streams into one main outlet"
            },
            "DR-MNH-005": {
                "type": "4-Way Cross Junction Manhole (Intersection)",
                "material": "Heavy Reinforced Concrete Cross-Intersection Chamber with Silt Trap",
                "purpose": "Central junction hub connecting 4 underground pipes at major road crossroads",
                "benefit": "Enables multi-directional water routing and cross-culvert distribution under intersections"
            },
            # ===== VEDANT CHANGE add_cylindrical_manhole_and_outflow_pipe_assets START | 28-10-2026 =====
            # Add user-friendly inspector descriptions for Outflow Pipe and Cylindrical Manhole
            "DR-PIP-006": {
                "type": "Outflow Discharge Culvert Pipe",
                "material": "High-Grade Concrete with Anti-Scour Flared Mouth",
                "purpose": "Discharges collected storm runoff safely from underground pipes into drainage basins or rivers",
                "benefit": "Prevents soil erosion and embankment washouts at the pipe terminus"
            },
            "DR-MNH-006": {
                "type": "Cylindrical Manhole (Circular Inspection Chamber)",
                "material": "Precast Circular Concrete Rings with Heavy Iron Cover",
                "purpose": "Round inspection chamber providing pipeline access and withstands uniform deep ground pressure",
                "benefit": "High hoop structural strength, compact footprint, and easy watertight modular assembly"
            },
            "DR-MNH-007": {
                "type": "2-Way Turn Cylindrical Manhole (90° Corner Bend)",
                "material": "Precast Circular Concrete Rings with Smooth Curved Invert Floor",
                "purpose": "Turns circular underground pipeline flow 90° around road corners and curve bends",
                "benefit": "Smooth curved 90° invert eliminates head loss and withstands uniform ground pressure"
            },
            "DR-MNH-008": {
                "type": "3-Way Cylindrical Manhole (Tee Collector)",
                "material": "Precast Circular Concrete Rings with 3 Pipe Connecting Ports",
                "purpose": "Circular T-junction chamber merging lateral road runoff into main circular pipeline",
                "benefit": "Withstands deep soil pressure while smoothly merging side pipe flow without water backup"
            },
            "DR-MNH-009": {
                "type": "4-Way Cross Cylindrical Manhole (Intersection Hub)",
                "material": "Heavy Reinforced Circular Concrete Chamber with 4 Connecting Ports",
                "purpose": "Circular 4-way crossroads junction hub interconnecting perpendicular road drainage lines",
                "benefit": "Radial high-strength circular chamber enabling multi-directional crossroad stormwater routing"
            },
            # ===== VEDANT CHANGE add_cylindrical_manhole_and_outflow_pipe_assets END | 28-10-2026 =====
            # ===== VEDANT CHANGE 2way_3way_4way_junction_manholes END | 27-10-2026 =====
            "DR-MTH-001": {
                "type": "Curb Opening Inlet (Curb Mouth)",
                "material": "Precast Concrete Curb Block",
                "purpose": "Captures rainwater from the road curb edge into underground pipes",
                "benefit": "Keeps road edges and walkways free of standing water"
            },
            "DR-MTH-002": {
                "type": "Grated Drain Catch Basin",
                "material": "Heavy Cast Iron Grate over Concrete Pit",
                "purpose": "Collects surface water at low road points and gutters",
                "benefit": "Rapid water intake while stopping leaves and large trash"
            },
            "DR-MTH-003": {
                "type": "Combination Curb & Grate Drain",
                "material": "Cast Iron Grate + Curb Hood Opening",
                "purpose": "Dual water entry for high-volume expressway stormwater",
                "benefit": "High water capacity and safe for bicycle tires"
            },
            "DR-CHT-001": {
                "type": "Embankment Chute Drain",
                "material": "Cascading Concrete Stepped Channel",
                "purpose": "Channels road runoff safely down steep slope embankments",
                "benefit": "Prevents soil erosion, slope washouts, and road damage"
            },
            "DR-OUTF-001": {
                "type": "Drainage Outfall & Apron",
                "material": "Reinforced Concrete Wall with Stone Bed",
                "purpose": "Discharges pipe water safely into natural streams or ponds",
                "benefit": "Slows water rush to stop riverbank scouring and erosion"
            },
            "DR-BED-001": {
                "type": "Concrete Cradle Bedding",
                "material": "Solid Concrete Cradle (Type A)",
                "purpose": "Solid foundation layer supporting underground pipes",
                "benefit": "Prevents pipe sagging or cracking in soft ground"
            },
            "DR-BED-002": {
                "type": "Granular Cushion Bedding",
                "material": "Compacted Crushed Stone & Sand (Type B)",
                "purpose": "Uniform cushion bed under drainage pipes",
                "benefit": "Allows natural ground drainage and evenly distributes pipe weight"
            },
            # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 15:10 =====
            # Add user-friendly inspector descriptions for 12 angle and fitting assets
            "DR-ANG-001": {
                "type": "Plain Bend 45° Directional Elbow",
                "material": "SWR / uPVC / Concrete (Smooth Bore)",
                "purpose": "45-degree angled directional turn for smooth pipeline flow deflection",
                "benefit": "Minimizes hydraulic head loss and eliminates sediment settlement at turns"
            },
            "DR-ANG-002": {
                "type": "Plain Bend 87.5° / 90° Sweep Elbow",
                "material": "SWR / uPVC / Concrete (Smooth Bore)",
                "purpose": "90-degree sweep turn elbow connecting perpendicular drainage channels",
                "benefit": "Gradual curved radius ensures high flow velocity without hydraulic turbulence"
            },
            "DR-ANG-003": {
                "type": "Door Bend 87.5° with Inspection Cap",
                "material": "SWR / uPVC / Cast Iron with Threaded Cleanout Cap",
                "purpose": "90-degree turn with sealed rodding eye door for clearing obstructions",
                "benefit": "Enables quick maintenance and CCTV inspection without digging up pipes"
            },
            "DR-ANG-004": {
                "type": "Plain Tee (90° Lateral Junction)",
                "material": "SWR / uPVC / Precast Concrete (NP3 / NP4)",
                "purpose": "90-degree perpendicular branch tee connecting side lateral lines to main collector",
                "benefit": "Precise monolithic junction hub ensuring watertight connection"
            },
            "DR-ANG-005": {
                "type": "Door Tee with Cleanout Door",
                "material": "SWR / uPVC / Cast Iron with Access Cover",
                "purpose": "90-degree branch tee with rodding access plug directly opposite branch",
                "benefit": "Direct access for desilting rodders and hydro-jetting nozzles"
            },
            "DR-ANG-006": {
                "type": "Plain Cross Tee (4-Way Intersection)",
                "material": "SWR / uPVC / Reinforced Precast Concrete",
                "purpose": "4-way intersection tee interconnecting two opposing lateral branches to main line",
                "benefit": "Compact crossroads connector saving installation space and chamber cost"
            },
            "DR-ANG-007": {
                "type": "Door Cross Tee (4-Way with Access Plug)",
                "material": "SWR / uPVC / Cast Iron with Removable Cap",
                "purpose": "4-way crossroads connector equipped with high-pressure cleanout plug",
                "benefit": "Allows maintenance access in all 4 pipe directions from one central node"
            },
            "DR-ANG-008": {
                "type": "Plain Y (45° Wye Branch Junction)",
                "material": "SWR / uPVC / Precast Concrete",
                "purpose": "45-degree angle branch merging lateral side runoff smoothly in direction of flow",
                "benefit": "Zero backflow resistance, maximum self-cleansing velocity, and anti-clogging"
            },
            "DR-ANG-009": {
                "type": "Door Y (45° Wye with Inspection Cap)",
                "material": "SWR / uPVC / Cast Iron with Inspection Door",
                "purpose": "45-degree low-turbulence merge wye with axial rodding door",
                "benefit": "Streamlined flow confluence plus full access for maintenance clearing"
            },
            "DR-ANG-010": {
                "type": "Pipe Cowl (Ventilation / Aeration Cap)",
                "material": "UV-Stabilized High-Impact PVC",
                "purpose": "Terminal aeration cap venting underground sewer gas and equalizing air pressure",
                "benefit": "Louvered slotted hood prevents rain, birds, and leaves from entering line"
            },
            "DR-ANG-011": {
                "type": "Nahani Trap (Floor Gully Water-Seal)",
                "material": "uPVC / Cast Iron Perforated Strainer Grate",
                "purpose": "Floor water-seal gully trap catching roadside wash runoff without foul odors",
                "benefit": "Integral water seal blocks sewer odors; perforated grate traps grit and debris"
            },
            "DR-ANG-012": {
                "type": "Pipe Clip (Heavy-Duty Mounting Clamp)",
                "material": "Galvanized Carbon Steel / Heavy-Duty Engineered Polymer",
                "purpose": "Rigid semi-circular saddle bracket anchoring drainage pipes to retaining walls",
                "benefit": "Prevents pipe vibration, thermal sagging, and structural displacement"
            }
            # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 15:10 =====
        }
        if asset_id in friendly_map:
            return friendly_map[asset_id]
        return {
            "type": asset.get("category", "Drainage Component"),
            "material": asset.get("material", "Standard Material"),
            "purpose": asset.get("application", "Road drainage system"),
            "benefit": "Configurable in design dialog"
        }

    def _update_inspector(self):
        if not self.selected_asset:
            return
        self.insp_icon.set_icon_type(self.selected_asset.get("icon_type", "pipe_np3"))
        self.insp_name_lbl.setText(self.selected_asset.get("name", ""))
        friendly_info = self._get_user_friendly_asset_info(self.selected_asset)
        friendly_info["id"] = self.selected_asset.get("id", "—")
        for key, w in self.insp_field_widgets.items():
            w.setText(friendly_info.get(key, "—"))
        # ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 16:15 update inspector button text =====
        if hasattr(self, 'configure_btn') and self.configure_btn:
            # VEDANT CHANGE pipeline_saddle_assets_library_picker START | 01-12-2026 15:47 saddle selection button text
            if getattr(self, 'is_saddle_mode', False):
                self.configure_btn.setText("🔩 Select Saddle Asset")
            elif self.selected_asset and (self.selected_asset.get("category") == "Drainage Systems & Pipelines" or self.selected_asset.get("is_system_asset")):
            # // VEDANT CHANGE pipeline_saddle_assets_library_picker END | 01-12-2026 15:47
                self.configure_btn.setText("🌐 Add System to Design...")
            elif self.selected_asset and (self.selected_asset.get("category") == "Pipe Angles & Fittings" or getattr(self, 'is_angle_mode', False)):
                self.configure_btn.setText("📐 Connect Angle & Branch Pipe...")
            else:
                self.configure_btn.setText("Configure & Place Asset")
        # ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 16:15 =====
    # ===== VEDANT CHANGE add_asset_id_to_inspector END | 08-10-2026 =====

    # ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift START | 04-11-2026 10:48 =====
    # Open dynamic asset config dialog and pass result with chosen scope to parent
    # ===== VEDANT CHANGE hud_edit_value_series_flow START | 04-11-2026 15:07 =====
    # Open dynamic asset config dialog passing forced_scope='all' if in edit mode so changes directly apply to series
    def _on_configure_clicked(self):
        if not self.selected_asset:
            return
        # VEDANT CHANGE pipeline_saddle_assets_library_picker START | 01-12-2026 15:35 return selected saddle asset directly without extra popup
        if getattr(self, 'is_saddle_mode', False):
            self.config_result = {
                "asset_id": str(self.selected_asset.get("id") or "DR-SUP-001"),
                "asset_name": str(self.selected_asset.get("name") or ""),
                "material": str(self.selected_asset.get("material") or ""),
                "earth_cover": str(self.selected_asset.get("earth_cover") or ""),
                "bedding": str(self.selected_asset.get("bedding") or ""),
            }
            self.accept()
            return
        # // VEDANT CHANGE pipeline_saddle_assets_library_picker END | 01-12-2026 15:35
        forced_scope = "all" if getattr(self, 'is_edit_mode', False) else None

        curr_cfg = {}
        if self.target_slot:
            d_d = getattr(self.target_slot, '_drainage_data', {})
            if isinstance(d_d, dict):
                curr_cfg.update(d_d.get('pipe', {}))
                curr_cfg.update(d_d.get('manhole', {}))
                curr_cfg.update(d_d)

        # ===== VEDANT CHANGE direct_add_default_drainage_system START | 11-11-2026 16:15 direct add drainage system from assets =====
        if self.selected_asset and (self.selected_asset.get("category") == "Drainage Systems & Pipelines" or self.selected_asset.get("is_system_asset")):
            cfg_dlg = AddDrainageSystemDialog(self.selected_asset, parent=self)
            if cfg_dlg.exec_() == QDialog.Accepted and cfg_dlg.result_data:
                self.config_result = cfg_dlg.result_data
                self.accept()
                p = self.parent()
                while p and not hasattr(p, 'apply_drainage_system_configuration'):
                    p = getattr(p, 'parent', lambda: None)()
                if p and hasattr(p, 'apply_drainage_system_configuration'):
                    p.apply_drainage_system_configuration(self.config_result)
            return
        # ===== VEDANT CHANGE direct_add_default_drainage_system END | 11-11-2026 16:15 =====

        # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 15:10 =====
        # When selecting an angle / fitting asset from library, open AddAngleBranchDialog with asset pre-selected
        if self.selected_asset and (self.selected_asset.get("category") == "Pipe Angles & Fittings" or getattr(self, 'is_angle_mode', False)):
            cfg_dlg = AddAngleBranchDialog(
                target_actor=self.target_slot,
                current_drainage_data=curr_cfg,
                initial_fitting_aid=self.selected_asset.get("id"),
                initial_fitting_name=self.selected_asset.get("name"),
                parent=self
            )
            if cfg_dlg.exec_() == QDialog.Accepted and cfg_dlg.result_data:
                self.config_result = cfg_dlg.result_data
                self.accept()
                p = self.parent()
                while p and not hasattr(p, 'connect_angle_branch_pipeline'):
                    p = getattr(p, 'parent', lambda: None)()
                if p and hasattr(p, 'connect_angle_branch_pipeline'):
                    p.connect_angle_branch_pipeline(self.config_result)
            return
        # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 15:10 =====

        cfg_dlg = AssetQuickConfigDialog(
            self.selected_asset,
            current_config=curr_cfg,
            target_slot=self.target_slot,
            parent=self,
            forced_scope=forced_scope
        )
        if cfg_dlg.exec_() == QDialog.Accepted and cfg_dlg.result_data:
            self.config_result = cfg_dlg.result_data
            self.accept()
            p = self.parent()
            # VEDANT CHANGE pipeline_line_draw_cursor_mode START | 30-11-2026 10:20 start pipeline line drawing cursor mode on parent viewer
            if self.config_result.get("scope") == "place_pipeline":
                while p and not hasattr(p, 'start_pipeline_line_mode'):
                    p = getattr(p, 'parent', lambda: None)()
                if p and hasattr(p, 'start_pipeline_line_mode'):
                    p.start_pipeline_line_mode(self.config_result)
                return
            # // VEDANT CHANGE pipeline_line_draw_cursor_mode END | 30-11-2026 10:20
            if p and hasattr(p, 'apply_asset_configuration'):
                p.apply_asset_configuration(self.config_result)
            elif p and hasattr(p, 'open_drainage_culvert_dialog'):
                p.open_drainage_culvert_dialog()
    # ===== VEDANT CHANGE hud_edit_value_series_flow END | 04-11-2026 15:07 =====
    # ===== VEDANT CHANGE asset_quick_config_dialog_and_series_shift END | 04-11-2026 10:48 =====
# ===== VEDANT CHANGE drainage_assets_library END | 06-10-2026 =====


# ===== VEDANT CHANGE library_asset_3d_actor_generators START | 04-11-2026 12:50 =====
# Add 3D VTK actor generator supporting all 28 assets in the library with authentic geometry, materials, and alignments
def _make_cyl(radius, length, axis='x', offset=(0,0,0), res=32):
    import vtk
    cyl = vtk.vtkCylinderSource()
    cyl.SetRadius(float(radius))
    cyl.SetHeight(float(length))
    cyl.SetResolution(res)
    cyl.CappingOn()
    cyl.Update()
    tf = vtk.vtkTransform()
    tf.PostMultiply()
    if axis == 'x':
        tf.RotateZ(90.0)
    elif axis == 'y':
        pass
    elif axis == 'z':
        tf.RotateX(90.0)
    tf.Translate(float(offset[0]), float(offset[1]), float(offset[2]))
    tf_f = vtk.vtkTransformPolyDataFilter()
    tf_f.SetInputConnection(cyl.GetOutputPort())
    tf_f.SetTransform(tf)
    tf_f.Update()
    return tf_f.GetOutput()


def _make_box(lx, ly, lz, offset=(0,0,0)):
    import vtk
    cube = vtk.vtkCubeSource()
    cube.SetXLength(float(lx))
    cube.SetYLength(float(ly))
    cube.SetZLength(float(lz))
    cube.SetCenter(float(offset[0]), float(offset[1]), float(offset[2]))
    cube.Update()
    return cube.GetOutput()


# ===== VEDANT CHANGE chnage_manhole_to_look_like_real START | 05-11-2026 11:35 =====
# chnage manhole to look like real
# VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 accept configurable r_hole
def _make_real_precast_chamber(l_ext=1.5, w_ext=1.5, depth=1.8, t_wall=0.15, r_pipe=0.35, ports=('x_pos', 'x_neg'), r_hole=None):
# // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
    import vtk
    import numpy as np

    hl = l_ext / 2.0
    hw = w_ext / 2.0
    hz = depth / 2.0
    z_bot = -hz
    z_floor_in = -hz + t_wall
    z_top = hz
    z_pipe = z_floor_in + r_pipe
    # VEDANT CHANGE fix_r_hole_unbound_local_error START | 20-11-2026 17:35 resolve r_hole at function scope
    if r_hole is None or r_hole <= 0.0:
        r_hole = r_pipe * 1.02
    # // VEDANT CHANGE fix_r_hole_unbound_local_error END | 20-11-2026 17:35

    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()

    def add_quad(p0, p1, p2, p3):
        id0 = pts.InsertNextPoint(p0)
        id1 = pts.InsertNextPoint(p1)
        id2 = pts.InsertNextPoint(p2)
        id3 = pts.InsertNextPoint(p3)
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, id0)
        q.GetPointIds().SetId(1, id1)
        q.GetPointIds().SetId(2, id2)
        q.GetPointIds().SetId(3, id3)
        polys.InsertNextCell(q)

    def add_box_pts(x0, x1, y0, y1, z0, z1):
        p0 = np.array([x0, y0, z0])
        p1 = np.array([x1, y0, z0])
        p2 = np.array([x1, y1, z0])
        p3 = np.array([x0, y1, z0])
        p4 = np.array([x0, y0, z1])
        p5 = np.array([x1, y0, z1])
        p6 = np.array([x1, y1, z1])
        p7 = np.array([x0, y1, z1])
        add_quad(p0, p3, p2, p1) # Bottom
        add_quad(p4, p5, p6, p7) # Top
        add_quad(p3, p7, p6, p2) # +Y
        add_quad(p0, p1, p5, p4) # -Y
        add_quad(p0, p4, p7, p3) # -X
        add_quad(p1, p2, p6, p5) # +X

    # 1. Foundation Floor Slab
    add_box_pts(-hl, hl, -hw, hw, z_bot, z_floor_in)

    # 2. X-Walls (Inlet and Outlet)
    def add_x_wall_with_hole(x_outer, x_inner, has_hole=True):
        x_min, x_max = min(x_outer, x_inner), max(x_outer, x_inner)
        if not has_hole:
            add_box_pts(x_min, x_max, -hw, hw, z_floor_in, z_top)
            return

        hw_w = hw
        z_ctr = z_pipe
        n_div = 16
        angles = np.linspace(0, 2 * np.pi, n_div, endpoint=False)

        def get_rect_pt(theta):
            ct, st = np.cos(theta), np.sin(theta)
            t_cands = []
            if abs(ct) > 1e-5:
                if ct > 0: t_cands.append(hw_w / ct)
                else: t_cands.append(-hw_w / ct)
            if abs(st) > 1e-5:
                if st > 0: t_cands.append((z_top - z_ctr) / st)
                else: t_cands.append((z_floor_in - z_ctr) / st)
            t_m = min(t_cands)
            return ct * t_m, z_ctr + st * t_m

        for i in range(n_div):
            i_nxt = (i + 1) % n_div
            # Face at x_max
            add_quad(
                np.array([x_max, r_hole * np.cos(angles[i]), z_ctr + r_hole * np.sin(angles[i])]),
                np.array([x_max, r_hole * np.cos(angles[i_nxt]), z_ctr + r_hole * np.sin(angles[i_nxt])]),
                np.array([x_max, get_rect_pt(angles[i_nxt])[0], get_rect_pt(angles[i_nxt])[1]]),
                np.array([x_max, get_rect_pt(angles[i])[0], get_rect_pt(angles[i])[1]])
            )
            # Face at x_min
            add_quad(
                np.array([x_min, get_rect_pt(angles[i])[0], get_rect_pt(angles[i])[1]]),
                np.array([x_min, get_rect_pt(angles[i_nxt])[0], get_rect_pt(angles[i_nxt])[1]]),
                np.array([x_min, r_hole * np.cos(angles[i_nxt]), z_ctr + r_hole * np.sin(angles[i_nxt])]),
                np.array([x_min, r_hole * np.cos(angles[i]), z_ctr + r_hole * np.sin(angles[i])])
            )
            # Cylindrical inner hole surface
            add_quad(
                np.array([x_max, r_hole * np.cos(angles[i]), z_ctr + r_hole * np.sin(angles[i])]),
                np.array([x_min, r_hole * np.cos(angles[i]), z_ctr + r_hole * np.sin(angles[i])]),
                np.array([x_min, r_hole * np.cos(angles[i_nxt]), z_ctr + r_hole * np.sin(angles[i_nxt])]),
                np.array([x_max, r_hole * np.cos(angles[i_nxt]), z_ctr + r_hole * np.sin(angles[i_nxt])])
            )
        # Top rim of this X wall
        add_quad(
            np.array([x_min, -hw, z_top]),
            np.array([x_max, -hw, z_top]),
            np.array([x_max, hw, z_top]),
            np.array([x_min, hw, z_top])
        )

    # 3. Y-Walls (Side walls)
    def add_y_wall_with_hole(y_outer, y_inner, has_hole=True):
        y_min, y_max = min(y_outer, y_inner), max(y_outer, y_inner)
        if not has_hole:
            add_box_pts(-hl + t_wall, hl - t_wall, y_min, y_max, z_floor_in, z_top)
            return

        hl_w = hl - t_wall
        z_ctr = z_pipe
        n_div = 16
        angles = np.linspace(0, 2 * np.pi, n_div, endpoint=False)

        def get_rect_pt_y(theta):
            ct, st = np.cos(theta), np.sin(theta)
            t_cands = []
            if abs(ct) > 1e-5:
                if ct > 0: t_cands.append(hl_w / ct)
                else: t_cands.append(-hl_w / ct)
            if abs(st) > 1e-5:
                if st > 0: t_cands.append((z_top - z_ctr) / st)
                else: t_cands.append((z_floor_in - z_ctr) / st)
            t_m = min(t_cands)
            return ct * t_m, z_ctr + st * t_m

        for i in range(n_div):
            i_nxt = (i + 1) % n_div
            # Face at y_max
            add_quad(
                np.array([r_hole * np.cos(angles[i]), y_max, z_ctr + r_hole * np.sin(angles[i])]),
                np.array([get_rect_pt_y(angles[i])[0], y_max, get_rect_pt_y(angles[i])[1]]),
                np.array([get_rect_pt_y(angles[i_nxt])[0], y_max, get_rect_pt_y(angles[i_nxt])[1]]),
                np.array([r_hole * np.cos(angles[i_nxt]), y_max, z_ctr + r_hole * np.sin(angles[i_nxt])])
            )
            # Face at y_min
            add_quad(
                np.array([get_rect_pt_y(angles[i])[0], y_min, get_rect_pt_y(angles[i])[1]]),
                np.array([r_hole * np.cos(angles[i]), y_min, z_ctr + r_hole * np.sin(angles[i])]),
                np.array([r_hole * np.cos(angles[i_nxt]), y_min, z_ctr + r_hole * np.sin(angles[i_nxt])]),
                np.array([get_rect_pt_y(angles[i_nxt])[0], y_min, get_rect_pt_y(angles[i_nxt])[1]])
            )
            # Cylindrical inner hole surface
            add_quad(
                np.array([r_hole * np.cos(angles[i]), y_max, z_ctr + r_hole * np.sin(angles[i])]),
                np.array([r_hole * np.cos(angles[i]), y_min, z_ctr + r_hole * np.sin(angles[i])]),
                np.array([r_hole * np.cos(angles[i_nxt]), y_min, z_ctr + r_hole * np.sin(angles[i_nxt])]),
                np.array([r_hole * np.cos(angles[i_nxt]), y_max, z_ctr + r_hole * np.sin(angles[i_nxt])])
            )
        # Top rim of this Y wall
        add_quad(
            np.array([-hl + t_wall, y_min, z_top]),
            np.array([hl - t_wall, y_min, z_top]),
            np.array([hl - t_wall, y_max, z_top]),
            np.array([-hl + t_wall, y_max, z_top])
        )

    # Front wall (-X face): incoming pipe
    add_x_wall_with_hole(-hl, -hl + t_wall, has_hole=('x_neg' in ports))
    # Rear wall (+X face): outgoing pipe
    add_x_wall_with_hole(hl, hl - t_wall, has_hole=('x_pos' in ports))

    # Left wall (-Y face)
    add_y_wall_with_hole(-hw, -hw + t_wall, has_hole=('y_neg' in ports))
    # Right wall (+Y face)
    add_y_wall_with_hole(hw, hw - t_wall, has_hole=('y_pos' in ports))

    # 4. Invert Flow Benching Channel along floor
    n_bch = 12
    b_angles = np.linspace(np.pi, 2 * np.pi, n_bch)
    b_pts = []
    bench_r = min(r_pipe, (hw - t_wall) * 0.75)
    for bx in [-hl + t_wall, hl - t_wall]:
        for ba in b_angles:
            by = bench_r * np.cos(ba)
            bz = z_floor_in + bench_r * np.sin(ba) + bench_r
            b_pts.append(pts.InsertNextPoint(bx, by, bz))
    for bi in range(n_bch - 1):
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, b_pts[bi])
        q.GetPointIds().SetId(1, b_pts[bi + 1])
        q.GetPointIds().SetId(2, b_pts[n_bch + bi + 1])
        q.GetPointIds().SetId(3, b_pts[n_bch + bi])
        polys.InsertNextCell(q)

    # 5. Corner starter rebar dowel pins on top rim (as seen in real precast construction)
    app = vtk.vtkAppendPolyData()
    chamber_pd = vtk.vtkPolyData()
    chamber_pd.SetPoints(pts)
    chamber_pd.SetPolys(polys)
    app.AddInputData(chamber_pd)

    # 4 corner rebar pins sticking up 0.12m
    dowel_r = 0.008
    dowel_h = 0.12
    for cx in [-hl + t_wall / 2.0, hl - t_wall / 2.0]:
        for cy in [-hw + t_wall / 2.0, hw - t_wall / 2.0]:
            cyl = vtk.vtkCylinderSource()
            cyl.SetRadius(dowel_r)
            cyl.SetHeight(dowel_h)
            cyl.SetResolution(8)
            cyl.CappingOn()
            cyl.Update()
            tf = vtk.vtkTransform()
            tf.PostMultiply()
            tf.RotateX(90.0)
            tf.Translate(cx, cy, z_top + dowel_h / 2.0)
            tf_f = vtk.vtkTransformPolyDataFilter()
            tf_f.SetInputConnection(cyl.GetOutputPort())
            tf_f.SetTransform(tf)
            tf_f.Update()
            app.AddInputData(tf_f.GetOutput())

    app.Update()
    return app.GetOutput()
# ===== VEDANT CHANGE chnage_manhole_to_look_like_real END | 05-11-2026 11:35 =====


# ===== VEDANT CHANGE hollow_cylindrical_manhole_and_catchpit_flow_pipe START | 05-11-2026 12:00 =====
# Generate authentic hollow pipe barrel with annular wall thickness and open inner bore for water flow
def _make_pipe_hollow(r_out, r_in, length, axis='x', offset=(0,0,0), res=32):
    import vtk
    import numpy as np

    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    angles = np.linspace(0, 2 * np.pi, res, endpoint=False)
    hl = length / 2.0

    for a in angles:
        ca, sa = np.cos(a), np.sin(a)
        pts.InsertNextPoint(-hl, r_out * ca, r_out * sa)
        pts.InsertNextPoint(-hl, r_in * ca, r_in * sa)
        pts.InsertNextPoint(hl, r_out * ca, r_out * sa)
        pts.InsertNextPoint(hl, r_in * ca, r_in * sa)

    for i in range(res):
        i_nxt = (i + 1) % res
        b0 = i * 4
        b1 = i_nxt * 4
        # Outer surface
        q_out = vtk.vtkQuad()
        q_out.GetPointIds().SetId(0, b0 + 0)
        q_out.GetPointIds().SetId(1, b1 + 0)
        q_out.GetPointIds().SetId(2, b1 + 2)
        q_out.GetPointIds().SetId(3, b0 + 2)
        polys.InsertNextCell(q_out)
        # Inner surface (facing inward, hollow water passage)
        q_in = vtk.vtkQuad()
        q_in.GetPointIds().SetId(0, b1 + 1)
        q_in.GetPointIds().SetId(1, b0 + 1)
        q_in.GetPointIds().SetId(2, b0 + 3)
        q_in.GetPointIds().SetId(3, b1 + 3)
        polys.InsertNextCell(q_in)
        # End cap 0 (-hl)
        q_c0 = vtk.vtkQuad()
        q_c0.GetPointIds().SetId(0, b0 + 0)
        q_c0.GetPointIds().SetId(1, b0 + 1)
        q_c0.GetPointIds().SetId(2, b1 + 1)
        q_c0.GetPointIds().SetId(3, b1 + 0)
        polys.InsertNextCell(q_c0)
        # End cap 1 (+hl)
        q_c1 = vtk.vtkQuad()
        q_c1.GetPointIds().SetId(0, b0 + 2)
        q_c1.GetPointIds().SetId(1, b1 + 2)
        q_c1.GetPointIds().SetId(2, b1 + 3)
        q_c1.GetPointIds().SetId(3, b0 + 3)
        polys.InsertNextCell(q_c1)

    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(polys)

    # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot START | 20-11-2026 11:02 smooth normals for realistic rendering
    try:
        norm_filter = vtk.vtkPolyDataNormals()
        norm_filter.SetInputData(pd)
        norm_filter.ComputePointNormalsOn()
        norm_filter.ComputeCellNormalsOff()
        norm_filter.SetFeatureAngle(60.0)
        norm_filter.SplittingOff()
        norm_filter.Update()
        pd = norm_filter.GetOutput()
    except Exception:
        pass
    # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot END | 20-11-2026 11:02

    tf = vtk.vtkTransform()
    tf.PostMultiply()
    if axis == 'y':
        tf.RotateZ(90.0)
    elif axis == 'z':
        tf.RotateY(-90.0)
    tf.Translate(offset[0], offset[1], offset[2])

    tf_f = vtk.vtkTransformPolyDataFilter()
    tf_f.SetInputData(pd)
    tf_f.SetTransform(tf)
    tf_f.Update()
    return tf_f.GetOutput()


# VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot START | 20-11-2026 11:02 generate authentic precast concrete pipe matching pipeline geometry
def _make_concrete_pipe_spigot_socket(r_out, r_in, length, axis='x', offset=(0, 0, 0), res=24):
    import vtk
    import numpy as np

    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    angles = np.linspace(0, 2 * np.pi, res, endpoint=False)
    cos_a = np.cos(angles)
    sin_a = np.sin(angles)

    t_wall = max(0.02, r_out - r_in)
    collar_extra = max(0.065, min(0.100, t_wall * 0.75))
    r_col = r_out + collar_extra
    r_bar = r_out

    hl = length / 2.0
    l_col = min(0.28, max(0.18, length * 0.10))
    l_tap = min(0.08, max(0.04, length * 0.035))
    if length <= l_col + l_tap + 0.10:
        l_col = length * 0.45
        l_tap = length * 0.20

    # Profile stations along X axis (-hl to +hl)
    x_stations = [-hl, hl - l_col - l_tap, hl - l_col, hl]
    r_stations = [r_bar, r_bar, r_col, r_col]

    for x_pos, r_val in zip(x_stations, r_stations):
        for ca, sa in zip(cos_a, sin_a):
            pts.InsertNextPoint(x_pos, r_val * ca, r_val * sa)
        for ca, sa in zip(cos_a, sin_a):
            pts.InsertNextPoint(x_pos, r_in * ca, r_in * sa)

    n_rings = len(x_stations)
    for r_i in range(n_rings - 1):
        b1 = r_i * 2 * res
        b2 = (r_i + 1) * 2 * res
        for i in range(res):
            ni = (i + 1) % res
            q_out = vtk.vtkQuad()
            q_out.GetPointIds().SetId(0, b1 + i)
            q_out.GetPointIds().SetId(1, b1 + ni)
            q_out.GetPointIds().SetId(2, b2 + ni)
            q_out.GetPointIds().SetId(3, b2 + i)
            polys.InsertNextCell(q_out)

            q_in = vtk.vtkQuad()
            q_in.GetPointIds().SetId(0, b2 + res + i)
            q_in.GetPointIds().SetId(1, b2 + res + ni)
            q_in.GetPointIds().SetId(2, b1 + res + ni)
            q_in.GetPointIds().SetId(3, b1 + res + i)
            polys.InsertNextCell(q_in)

    for i in range(res):
        ni = (i + 1) % res
        q_f = vtk.vtkQuad()
        q_f.GetPointIds().SetId(0, i)
        q_f.GetPointIds().SetId(1, res + i)
        q_f.GetPointIds().SetId(2, res + ni)
        q_f.GetPointIds().SetId(3, ni)
        polys.InsertNextCell(q_f)

        last_b = (n_rings - 1) * 2 * res
        q_b = vtk.vtkQuad()
        q_b.GetPointIds().SetId(0, last_b + i)
        q_b.GetPointIds().SetId(1, last_b + ni)
        q_b.GetPointIds().SetId(2, last_b + res + ni)
        q_b.GetPointIds().SetId(3, last_b + res + i)
        polys.InsertNextCell(q_b)

    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(polys)

    try:
        norm_filter = vtk.vtkPolyDataNormals()
        norm_filter.SetInputData(pd)
        norm_filter.ComputePointNormalsOn()
        norm_filter.ComputeCellNormalsOff()
        norm_filter.SetFeatureAngle(60.0)
        norm_filter.SplittingOff()
        norm_filter.Update()
        pd = norm_filter.GetOutput()
    except Exception:
        pass

    tf = vtk.vtkTransform()
    tf.PostMultiply()
    if axis == 'y':
        tf.RotateZ(90.0)
    elif axis == 'z':
        tf.RotateY(-90.0)
    tf.Translate(offset[0], offset[1], offset[2])

    tf_f = vtk.vtkTransformPolyDataFilter()
    tf_f.SetInputData(pd)
    tf_f.SetTransform(tf)
    tf_f.Update()
    return tf_f.GetOutput()
# VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot END | 20-11-2026 11:02


# Generate authentic hollow cylindrical manhole chamber with wall thickness, knockout holes, and invert flow benching
# ===== VEDANT CHANGE manhole_change_to_real START | 05-11-2026 14:15 =====
# chnage manhole to look like real with cylindrical barrel, reducer cone, cast iron cover, foundation base slab, and pipe connections
# VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 accept configurable r_hole
def _make_real_cylindrical_manhole(dia_m=1.5, depth=1.8, t_wall=0.15, r_pipe=0.30, ports=('x_pos', 'x_neg'), r_hole=None):
# // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
    import vtk
    import numpy as np

    r_out = dia_m / 2.0
    r_in = max(0.20, r_out - t_wall)
    hz = depth / 2.0
    z_bot = -hz
    z_top = hz

    t_slab = 0.18
    z_floor_in = z_bot + t_slab

    h_cover = 0.06
    h_neck = 0.10
    h_cone = min(0.65, max(0.40, depth * 0.28))
    z_cone_top = z_top - h_cover - h_neck
    z_cone_base = z_cone_top - h_cone

    # Pipe invert rests at floor invert benching level
    z_pipe = z_floor_in + r_pipe + 0.02
    # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 respect user configurable hole radius
    if r_hole is None or r_hole <= 0.0:
        r_hole = r_pipe * 1.02
    # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55

    r_neck_out = 0.38
    r_neck_in = max(0.22, r_neck_out - t_wall)

    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    colors = vtk.vtkUnsignedCharArray()
    colors.SetNumberOfComponents(3)
    colors.SetName("Colors")

    c_concrete = (195, 198, 202)
    c_iron = (55, 60, 68)
    c_iron_rim = (42, 45, 52)
    c_rubber = (32, 34, 38)
    c_benching = (175, 178, 182)

    def add_quad(p0, p1, p2, p3, rgb=c_concrete):
        id0 = pts.InsertNextPoint(p0)
        id1 = pts.InsertNextPoint(p1)
        id2 = pts.InsertNextPoint(p2)
        id3 = pts.InsertNextPoint(p3)
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, id0)
        q.GetPointIds().SetId(1, id1)
        q.GetPointIds().SetId(2, id2)
        q.GetPointIds().SetId(3, id3)
        polys.InsertNextCell(q)
        colors.InsertNextTypedTuple(rgb)

    def add_tri(p0, p1, p2, rgb=c_concrete):
        id0 = pts.InsertNextPoint(p0)
        id1 = pts.InsertNextPoint(p1)
        id2 = pts.InsertNextPoint(p2)
        t = vtk.vtkTriangle()
        t.GetPointIds().SetId(0, id0)
        t.GetPointIds().SetId(1, id1)
        t.GetPointIds().SetId(2, id2)
        polys.InsertNextCell(t)
        colors.InsertNextTypedTuple(rgb)

    def add_box(x0, x1, y0, y1, z0, z1, rgb=c_concrete):
        p0 = np.array([x0, y0, z0])
        p1 = np.array([x1, y0, z0])
        p2 = np.array([x1, y1, z0])
        p3 = np.array([x0, y1, z0])
        p4 = np.array([x0, y0, z1])
        p5 = np.array([x1, y0, z1])
        p6 = np.array([x1, y1, z1])
        p7 = np.array([x0, y1, z1])
        add_quad(p0, p3, p2, p1, rgb) # Bottom
        add_quad(p4, p5, p6, p7, rgb) # Top
        add_quad(p3, p7, p6, p2, rgb) # +Y
        add_quad(p0, p1, p5, p4, rgb) # -Y
        add_quad(p0, p4, p7, p3, rgb) # -X
        add_quad(p1, p2, p6, p5, rgb) # +X

    # 1. Solid Foundation Base Slab
    base_hl = r_out + 0.16
    base_hw = r_out + 0.16
    add_box(-base_hl, base_hl, -base_hw, base_hw, z_bot, z_floor_in, rgb=c_concrete)

    # 2. Cylindrical Barrel Section (from z_floor_in to z_cone_base)
    n_seg = 36
    angles = np.linspace(0, 2 * np.pi, n_seg, endpoint=False)

    port_angle_map = {
        'x_pos': 0.0,
        'y_pos': np.pi / 2.0,
        'x_neg': np.pi,
        'y_neg': 3.0 * np.pi / 2.0
    }
    active_ports = [(p, port_angle_map[p]) for p in ports if p in port_angle_map]

    z_b0 = z_floor_in
    z_b1 = max(z_floor_in + 0.03, z_pipe - r_hole)
    z_b2 = min(z_cone_base - 0.05, z_pipe + r_hole)
    z_b3 = z_cone_base

    def is_in_port(a_mid):
        for p_name, p_ang in active_ports:
            da = abs(a_mid - p_ang)
            da = min(da, 2 * np.pi - da)
            if da < (np.arcsin(min(0.95, r_hole / r_out)) * 1.15):
                return True, p_name, p_ang
        return False, None, None

    for i in range(n_seg):
        i_nxt = (i + 1) % n_seg
        a0, a1 = angles[i], angles[i_nxt]
        c0, s0 = np.cos(a0), np.sin(a0)
        c1, s1 = np.cos(a1), np.sin(a1)
        a_mid = (a0 + a1) / 2.0

        # Band 0: Solid bottom ring
        add_quad(
            np.array([r_out * c0, r_out * s0, z_b0]),
            np.array([r_out * c1, r_out * s1, z_b0]),
            np.array([r_out * c1, r_out * s1, z_b1]),
            np.array([r_out * c0, r_out * s0, z_b1]),
            rgb=c_concrete
        )
        add_quad(
            np.array([r_in * c1, r_in * s1, z_b0]),
            np.array([r_in * c0, r_in * s0, z_b0]),
            np.array([r_in * c0, r_in * s0, z_b1]),
            np.array([r_in * c1, r_in * s1, z_b1]),
            rgb=c_concrete
        )

        # Band 2: Solid upper ring
        add_quad(
            np.array([r_out * c0, r_out * s0, z_b2]),
            np.array([r_out * c1, r_out * s1, z_b2]),
            np.array([r_out * c1, r_out * s1, z_b3]),
            np.array([r_out * c0, r_out * s0, z_b3]),
            rgb=c_concrete
        )
        add_quad(
            np.array([r_in * c1, r_in * s1, z_b2]),
            np.array([r_in * c0, r_in * s0, z_b2]),
            np.array([r_in * c0, r_in * s0, z_b3]),
            np.array([r_in * c1, r_in * s1, z_b3]),
            rgb=c_concrete
        )

        # Band 1: Mid ring
        in_p, p_nm, p_ag = is_in_port(a_mid)
        if not in_p:
            add_quad(
                np.array([r_out * c0, r_out * s0, z_b1]),
                np.array([r_out * c1, r_out * s1, z_b1]),
                np.array([r_out * c1, r_out * s1, z_b2]),
                np.array([r_out * c0, r_out * s0, z_b2]),
                rgb=c_concrete
            )
            add_quad(
                np.array([r_in * c1, r_in * s1, z_b1]),
                np.array([r_in * c0, r_in * s0, z_b1]),
                np.array([r_in * c0, r_in * s0, z_b2]),
                np.array([r_in * c1, r_in * s1, z_b2]),
                rgb=c_concrete
            )
        else:
            add_quad(
                np.array([r_out * c0, r_out * s0, z_b2]),
                np.array([r_out * c1, r_out * s1, z_b2]),
                np.array([r_in * c1, r_in * s1, z_b2]),
                np.array([r_in * c0, r_in * s0, z_b2]),
                rgb=c_concrete
            )
            add_quad(
                np.array([r_in * c0, r_in * s0, z_b1]),
                np.array([r_in * c1, r_in * s1, z_b1]),
                np.array([r_out * c1, r_out * s1, z_b1]),
                np.array([r_out * c0, r_out * s0, z_b1]),
                rgb=c_concrete
            )

    # 3. Circular Precast Pipe Knockout Collar Sleeves at all active ports
    n_collar = 24
    collar_angles = np.linspace(0, 2 * np.pi, n_collar, endpoint=False)
    r_collar_out = r_hole + 0.05
    r_collar_in = r_hole

    for p_name, p_ang in active_ports:
        u_rad = np.array([np.cos(p_ang), np.sin(p_ang), 0.0])
        u_lat = np.array([-np.sin(p_ang), np.cos(p_ang), 0.0])

        d_in = r_in - 0.02
        d_out = r_out + 0.06

        c_in = u_rad * d_in + np.array([0, 0, z_pipe])
        c_out = u_rad * d_out + np.array([0, 0, z_pipe])

        for k in range(n_collar):
            k_nxt = (k + 1) % n_collar
            ca0, sa0 = np.cos(collar_angles[k]), np.sin(collar_angles[k])
            ca1, sa1 = np.cos(collar_angles[k_nxt]), np.sin(collar_angles[k_nxt])

            p_out_o0 = c_out + u_lat * (r_collar_out * ca0) + np.array([0, 0, r_collar_out * sa0])
            p_out_o1 = c_out + u_lat * (r_collar_out * ca1) + np.array([0, 0, r_collar_out * sa1])
            p_in_o0 = c_in + u_lat * (r_collar_out * ca0) + np.array([0, 0, r_collar_out * sa0])
            p_in_o1 = c_in + u_lat * (r_collar_out * ca1) + np.array([0, 0, r_collar_out * sa1])

            p_out_i0 = c_out + u_lat * (r_collar_in * ca0) + np.array([0, 0, r_collar_in * sa0])
            p_out_i1 = c_out + u_lat * (r_collar_in * ca1) + np.array([0, 0, r_collar_in * sa1])
            p_in_i0 = c_in + u_lat * (r_collar_in * ca0) + np.array([0, 0, r_collar_in * sa0])
            p_in_i1 = c_in + u_lat * (r_collar_in * ca1) + np.array([0, 0, r_collar_in * sa1])

            add_quad(p_in_o0, p_out_o0, p_out_o1, p_in_o1, rgb=c_concrete)
            add_quad(p_out_i0, p_in_i0, p_in_i1, p_out_i1, rgb=c_benching)
            add_quad(p_out_i0, p_out_o0, p_out_o1, p_out_i1, rgb=c_rubber)

    # 4. Outflow / Lateral Branch Pipe Stub (for 3-Way Tee, 4-Way Cross, or 90-Deg Turn)
    branch_ports = [p for p in active_ports if p[0] in ('y_pos', 'y_neg')]
    for p_name, p_ang in branch_ports:
        u_rad = np.array([np.cos(p_ang), np.sin(p_ang), 0.0])
        u_lat = np.array([-np.sin(p_ang), np.cos(p_ang), 0.0])

        branch_len = 0.95
        d_start = r_out + 0.05
        d_end = d_start + branch_len

        c_start = u_rad * d_start + np.array([0, 0, z_pipe])
        c_end = u_rad * d_end + np.array([0, 0, z_pipe])

        r_b_out = r_pipe
        r_b_in = r_pipe * 0.84

        for k in range(n_collar):
            k_nxt = (k + 1) % n_collar
            ca0, sa0 = np.cos(collar_angles[k]), np.sin(collar_angles[k])
            ca1, sa1 = np.cos(collar_angles[k_nxt]), np.sin(collar_angles[k_nxt])

            ps_o0 = c_start + u_lat * (r_b_out * ca0) + np.array([0, 0, r_b_out * sa0])
            ps_o1 = c_start + u_lat * (r_b_out * ca1) + np.array([0, 0, r_b_out * sa1])
            pe_o0 = c_end + u_lat * (r_b_out * ca0) + np.array([0, 0, r_b_out * sa0])
            pe_o1 = c_end + u_lat * (r_b_out * ca1) + np.array([0, 0, r_b_out * sa1])

            ps_i0 = c_start + u_lat * (r_b_in * ca0) + np.array([0, 0, r_b_in * sa0])
            ps_i1 = c_start + u_lat * (r_b_in * ca1) + np.array([0, 0, r_b_in * sa1])
            pe_i0 = c_end + u_lat * (r_b_in * ca0) + np.array([0, 0, r_b_in * sa0])
            pe_i1 = c_end + u_lat * (r_b_in * ca1) + np.array([0, 0, r_b_in * sa1])

            add_quad(ps_o0, pe_o0, pe_o1, ps_o1, rgb=(180, 182, 185))
            add_quad(pe_i0, ps_i0, ps_i1, pe_i1, rgb=c_benching)
            add_quad(pe_i0, pe_o0, pe_o1, pe_i1, rgb=c_rubber)

        d_cp_mid = d_start + branch_len * 0.40
        w_cp = 0.12
        r_cp = r_pipe * 1.07
        c_cps = u_rad * (d_cp_mid - w_cp / 2.0) + np.array([0, 0, z_pipe])
        c_cpe = u_rad * (d_cp_mid + w_cp / 2.0) + np.array([0, 0, z_pipe])
        for k in range(n_collar):
            k_nxt = (k + 1) % n_collar
            ca0, sa0 = np.cos(collar_angles[k]), np.sin(collar_angles[k])
            ca1, sa1 = np.cos(collar_angles[k_nxt]), np.sin(collar_angles[k_nxt])
            p0 = c_cps + u_lat * (r_cp * ca0) + np.array([0, 0, r_cp * sa0])
            p1 = c_cpe + u_lat * (r_cp * ca0) + np.array([0, 0, r_cp * sa0])
            p2 = c_cpe + u_lat * (r_cp * ca1) + np.array([0, 0, r_cp * sa1])
            p3 = c_cps + u_lat * (r_cp * ca1) + np.array([0, 0, r_cp * sa1])
            add_quad(p0, p1, p2, p3, rgb=(90, 95, 105))

    # 5. Invert Flow Benching U-Channel along the bottom floor
    bench_r = min(r_pipe * 0.95, r_in * 0.65)
    n_bch = 16
    b_angs = np.linspace(np.pi, 2 * np.pi, n_bch)
    bch_x = [-r_in * 0.98, r_in * 0.98]
    bch_pts = []
    for bx in bch_x:
        for ba in b_angs:
            by = bench_r * np.cos(ba)
            bz = z_floor_in + bench_r * np.sin(ba) + bench_r
            bch_pts.append(pts.InsertNextPoint(bx, by, bz))
    for bi in range(n_bch - 1):
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, bch_pts[bi])
        q.GetPointIds().SetId(1, bch_pts[bi + 1])
        q.GetPointIds().SetId(2, bch_pts[n_bch + bi + 1])
        q.GetPointIds().SetId(3, bch_pts[n_bch + bi])
        polys.InsertNextCell(q)
        colors.InsertNextTypedTuple(c_benching)

    # 6. Tapered Precast Concrete Reducer Cone Top Section
    for i in range(n_seg):
        i_nxt = (i + 1) % n_seg
        c0, s0 = np.cos(angles[i]), np.sin(angles[i])
        c1, s1 = np.cos(angles[i_nxt]), np.sin(angles[i_nxt])

        add_quad(
            np.array([r_out * c0, r_out * s0, z_cone_base]),
            np.array([r_out * c1, r_out * s1, z_cone_base]),
            np.array([r_neck_out * c1, r_neck_out * s1, z_cone_top]),
            np.array([r_neck_out * c0, r_neck_out * s0, z_cone_top]),
            rgb=c_concrete
        )
        add_quad(
            np.array([r_neck_in * c1, r_neck_in * s1, z_cone_top]),
            np.array([r_neck_in * c0, r_neck_in * s0, z_cone_top]),
            np.array([r_in * c0, r_in * s0, z_cone_base]),
            np.array([r_in * c1, r_in * s1, z_cone_base]),
            rgb=c_concrete
        )

    # 7. Concrete Access Neck Riser Collar (from z_cone_top to z_top - h_cover)
    z_neck_top = z_top - h_cover
    for i in range(n_seg):
        i_nxt = (i + 1) % n_seg
        c0, s0 = np.cos(angles[i]), np.sin(angles[i])
        c1, s1 = np.cos(angles[i_nxt]), np.sin(angles[i_nxt])

        add_quad(
            np.array([r_neck_out * c0, r_neck_out * s0, z_cone_top]),
            np.array([r_neck_out * c1, r_neck_out * s1, z_cone_top]),
            np.array([r_neck_out * c1, r_neck_out * s1, z_neck_top]),
            np.array([r_neck_out * c0, r_neck_out * s0, z_neck_top]),
            rgb=c_concrete
        )
        add_quad(
            np.array([r_neck_in * c1, r_neck_in * s1, z_cone_top]),
            np.array([r_neck_in * c0, r_neck_in * s0, z_cone_top]),
            np.array([r_neck_in * c0, r_neck_in * s0, z_neck_top]),
            np.array([r_neck_in * c1, r_neck_in * s1, z_neck_top]),
            rgb=c_concrete
        )

    # 8. Heavy-Duty Ductile Iron Circular Manhole Cover & Frame ("CAST IRON COVER")
    r_frame_out = r_neck_out + 0.04
    r_lid = r_neck_out - 0.02

    for i in range(n_seg):
        i_nxt = (i + 1) % n_seg
        c0, s0 = np.cos(angles[i]), np.sin(angles[i])
        c1, s1 = np.cos(angles[i_nxt]), np.sin(angles[i_nxt])

        add_quad(
            np.array([r_frame_out * c0, r_frame_out * s0, z_neck_top]),
            np.array([r_frame_out * c1, r_frame_out * s1, z_neck_top]),
            np.array([r_frame_out * c1, r_frame_out * s1, z_top]),
            np.array([r_frame_out * c0, r_frame_out * s0, z_top]),
            rgb=c_iron_rim
        )
        add_quad(
            np.array([r_frame_out * c0, r_frame_out * s0, z_top]),
            np.array([r_frame_out * c1, r_frame_out * s1, z_top]),
            np.array([r_lid * c1, r_lid * s1, z_top]),
            np.array([r_lid * c0, r_lid * s0, z_top]),
            rgb=c_iron_rim
        )
        add_quad(
            np.array([r_frame_out * c1, r_frame_out * s1, z_neck_top]),
            np.array([r_frame_out * c0, r_frame_out * s0, z_neck_top]),
            np.array([r_neck_out * c0, r_neck_out * s0, z_neck_top]),
            np.array([r_neck_out * c1, r_neck_out * s1, z_neck_top]),
            rgb=c_iron_rim
        )

    # Circular Cast Iron Cover Lid with Concentric Non-Slip Rings
    p_center_top = np.array([0.0, 0.0, z_top])
    for i in range(n_seg):
        i_nxt = (i + 1) % n_seg
        c0, s0 = np.cos(angles[i]), np.sin(angles[i])
        c1, s1 = np.cos(angles[i_nxt]), np.sin(angles[i_nxt])
        p_c0 = np.array([r_lid * c0, r_lid * s0, z_top])
        p_c1 = np.array([r_lid * c1, r_lid * s1, z_top])
        add_tri(p_center_top, p_c0, p_c1, rgb=c_iron)

    for ring_r in [r_lid * 0.65, r_lid * 0.35]:
        dr = 0.015
        for i in range(n_seg):
            i_nxt = (i + 1) % n_seg
            c0, s0 = np.cos(angles[i]), np.sin(angles[i])
            c1, s1 = np.cos(angles[i_nxt]), np.sin(angles[i_nxt])
            add_quad(
                np.array([(ring_r - dr) * c0, (ring_r - dr) * s0, z_top + 0.006]),
                np.array([(ring_r - dr) * c1, (ring_r - dr) * s1, z_top + 0.006]),
                np.array([(ring_r + dr) * c1, (ring_r + dr) * s1, z_top + 0.006]),
                np.array([(ring_r + dr) * c0, (ring_r + dr) * s0, z_top + 0.006]),
                rgb=c_iron_rim
            )

    for sign in [-1.0, 1.0]:
        px = sign * (r_lid * 0.50)
        add_box(px - 0.035, px + 0.035, -0.012, 0.012, z_top - 0.015, z_top + 0.008, rgb=(25, 27, 30))

    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(polys)
    pd.GetCellData().SetScalars(colors)

    return pd
# ===== VEDANT CHANGE manhole_change_to_real END | 05-11-2026 14:15 =====



# ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 14:45 =====
# 3D Angle & Fitting Geometry Generators matching user reference image
def _make_pipe_elbow(r_out, r_in, angle_deg=90.0, has_door=False, res=24):
    import vtk
    import numpy as np
    bend_radius = r_out * 1.8
    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    colors = vtk.vtkUnsignedCharArray()
    colors.SetNumberOfComponents(3)
    colors.SetName("Colors")

    c_body = (110, 140, 175) # SWR blue-grey
    c_collar = (90, 120, 155)
    c_door = (50, 70, 95)

    ang_rad = np.radians(angle_deg)
    n_b = max(8, int(angle_deg / 10.0) + 1)
    b_angles = np.linspace(0, ang_rad, n_b)
    n_cir = res
    c_angles = np.linspace(0, 2 * np.pi, n_cir, endpoint=False)
    for beta in b_angles:
        cb_x = bend_radius * np.sin(beta)
        cb_y = bend_radius * (1.0 - np.cos(beta))
        n_vec = np.array([-np.sin(beta), np.cos(beta), 0.0])
        z_vec = np.array([0.0, 0.0, 1.0])
        for ca in c_angles:
            cos_a = np.cos(ca)
            sin_a = np.sin(ca)
            pts.InsertNextPoint(np.array([cb_x, cb_y, 0.0]) + n_vec * (r_out * cos_a) + z_vec * (r_out * sin_a))
            pts.InsertNextPoint(np.array([cb_x, cb_y, 0.0]) + n_vec * (r_in * cos_a) + z_vec * (r_in * sin_a))
    for bi in range(n_b - 1):
        for ci in range(n_cir):
            ci_nxt = (ci + 1) % n_cir
            b0 = (bi * n_cir + ci) * 2
            b0_nxt = (bi * n_cir + ci_nxt) * 2
            b1 = ((bi + 1) * n_cir + ci) * 2
            b1_nxt = ((bi + 1) * n_cir + ci_nxt) * 2
            q_out = vtk.vtkQuad()
            q_out.GetPointIds().SetId(0, b0)
            q_out.GetPointIds().SetId(1, b0_nxt)
            q_out.GetPointIds().SetId(2, b1_nxt)
            q_out.GetPointIds().SetId(3, b1)
            polys.InsertNextCell(q_out)
            colors.InsertNextTypedTuple(c_body)
            q_in = vtk.vtkQuad()
            q_in.GetPointIds().SetId(0, b0_nxt + 1)
            q_in.GetPointIds().SetId(1, b0 + 1)
            q_in.GetPointIds().SetId(2, b1 + 1)
            q_in.GetPointIds().SetId(3, b1_nxt + 1)
            polys.InsertNextCell(q_in)
            colors.InsertNextTypedTuple((95, 120, 150))
    elbow_pd = vtk.vtkPolyData()
    elbow_pd.SetPoints(pts)
    elbow_pd.SetPolys(polys)
    elbow_pd.GetCellData().SetScalars(colors)

    app = vtk.vtkAppendPolyData()
    app.AddInputData(elbow_pd)
    # Bell collars
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.45, 'x', offset=(-r_out * 0.22, 0, 0)))
    end_cx = bend_radius * np.sin(ang_rad)
    end_cy = bend_radius * (1.0 - np.cos(ang_rad))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.45, 'y' if angle_deg >= 80 else 'x', offset=(end_cx, end_cy + r_out * 0.22, 0)))
    if has_door:
        app.AddInputData(_make_pipe_hollow(r_out * 0.60, 0.01, r_out * 0.16, 'x', offset=(bend_radius * 0.85, -r_out * 0.45, 0)))
        app.AddInputData(_make_pipe_hollow(r_out * 0.68, r_out * 0.55, r_out * 0.08, 'x', offset=(bend_radius * 0.85 + r_out * 0.08, -r_out * 0.45, 0)))
    app.Update()
    return app.GetOutput()

def _make_pipe_tee(r_out, r_in, has_door=False, is_cross=False):
    import vtk
    app = vtk.vtkAppendPolyData()
    main_l = r_out * 3.4
    branch_l = r_out * 1.8
    app.AddInputData(_make_pipe_hollow(r_out, r_in, main_l, 'x'))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'x', offset=(-main_l * 0.45, 0, 0)))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'x', offset=(main_l * 0.45, 0, 0)))
    app.AddInputData(_make_pipe_hollow(r_out, r_in, branch_l, 'y', offset=(0, branch_l / 2.0, 0)))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'y', offset=(0, branch_l - r_out * 0.15, 0)))
    if is_cross:
        app.AddInputData(_make_pipe_hollow(r_out, r_in, branch_l, 'y', offset=(0, -branch_l / 2.0, 0)))
        app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'y', offset=(0, -branch_l + r_out * 0.15, 0)))
    if has_door:
        app.AddInputData(_make_pipe_hollow(r_out * 0.60, 0.01, r_out * 0.15, 'z', offset=(0, 0, r_out + 0.05)))
        app.AddInputData(_make_pipe_hollow(r_out * 0.68, r_out * 0.55, r_out * 0.06, 'z', offset=(0, 0, r_out + 0.12)))
    app.Update()
    return app.GetOutput()

def _make_pipe_wye(r_out, r_in, angle_deg=45.0, has_door=False):
    import vtk
    import numpy as np
    app = vtk.vtkAppendPolyData()
    main_l = r_out * 3.6
    branch_l = r_out * 2.2
    app.AddInputData(_make_pipe_hollow(r_out, r_in, main_l, 'x'))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'x', offset=(-main_l * 0.45, 0, 0)))
    app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.40, 'x', offset=(main_l * 0.45, 0, 0)))

    rad = np.radians(angle_deg)
    u_branch = np.array([np.cos(rad), np.sin(rad), 0.0])
    c_mid = u_branch * (branch_l / 2.0)

    br_cyl = _make_pipe_hollow(r_out, r_in, branch_l, 'x')
    tf = vtk.vtkTransform()
    tf.PostMultiply()
    tf.RotateZ(angle_deg)
    tf.Translate(c_mid[0] - r_out * 0.4, c_mid[1], 0)
    tff = vtk.vtkTransformPolyDataFilter()
    tff.SetInputData(br_cyl)
    tff.SetTransform(tf)
    tff.Update()
    app.AddInputData(tff.GetOutput())

    end_pt = np.array([c_mid[0] - r_out * 0.4, c_mid[1], 0]) + u_branch * (branch_l * 0.45)
    col = _make_pipe_hollow(r_out * 1.10, r_out, r_out * 0.35, 'x')
    tf_c = vtk.vtkTransform()
    tf_c.PostMultiply()
    tf_c.RotateZ(angle_deg)
    tf_c.Translate(end_pt[0], end_pt[1], 0)
    tff_c = vtk.vtkTransformPolyDataFilter()
    tff_c.SetInputData(col)
    tff_c.SetTransform(tf_c)
    tff_c.Update()
    app.AddInputData(tff_c.GetOutput())

    if has_door:
        app.AddInputData(_make_pipe_hollow(r_out * 0.55, 0.01, r_out * 0.15, 'y', offset=(-r_out * 0.3, -r_out - 0.05, 0)))
    app.Update()
    return app.GetOutput()

def _make_pipe_cowl(r_out, r_in):
    import vtk
    import numpy as np
    app = vtk.vtkAppendPolyData()
    h = r_out * 2.2
    app.AddInputData(_make_pipe_hollow(r_out, r_in, h, 'z', offset=(0, 0, h / 2.0)))
    r_cap = r_out * 1.25
    app.AddInputData(_make_pipe_hollow(r_cap, r_cap * 0.90, h * 0.45, 'z', offset=(0, 0, h * 0.90)))
    for i in range(12):
        ang = i * (2 * np.pi / 12)
        rx = r_cap * np.cos(ang)
        ry = r_cap * np.sin(ang)
        app.AddInputData(_make_pipe_hollow(r_out * 0.05, 0.001, h * 0.35, 'z', offset=(rx, ry, h * 0.85)))
    app.Update()
    return app.GetOutput()

def _make_nahani_trap(r_out, r_in):
    import vtk
    import numpy as np
    app = vtk.vtkAppendPolyData()
    r_bowl = r_out * 1.35
    h_bowl = r_out * 1.8
    app.AddInputData(_make_pipe_hollow(r_bowl, r_bowl * 0.90, h_bowl, 'z', offset=(0, 0, h_bowl / 2.0)))
    r_grate = r_bowl * 0.98
    for i in range(7):
        offset_y = -r_grate * 0.70 + i * (r_grate * 1.40 / 6)
        w_b = np.sqrt(max(0.01, r_grate**2 - offset_y**2)) * 1.8
        app.AddInputData(_make_pipe_hollow(r_out * 0.06, 0.001, w_b, 'x', offset=(0, offset_y, h_bowl + 0.01)))
    app.AddInputData(_make_pipe_hollow(r_out, r_in, r_out * 2.2, 'x', offset=(r_out * 1.2, 0, r_out * 0.8)))
    app.Update()
    return app.GetOutput()

def _make_pipe_clip(r_out):
    import vtk
    import numpy as np
    app = vtk.vtkAppendPolyData()
    r_clip_out = r_out * 1.08
    r_clip_in = r_out * 1.02
    w_clip = r_out * 0.40
    # Half clamp ring
    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    angles = np.linspace(0, np.pi, 24)
    for a in angles:
        ca, sa = np.cos(a), np.sin(a)
        pts.InsertNextPoint(-w_clip / 2.0, r_clip_out * ca, r_clip_out * sa)
        pts.InsertNextPoint(-w_clip / 2.0, r_clip_in * ca, r_clip_in * sa)
        pts.InsertNextPoint(w_clip / 2.0, r_clip_out * ca, r_clip_out * sa)
        pts.InsertNextPoint(w_clip / 2.0, r_clip_in * ca, r_clip_in * sa)
    for i in range(len(angles) - 1):
        b0 = i * 4
        b1 = (i + 1) * 4
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, b0)
        q.GetPointIds().SetId(1, b1)
        q.GetPointIds().SetId(2, b1 + 2)
        q.GetPointIds().SetId(3, b0 + 2)
        polys.InsertNextCell(q)
    ring_pd = vtk.vtkPolyData()
    ring_pd.SetPoints(pts)
    ring_pd.SetPolys(polys)
    app.AddInputData(ring_pd)
    # Flange feet
    app.AddInputData(_make_pipe_hollow(r_out * 0.15, 0.001, w_clip, 'x', offset=(-r_out * 1.2, 0, 0)))
    app.AddInputData(_make_pipe_hollow(r_out * 0.15, 0.001, w_clip, 'x', offset=(r_out * 1.2, 0, 0)))
    app.Update()
    return app.GetOutput()


# VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 high-detail real-life 3D polydata builders for 5 Pipe Support & Stand assets
def _color_pd(pd, rgb):
    import vtk
    colors = vtk.vtkUnsignedCharArray()
    colors.SetNumberOfComponents(3)
    colors.SetName("Colors")
    n_cells = pd.GetNumberOfCells()
    r, g, b = int(rgb[0]), int(rgb[1]), int(rgb[2])
    for _ in range(n_cells):
        colors.InsertNextTypedTuple((r, g, b))
    pd.GetCellData().SetScalars(colors)
    return pd


def _make_arc_shell(r_in, r_out, width_x, theta_start_deg, theta_end_deg, n_seg=24):
    import vtk
    import numpy as np
    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    hw = float(width_x) / 2.0
    angles = np.linspace(np.radians(theta_start_deg), np.radians(theta_end_deg), n_seg + 1)
    for a in angles:
        ca, sa = np.cos(a), np.sin(a)
        pts.InsertNextPoint(-hw, float(r_out * ca), float(r_out * sa))
        pts.InsertNextPoint(hw, float(r_out * ca), float(r_out * sa))
        pts.InsertNextPoint(hw, float(r_in * ca), float(r_in * sa))
        pts.InsertNextPoint(-hw, float(r_in * ca), float(r_in * sa))

    def add_q(i0, i1, i2, i3):
        q = vtk.vtkQuad()
        q.GetPointIds().SetId(0, i0)
        q.GetPointIds().SetId(1, i1)
        q.GetPointIds().SetId(2, i2)
        q.GetPointIds().SetId(3, i3)
        polys.InsertNextCell(q)

    for i in range(n_seg):
        b0 = i * 4
        b1 = (i + 1) * 4
        add_q(b0, b0 + 1, b1 + 1, b1)         # Outer arc
        add_q(b0 + 2, b0 + 3, b1 + 3, b1 + 2) # Inner arc
        add_q(b0 + 3, b0, b1, b1 + 3)         # -X side
        add_q(b0 + 1, b0 + 2, b1 + 2, b1 + 1) # +X side
    add_q(0, 3, 2, 1)
    e = n_seg * 4
    add_q(e, e + 1, e + 2, e + 3)

    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(polys)
    return pd


def _make_u_bolt_tube(r_arc, r_rod, theta_start_deg=0.0, theta_end_deg=180.0, x_off=0.0, n_arc=24, n_cir=12):
    import vtk
    import numpy as np
    pts = vtk.vtkPoints()
    polys = vtk.vtkCellArray()
    arc_angs = np.linspace(np.radians(theta_start_deg), np.radians(theta_end_deg), n_arc + 1)
    cir_angs = np.linspace(0.0, 2.0 * np.pi, n_cir, endpoint=False)
    for ta in arc_angs:
        cy = r_arc * np.cos(ta)
        cz = r_arc * np.sin(ta)
        ny = np.cos(ta)
        nz = np.sin(ta)
        for ca in cir_angs:
            px = x_off + r_rod * np.cos(ca)
            py = cy + r_rod * np.sin(ca) * ny
            pz = cz + r_rod * np.sin(ca) * nz
            pts.InsertNextPoint(float(px), float(py), float(pz))
    for i in range(n_arc):
        for j in range(n_cir):
            jn = (j + 1) % n_cir
            p0 = i * n_cir + j
            p1 = i * n_cir + jn
            p2 = (i + 1) * n_cir + jn
            p3 = (i + 1) * n_cir + j
            q = vtk.vtkQuad()
            q.GetPointIds().SetId(0, p0)
            q.GetPointIds().SetId(1, p1)
            q.GetPointIds().SetId(2, p2)
            q.GetPointIds().SetId(3, p3)
            polys.InsertNextCell(q)
    pd = vtk.vtkPolyData()
    pd.SetPoints(pts)
    pd.SetPolys(polys)
    return pd


def _make_pipe_support_stand(aid, r_out, ev):
    import vtk
    import numpy as np
    app = vtk.vtkAppendPolyData()

    stand_h = max(0.20, float(ev.get('stand_height_m', max(0.45, r_out * 1.45))))
    base_w = max(r_out * 1.5, float(ev.get('base_width_m', max(0.36, r_out * 1.75))))
    t_base = max(0.018, base_w * 0.055)
    cradle_w = max(0.14, min(0.42, r_out * 0.90))
    t_saddle = max(0.012, r_out * 0.045)
    t_liner = max(0.008, r_out * 0.028)

    z_pipe_bot = -r_out
    z_base_bot = z_pipe_bot - stand_h
    z_base_top = z_base_bot + t_base

    c_galv = (186, 195, 205)      # Hot-dip galvanized steel
    c_steel = (92, 102, 114)      # Structural dark steel
    c_rubber = (28, 30, 34)       # Black rubber / FRP liner
    c_thread = (158, 166, 176)    # Threaded steel shaft
    c_iron = (54, 58, 64)         # Cast-iron rollers / heavy hardware
    c_brass = (188, 152, 78)      # Adjusting hex collar / nut

    def add(pd_part, rgb):
        app.AddInputData(_color_pd(pd_part, rgb))

    # 1. Square Base Plate + 4 Corner Anchor Bolts (common to all 5 stands)
    add(_make_box(base_w, base_w, t_base, offset=(0.0, 0.0, z_base_bot + t_base * 0.5)), c_galv)
    bolt_off = base_w * 0.36
    r_bolt = max(0.012, base_w * 0.042)
    for bx in (-bolt_off, bolt_off):
        for by in (-bolt_off, bolt_off):
            add(_make_cyl(r_bolt * 1.35, t_base * 0.45, 'z', offset=(bx, by, z_base_top + t_base * 0.22), res=16), c_steel)
            add(_make_cyl(r_bolt, t_base * 1.15, 'z', offset=(bx, by, z_base_top + t_base * 0.65), res=6), c_iron)

    # 2. Vertical Column: Fixed Stanchion vs Adjustable Threaded Column
    r_sleeve = max(0.032, base_w * 0.13)
    if aid == 'DR-SUP-005':
        # Fixed (Non-Adjustable) Welded Pipe Stanchion + 4 Base Gusset Fins
        col_h = max(0.10, (z_pipe_bot - t_saddle) - z_base_top)
        add(_make_cyl(r_sleeve * 0.92, col_h, 'z', offset=(0.0, 0.0, z_base_top + col_h * 0.5), res=24), c_galv)
        gus_h = min(col_h * 0.45, base_w * 0.26)
        gus_w = base_w * 0.18
        gus_t = max(0.010, r_sleeve * 0.25)
        for gx, gy, lx, ly in (
            (r_sleeve + gus_w * 0.45, 0.0, gus_w, gus_t),
            (-(r_sleeve + gus_w * 0.45), 0.0, gus_w, gus_t),
            (0.0, r_sleeve + gus_w * 0.45, gus_t, gus_w),
            (0.0, -(r_sleeve + gus_w * 0.45), gus_t, gus_w),
        ):
            add(_make_box(lx, ly, gus_h, offset=(gx, gy, z_base_top + gus_h * 0.5)), c_steel)
    else:
        # Outer guide sleeve + collar + threaded center column + adjusting hex nut
        z_head_bot = z_pipe_bot - t_saddle - (r_out * 0.14 if aid == 'DR-SUP-004' else t_liner)
        total_col = max(0.12, z_head_bot - z_base_top)
        sleeve_h = total_col * 0.54
        add(_make_cyl(r_sleeve, sleeve_h, 'z', offset=(0.0, 0.0, z_base_top + sleeve_h * 0.5), res=24), c_galv)
        # Base weld flange ring
        add(_make_cyl(r_sleeve * 1.28, t_base * 0.7, 'z', offset=(0.0, 0.0, z_base_top + t_base * 0.35), res=24), c_steel)
        # Threaded center rod
        r_rod = r_sleeve * 0.62
        rod_h = total_col * 0.60
        z_rod_bot = z_base_top + sleeve_h * 0.85
        add(_make_cyl(r_rod, rod_h, 'z', offset=(0.0, 0.0, z_rod_bot + rod_h * 0.5), res=20), c_thread)
        # Visible thread rings along exposed portion of center column
        z_thr_start = z_base_top + sleeve_h + t_base * 0.9
        z_thr_end = z_head_bot - 0.01
        if z_thr_end > z_thr_start + 0.02:
            n_thr = max(4, min(14, int((z_thr_end - z_thr_start) / max(0.015, r_rod * 0.55))))
            for ti in range(n_thr):
                zt = z_thr_start + (ti + 0.5) * (z_thr_end - z_thr_start) / n_thr
                add(_make_cyl(r_rod * 1.12, max(0.006, r_rod * 0.22), 'z', offset=(0.0, 0.0, zt), res=16), c_steel)
        # Adjusting Hex Nut + Locking Handle at sleeve top
        z_nut = z_base_top + sleeve_h
        add(_make_cyl(r_sleeve * 1.35, max(0.025, r_sleeve * 0.75), 'z', offset=(0.0, 0.0, z_nut), res=6), c_brass)
        add(_make_cyl(r_rod * 0.35, r_sleeve * 2.2, 'y', offset=(0.0, r_sleeve * 1.2, z_nut), res=10), c_steel)

    # 3. Top Head / Cradle / Clamp / Rollers
    if aid in ('DR-SUP-001', 'DR-SUP-002', 'DR-SUP-005'):
        # Curved U-Shaped Saddle Cradle + Black Rubber/FRP Liner + Neck Stiffeners
        r_liner_in = r_out * 1.005
        r_liner_out = r_liner_in + t_liner
        r_sad_in = r_liner_out
        r_sad_out = r_sad_in + t_saddle
        add(_make_arc_shell(r_sad_in, r_sad_out, cradle_w, -152.0, -28.0, n_seg=24), c_galv)
        add(_make_arc_shell(r_liner_in, r_liner_out, cradle_w * 0.96, -148.0, -32.0, n_seg=24), c_rubber)
        # Neck top plate & side gussets under saddle
        add(_make_box(cradle_w * 0.85, r_out * 0.55, t_saddle * 1.1, offset=(0.0, 0.0, -r_sad_out - t_saddle * 0.45)), c_steel)
        for sx in (-cradle_w * 0.32, cradle_w * 0.32):
            add(_make_box(t_saddle * 0.9, r_out * 0.72, t_saddle * 1.6, offset=(sx, 0.0, -r_sad_out - t_saddle * 0.3)), c_steel)

        if aid == 'DR-SUP-002':
            # Mounting side ears + Over-pipe U-bolt / Top Strap + Hex Nuts
            ear_y = r_sad_out * 1.08
            ear_w = max(0.05, r_out * 0.28)
            for sy in (-1.0, 1.0):
                add(_make_box(cradle_w * 0.95, ear_w, t_saddle * 1.2, offset=(0.0, sy * (ear_y + ear_w * 0.35), 0.0)), c_galv)
            r_ubolt_rod = max(0.009, r_out * 0.04)
            r_ubolt_arc = r_out + r_ubolt_rod * 1.15
            for bx in (-cradle_w * 0.28, cradle_w * 0.28):
                add(_make_u_bolt_tube(r_ubolt_arc, r_ubolt_rod, -5.0, 185.0, x_off=bx, n_arc=24, n_cir=12), c_iron)
                for sy in (-1.0, 1.0):
                    leg_z = -t_saddle * 1.6
                    add(_make_cyl(r_ubolt_rod, abs(leg_z) * 1.4, 'z', offset=(bx, sy * r_ubolt_arc, leg_z * 0.5), res=10), c_iron)
                    add(_make_cyl(r_ubolt_rod * 1.8, r_ubolt_rod * 1.8, 'z', offset=(bx, sy * r_ubolt_arc, -t_saddle * 1.2), res=6), c_brass)

    elif aid == 'DR-SUP-003':
        # Full-Circle 2-Piece Bolted Clamp Stand (360° Ring + Neoprene Liner + Side Bolted Ears)
        r_lin_in = r_out * 1.005
        r_lin_out = r_lin_in + t_liner
        r_cl_in = r_lin_out
        r_cl_out = r_cl_in + t_saddle * 1.15
        add(_make_arc_shell(r_lin_in, r_lin_out, cradle_w * 0.95, 0.0, 360.0, n_seg=32), c_rubber)
        add(_make_arc_shell(r_cl_in, r_cl_out, cradle_w, -176.0, -4.0, n_seg=24), c_galv)
        add(_make_arc_shell(r_cl_in, r_cl_out, cradle_w, 4.0, 176.0, n_seg=24), c_galv)
        # Neck plate
        add(_make_box(cradle_w * 0.85, r_out * 0.48, t_saddle * 1.2, offset=(0.0, 0.0, -r_cl_out - t_saddle * 0.45)), c_steel)
        # Split clamping ears & horizontal bolts on ±Y
        ear_w = max(0.05, r_out * 0.30)
        for sy in (-1.0, 1.0):
            ey = sy * (r_cl_out + ear_w * 0.40)
            add(_make_box(cradle_w, ear_w, t_saddle * 1.1, offset=(0.0, ey, t_saddle * 0.8)), c_galv)
            add(_make_box(cradle_w, ear_w, t_saddle * 1.1, offset=(0.0, ey, -t_saddle * 0.8)), c_galv)
            for bx in (-cradle_w * 0.28, cradle_w * 0.28):
                add(_make_cyl(max(0.009, r_out * 0.04), t_saddle * 4.2, 'z', offset=(bx, ey, 0.0), res=6), c_iron)
                add(_make_cyl(max(0.015, r_out * 0.065), t_saddle * 1.2, 'z', offset=(bx, ey, t_saddle * 1.7), res=6), c_brass)

    elif aid == 'DR-SUP-004':
        # Pipe Roller Stand: Heavy Steel Yoke + Dual Angled Cast-Iron Rollers + Axle Pins
        r_roller = max(0.045, r_out * 0.26)
        roll_len = max(0.10, cradle_w * 0.72)
        yoke_w = max(base_w * 0.95, r_out * 1.75)
        z_yoke = -r_out - r_roller * 1.35
        # Yoke cross-channel beam
        add(_make_box(cradle_w * 0.95, yoke_w, t_saddle * 1.8, offset=(0.0, 0.0, z_yoke)), c_steel)
        # Outer & inner upright bearing brackets + angled cast-iron rollers
        for sy in (-1.0, 1.0):
            # Angled roller resting tangent to pipe bottom-sides (±30 deg)
            ang = np.radians(30.0)
            rc_y = sy * (r_out + r_roller) * np.sin(ang)
            rc_z = -(r_out + r_roller) * np.cos(ang)
            # Build roller along Y, then tilt around X
            r_cyl = _make_cyl(r_roller, roll_len, 'y', offset=(0.0, 0.0, 0.0), res=24)
            tf = vtk.vtkTransform()
            tf.PostMultiply()
            tf.RotateX(-sy * 30.0)
            tf.Translate(0.0, float(rc_y), float(rc_z))
            tff = vtk.vtkTransformPolyDataFilter()
            tff.SetInputData(r_cyl)
            tff.SetTransform(tf)
            tff.Update()
            add(tff.GetOutput(), c_iron)
            # Steel axle pin through roller
            ax_cyl = _make_cyl(r_roller * 0.28, roll_len * 1.32, 'y', offset=(0.0, 0.0, 0.0), res=14)
            tff2 = vtk.vtkTransformPolyDataFilter()
            tff2.SetInputData(ax_cyl)
            tff2.SetTransform(tf)
            tff2.Update()
            add(tff2.GetOutput(), c_brass)
            # Side yoke upright bracket
            add(_make_box(cradle_w * 0.70, t_saddle * 1.4, abs(rc_z - z_yoke) + r_roller * 0.5,
                          offset=(0.0, sy * (yoke_w * 0.44), (rc_z + z_yoke) * 0.5)), c_galv)

    app.Update()
    return app.GetOutput()
# // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05

def create_branch_pipe_polydata(p_start, p_end, r_out, r_in, up=None):
    """Generate authentic hollow cylindrical branch pipe connecting from manhole port outwards."""
    import vtk
    import numpy as np
    if up is None:
        up = np.array([0.0, 0.0, 1.0])
    vec = p_end - p_start
    length = float(np.linalg.norm(vec))
    if length < 1e-4:
        return None
    u_dir = vec / length
    u_perp = np.cross(up, u_dir)
    if np.linalg.norm(u_perp) > 1e-5:
        u_perp = u_perp / np.linalg.norm(u_perp)
    else:
        u_perp = np.array([1.0, 0.0, 0.0])
    u_up = np.cross(u_dir, u_perp)
    u_up = u_up / np.linalg.norm(u_up)

    c_mid = (p_start + p_end) / 2.0

    app = vtk.vtkAppendPolyData()
    app.AddInputData(_make_pipe_hollow(r_out, r_in, length, 'x'))
    if length >= 0.8:
        app.AddInputData(_make_pipe_hollow(r_out * 1.09, r_out, min(0.35, length * 0.12), 'x'))
    app.Update()

    mat = vtk.vtkMatrix4x4()
    for i in range(3):
        mat.SetElement(i, 0, float(u_dir[i]))
        mat.SetElement(i, 1, float(u_perp[i]))
        mat.SetElement(i, 2, float(u_up[i]))
        mat.SetElement(i, 3, float(c_mid[i]))
    mat.SetElement(3, 3, 1.0)

    tf = vtk.vtkTransform()
    tf.SetMatrix(mat)
    tff = vtk.vtkTransformPolyDataFilter()
    tff.SetInputData(app.GetOutput())
    tff.SetTransform(tf)
    tff.Update()
    return tff.GetOutput()


# Interactive Dialog for "Add Angle & Branch Pipe Connection"
# ===== VEDANT CHANGE manhole_angle_and_pipe_preview_and_isolated_placement START | 05-11-2026 15:40 =====
# Dynamic 2D Schematic Preview Widget showing manhole junction, connection ports, and placed angle/pipe
class AnglePlacementPreviewWidget(QFrame):
    """Interactive preview canvas showing 2D schematic diagram of pipe/manhole, ports, and diverted flow direction."""
    # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction START | 05-11-2026 16:10 =====
    # Support pipe direct flow diversion and physically accurate downhill slope flow vectors
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setMinimumSize(340, 300)
        self.setStyleSheet("background-color: #070d1e; border: 1px solid #1e293b; border-radius: 8px;")
        self.side_key = "skew_forward"
        self.side_label = "Left Side (Shoulder Drain 45° Wye)"
        self.fitting_name = "Plain Y (45° Wye Branch)"
        self.fitting_id = "DR-ANG-008"
        self.place_mode = "angle_only" # "angle_only", "pipe_only", "both"
        self.diameter_mm = 900.0
        self.length_m = 3.5
        self.slope_pct = 1.5
        self.target_type = "pipe" # "pipe" or "manhole"
        self.mh_shape = "cylindrical"

    def set_config(self, side_key, side_label, fitting_name, fitting_id, place_mode, diameter_mm, length_m, slope_pct=1.5, target_type="pipe", mh_shape="cylindrical"):
        self.side_key = side_key
        self.side_label = side_label
        self.fitting_name = fitting_name
        self.fitting_id = fitting_id
        self.place_mode = place_mode
        self.diameter_mm = diameter_mm
        self.length_m = length_m
        self.slope_pct = slope_pct
        self.target_type = target_type
        self.mh_shape = mh_shape
        self.update()
    # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction END | 05-11-2026 16:10 =====

    # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction START | 05-11-2026 16:10 =====
    # Paint 2D schematic diagram with authentic downhill water flow direction and pipe diversion support
    def paintEvent(self, event):
        super().paintEvent(event)
        from PyQt5.QtGui import QPainter, QPen, QBrush, QColor, QFont
        from PyQt5.QtCore import Qt, QPointF, QRectF
        import numpy as np

        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing, True)
        painter.setRenderHint(QPainter.TextAntialiasing, True)

        w = self.width()
        h = self.height()
        cx = w / 2.0
        cy = (h - 52.0) / 2.0 + 16.0

        # Background grid
        pen_grid = QPen(QColor(25, 38, 64), 1, Qt.DotLine)
        painter.setPen(pen_grid)
        for gx in range(0, w, 24):
            painter.drawLine(gx, 0, gx, h)
        for gy in range(0, h, 24):
            painter.drawLine(0, gy, w, gy)

        is_pipe_target = (self.target_type == "pipe")

        # Top & Side Boundary Labels
        font_sm = QFont("Segoe UI", 8, QFont.Bold)
        painter.setFont(font_sm)
        painter.setPen(QColor(148, 163, 184))
        title_tag = "PIPELINE DIVERSION (TOP VIEW)" if is_pipe_target else "MANHOLE JUNCTION (TOP VIEW)"
        painter.drawText(QRectF(10, 8, 260, 16), Qt.AlignLeft, title_tag)
        painter.drawText(QRectF(8, int(cy - 22), 85, 40), Qt.AlignLeft, "Inflow (High)\n[Upstream]")
        painter.drawText(QRectF(w - 92, int(cy - 22), 85, 40), Qt.AlignRight, "Outflow (Low)\n[Downstream]")
        painter.drawText(QRectF(int(cx - 100), 8, 200, 16), Qt.AlignCenter, "Left Side (Road Shoulder)")
        painter.drawText(QRectF(int(cx - 100), int(h - 68), 200, 16), Qt.AlignCenter, "Right Side (Road Median)")

        # Mainline pipe running left to right (High Elevation -> Low Elevation)
        pipe_w = 30.0
        pen_main = QPen(QColor(71, 85, 105), 2)
        brush_main = QBrush(QColor(30, 41, 59, 220))
        painter.setPen(pen_main)
        painter.setBrush(brush_main)
        painter.drawRect(QRectF(0, cy - pipe_w/2, w, pipe_w))

        # Collar bells along pipe
        pen_collar = QPen(QColor(100, 116, 139), 3)
        painter.setPen(pen_collar)
        for clx in [cx - 105, cx + 105]:
            painter.drawLine(int(clx), int(cy - pipe_w/2 - 3), int(clx), int(cy + pipe_w/2 + 3))

        # Mainline Downward Flow Arrows (Water always flows from High Upstream to Low Downstream)
        pen_flow = QPen(QColor(56, 189, 248), 2)
        painter.setPen(pen_flow)
        for fx in [cx - 65, cx + 55]:
            painter.drawLine(int(fx - 14), int(cy), int(fx + 10), int(cy))
            painter.drawLine(int(fx + 4), int(cy - 5), int(fx + 10), int(cy))
            painter.drawLine(int(fx + 4), int(cy + 5), int(fx + 10), int(cy))

        font_flow = QFont("Segoe UI", 7, QFont.Bold)
        painter.setFont(font_flow)
        painter.setPen(QColor(56, 189, 248))
        painter.drawText(QRectF(cx - 80, cy - 8, 160, 16), Qt.AlignCenter, "WATER FLOW ➔➔➔")

        # Central element: If Manhole, draw chamber; If Pipe, draw pipeline saddle node
        mh_r = 36.0
        if not is_pipe_target:
            pen_mh = QPen(QColor(148, 163, 184), 3)
            brush_mh = QBrush(QColor(15, 23, 42))
            painter.setPen(pen_mh)
            painter.setBrush(brush_mh)
            if "cylind" in str(self.mh_shape).lower() or "circ" in str(self.mh_shape).lower():
                painter.drawEllipse(QPointF(cx, cy), mh_r, mh_r)
                pen_in = QPen(QColor(51, 65, 85), 2)
                painter.setPen(pen_in)
                painter.drawEllipse(QPointF(cx, cy), mh_r - 8, mh_r - 8)
            else:
                painter.drawRect(QRectF(cx - mh_r, cy - mh_r, mh_r * 2, mh_r * 2))
                pen_in = QPen(QColor(51, 65, 85), 2)
                painter.setPen(pen_in)
                painter.drawRect(QRectF(cx - mh_r + 8, cy - mh_r + 8, (mh_r - 8) * 2, (mh_r - 8) * 2))
        else:
            # For pipe: draw branch saddle / cut port at cx
            saddle_r = pipe_w / 2.0
            pen_saddle = QPen(QColor(56, 189, 248), 2)
            brush_saddle = QBrush(QColor(15, 23, 42))
            painter.setPen(pen_saddle)
            painter.setBrush(brush_saddle)
            painter.drawEllipse(QPointF(cx, cy), saddle_r + 3, saddle_r + 3)

        # Port vectors map (in screen coordinates: +X right/downstream, -X left/upstream, +Y up/shoulder, -Y down/median)
        # In a natural drainage slope, forward branches angle downstream (+X) along with the flow!
        ports = {
            "skew_forward": (0.707, -0.707, "Left 45° Forward (Shoulder)"),
            "shoulder_left": (0.0, -1.0, "Left 90° Lateral (Shoulder)"),
            "skew_forward_right": (0.707, 0.707, "Right 45° Forward (Median)"),
            "median_right": (0.0, 1.0, "Right 90° Lateral (Median)"),
            "skew_backward": (-0.707, -0.707, "Left Backward Angle"),
            "downstream": (1.0, 0.0, "Straight Downstream"),
            "upstream": (-1.0, 0.0, "Straight Upstream")
        }

        # Resolve port connection point
        p_offset = mh_r if not is_pipe_target else (pipe_w / 2.0)
        pux, puy, plbl = ports.get(self.side_key, (0.707, -0.707, "Left 45° Forward"))
        port_x = cx + pux * p_offset
        port_y = cy + puy * p_offset

        branch_len_px = 70.0
        end_x = port_x + pux * branch_len_px
        end_y = port_y + puy * branch_len_px

        # Draw highlight port marker
        pen_port = QPen(QColor(234, 88, 12), 4)
        brush_port = QBrush(QColor(251, 146, 60))
        painter.setPen(pen_port)
        painter.setBrush(brush_port)
        painter.drawEllipse(QPointF(port_x, port_y), 5, 5)

        # 1. Angle Fitting Only
        if self.place_mode == "angle_only":
            pen_fit = QPen(QColor(56, 189, 248), 6, Qt.SolidLine, Qt.RoundCap, Qt.RoundJoin)
            painter.setPen(pen_fit)
            fit_lower = self.fitting_name.lower()
            if "45" in fit_lower or "y" in fit_lower:
                # 45 deg wye branch sweeping forward with the downstream flow
                bx = port_x + pux * 24.0
                by = port_y + puy * 24.0
                painter.drawLine(int(port_x), int(port_y), int(bx), int(by))
                # Streamline chevrons
                pen_arr2 = QPen(QColor(14, 165, 233), 3)
                painter.setPen(pen_arr2)
                painter.drawLine(int(port_x), int(port_y), int(bx), int(by))
                pen_col = QPen(QColor(56, 189, 248), 9)
                painter.setPen(pen_col)
                painter.drawPoint(int(bx), int(by))
            elif "tee" in fit_lower or "cross" in fit_lower:
                bx = port_x + pux * 26.0
                by = port_y + puy * 26.0
                painter.drawLine(int(port_x), int(port_y), int(bx), int(by))
                tx1 = bx + (-puy) * 16.0
                ty1 = by + (pux) * 16.0
                tx2 = bx - (-puy) * 16.0
                ty2 = by - (pux) * 16.0
                painter.drawLine(int(tx1), int(ty1), int(tx2), int(ty2))
            else:
                bx = port_x + pux * 22.0
                by = port_y + puy * 22.0
                painter.drawLine(int(port_x), int(port_y), int(bx), int(by))

            # Downhill slope water flow direction arrow along branch
            pen_arr = QPen(QColor(251, 146, 60), 2)
            painter.setPen(pen_arr)
            arr_x = port_x + pux * 36.0
            arr_y = port_y + puy * 36.0
            painter.drawLine(int(port_x), int(port_y), int(arr_x), int(arr_y))
            painter.drawLine(int(arr_x), int(arr_y), int(arr_x - pux * 6 - (-puy) * 4), int(arr_y - puy * 6 - pux * 4))
            painter.drawLine(int(arr_x), int(arr_y), int(arr_x - pux * 6 + (-puy) * 4), int(arr_y - puy * 6 + pux * 4))

            tag_box = QRectF(8, h - 50, w - 16, 42)
            painter.setPen(QPen(QColor(56, 189, 248), 1))
            painter.setBrush(QBrush(QColor(8, 25, 45, 230)))
            painter.drawRoundedRect(tag_box, 5, 5)
            painter.setPen(QColor(224, 242, 254))
            font_tag = QFont("Segoe UI", 8, QFont.Bold)
            painter.setFont(font_tag)
            source_txt = "Pipeline Wall" if is_pipe_target else "Manhole Invert Port"
            painter.drawText(tag_box, Qt.AlignCenter, f"ANGLE FITTING ONLY: {self.fitting_name}\nAttached to {source_txt} • Downhill Slope Gradient: {self.slope_pct:.1f}% ➔")

        # 2. Direct Pipe Only
        elif self.place_mode == "pipe_only":
            pen_pipe = QPen(QColor(148, 163, 184), 11, Qt.SolidLine, Qt.FlatCap)
            painter.setPen(pen_pipe)
            painter.drawLine(int(port_x), int(port_y), int(end_x), int(end_y))
            pen_bore = QPen(QColor(30, 41, 59), 5)
            painter.setPen(pen_bore)
            painter.drawLine(int(port_x), int(port_y), int(end_x), int(end_y))

            # Downhill slope flow arrows inside branch pipe
            pen_flow_b = QPen(QColor(56, 189, 248), 2)
            painter.setPen(pen_flow_b)
            mx = (port_x + end_x) / 2.0
            my = (port_y + end_y) / 2.0
            painter.drawLine(int(mx - pux * 8), int(my - puy * 8), int(mx + pux * 8), int(my + puy * 8))
            painter.drawLine(int(mx + pux * 8), int(my + puy * 8), int(mx + pux * 2 - (-puy) * 4), int(my + puy * 2 - pux * 4))
            painter.drawLine(int(mx + pux * 8), int(my + puy * 8), int(mx + pux * 2 + (-puy) * 4), int(my + puy * 2 + pux * 4))

            tag_box = QRectF(8, h - 50, w - 16, 42)
            painter.setPen(QPen(QColor(148, 163, 184), 1))
            painter.setBrush(QBrush(QColor(15, 23, 42, 230)))
            painter.drawRoundedRect(tag_box, 5, 5)
            painter.setPen(QColor(241, 245, 249))
            font_tag = QFont("Segoe UI", 8, QFont.Bold)
            painter.setFont(font_tag)
            painter.drawText(tag_box, Qt.AlignCenter, f"DIRECT BRANCH PIPE: Ø{self.diameter_mm:.0f}mm × {self.length_m:.1f}m\nDownhill Slope: {self.slope_pct:.1f}% ➔ Flowing towards {self.side_label}")

        # 3. Both Angle Fitting and Pipe
        else:
            pen_fit = QPen(QColor(56, 189, 248), 7)
            painter.setPen(pen_fit)
            fx = port_x + pux * 22.0
            fy = port_y + puy * 22.0
            painter.drawLine(int(port_x), int(port_y), int(fx), int(fy))
            pen_pipe = QPen(QColor(148, 163, 184), 9)
            painter.setPen(pen_pipe)
            painter.drawLine(int(fx), int(fy), int(end_x), int(end_y))

            # Downhill flow arrow
            pen_arr = QPen(QColor(56, 189, 248), 2)
            painter.setPen(pen_arr)
            painter.drawLine(int(fx), int(fy), int(end_x), int(end_y))
            painter.drawLine(int(end_x), int(end_y), int(end_x - pux * 6 - (-puy) * 4), int(end_y - puy * 6 - pux * 4))
            painter.drawLine(int(end_x), int(end_y), int(end_x - pux * 6 + (-puy) * 4), int(end_y - puy * 6 + pux * 4))

            tag_box = QRectF(8, h - 50, w - 16, 42)
            painter.setPen(QPen(QColor(56, 189, 248), 1))
            painter.setBrush(QBrush(QColor(8, 25, 45, 230)))
            painter.drawRoundedRect(tag_box, 5, 5)
            painter.setPen(QColor(224, 242, 254))
            font_tag = QFont("Segoe UI", 8, QFont.Bold)
            painter.setFont(font_tag)
            painter.drawText(tag_box, Qt.AlignCenter, f"BOTH: {self.fitting_name} + Pipe {self.length_m:.1f}m\nDownhill Gravity Flow: Slope {self.slope_pct:.1f}% ➔ Diverting into {self.side_label}")
    # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction END | 05-11-2026 16:10 =====
# ===== VEDANT CHANGE manhole_angle_and_pipe_preview_and_isolated_placement END | 05-11-2026 15:40 =====


class AddAngleBranchDialog(QDialog):
    """Interactive user dialog allowing selection of connection port/side, angle fitting, and branch pipe."""
    # ===== VEDANT CHANGE manhole_angle_and_pipe_preview_and_isolated_placement START | 05-11-2026 15:40 =====
    # Add real-time 2D schematic preview and user demand mode selection (Angle Only vs Pipe Only vs Both)
    def __init__(self, target_actor=None, current_drainage_data=None, initial_fitting_aid=None, initial_fitting_name=None, parent=None):
        super().__init__(parent)
        self.target_actor = target_actor
        self.current_drainage_data = current_drainage_data or {}
        self.initial_fitting_aid = initial_fitting_aid
        self.initial_fitting_name = initial_fitting_name
        self.result_data = None
        self._init_ui()

    def _init_ui(self):
        self.setWindowTitle("Manhole Angle Fitting & Branch Pipe Connection")
        self.setModal(True)
        self.resize(880, 560)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; font-weight: 500; }
            QDoubleSpinBox, QLineEdit {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 5px; padding: 6px 8px; font-size: 13px;
            }
            /* High visibility dropdown styling for dark theme */
            QComboBox {
                background-color: #16213e;
                color: #ffffff;
                border: 1px solid #2563eb;
                border-radius: 5px;
                padding: 6px 10px;
                font-size: 13px;
                min-height: 26px;
            }
            QComboBox:hover {
                border-color: #38bdf8;
                background-color: #1a2744;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 26px;
                border-left: 1px solid #1e3a5f;
                border-top-right-radius: 5px;
                border-bottom-right-radius: 5px;
                background-color: #0f1c3f;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #38bdf8;
                width: 0px;
                height: 0px;
            }
            QComboBox QAbstractItemView {
                background-color: #0a1128;
                color: #ffffff;
                border: 1px solid #38bdf8;
                border-radius: 4px;
                selection-background-color: #0284c7;
                selection-color: #ffffff;
                padding: 4px;
                outline: none;
            }
            QComboBox QAbstractItemView::item {
                color: #ffffff;
                background-color: #0a1128;
                padding: 6px 10px;
                min-height: 28px;
                font-size: 12px;
            }
            QComboBox QAbstractItemView::item:hover {
                background-color: #1e3a8a;
                color: #38bdf8;
            }
            QComboBox QAbstractItemView::item:selected {
                background-color: #0284c7;
                color: #ffffff;
                font-weight: bold;
            }
            QPushButton { border-radius: 5px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        main_vbox = QVBoxLayout(self)
        main_vbox.setContentsMargins(18, 18, 18, 18)
        main_vbox.setSpacing(12)

        comp_name = getattr(self.target_actor, '_drainage_component_name', 'Selected Component')
        ch_val = getattr(self.target_actor, '_drainage_chainage', None)

        # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction START | 05-11-2026 16:10 =====
        # Distinguish between Pipe Conduit and Manhole Chamber for accurate titles, ports, and flow preview
        comp_lower = str(comp_name).lower()
        self.is_pipe_target = any(k in comp_lower for k in ['pipe', 'conduit', 'culvert', 'rcc', 'upvc', 'hdpe', 'barrel']) or ('manhole' not in comp_lower and 'chamber' not in comp_lower and 'pit' not in comp_lower)
        if self.is_pipe_target:
            self.setWindowTitle(f"Pipe Flow Diversion: Connect Angle / Branch to: {comp_name}")
        else:
            self.setWindowTitle(f"Manhole Junction: Connect Angle & Pipe to: {comp_name}")

        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_layout = QVBoxLayout(header)
        if self.is_pipe_target:
            tag_lbl = QLabel("<b>PIPELINE DIVERSION JUNCTION</b> • Flow Diverter Angle & Branch Connection")
            title_lbl = QLabel(f"📐 Divert Flow & Add Branch to: {comp_name}")
        else:
            tag_lbl = QLabel("<b>MANHOLE JUNCTION</b> • Chamber Port Angle & Branch Connection")
            title_lbl = QLabel(f"📐 Connect Angle & Pipe to: {comp_name}")
        tag_lbl.setStyleSheet("color: #38bdf8; font-size: 11px;")
        h_layout.addWidget(tag_lbl)
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        h_layout.addWidget(title_lbl)
        if ch_val is not None:
            sub_lbl = QLabel(f"Chainage Location: {ch_val:.1f}m along Road Drainage Alignment")
            sub_lbl.setStyleSheet("color: #94a3b8; font-size: 11px;")
            h_layout.addWidget(sub_lbl)
        main_vbox.addWidget(header)
        # ===== VEDANT CHANGE pipe_direct_flow_diversion_and_slope_direction END | 05-11-2026 16:10 =====

        # Side-by-side content: Form controls on left, live 2D schematic preview on right
        content_hbox = QHBoxLayout()
        content_hbox.setSpacing(14)

        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(10)

        # 0. User Demand Mode: Angle Only vs Direct Pipe Only vs Both
        self.mode_combo = QComboBox()
        self.mode_combo.addItems([
            "📐 Add Angle / Fitting Only (No Pipe)",
            "📏 Add Direct Branch Pipe Only (No Angle)",
            "🔗 Both (Angle Fitting + Connected Pipe)"
        ])
        if getattr(self, 'initial_fitting_aid', None) == "DIRECT_PIPE":
            self.mode_combo.setCurrentIndex(1)
        form_layout.addRow("Placement Choice / Mode:", self.mode_combo)

        # ===== VEDANT CHANGE fix_branch_persistence_and_user_friendly_dropdown_ui START | 05-11-2026 15:58 =====
        # Simple, user-friendly options tailored to Pipe Diversion or Manhole Port
        self.side_combo = QComboBox()
        if getattr(self, 'is_pipe_target', False):
            self.side_combo.addItems([
                "Divert Left to Shoulder (45° Forward Wye)",
                "Divert Left to Shoulder (90° Lateral Tee)",
                "Divert Right to Median (45° Forward Wye)",
                "Divert Right to Median (90° Lateral Tee)",
                "Straight Downstream Extension"
            ])
        else:
            self.side_combo.addItems([
                "Divert Left to Shoulder (45° Forward Wye)",
                "Divert Left to Shoulder (90° Lateral Tee)",
                "Divert Right to Median (45° Forward Wye)",
                "Divert Right to Median (90° Lateral Tee)",
                "Straight Outlet (Downstream Line)",
                "Straight Inlet (Upstream Line)"
            ])
        # Force high contrast dropdown view palette
        for cb in [self.mode_combo, self.side_combo]:
            if hasattr(cb, 'view') and cb.view():
                cb.view().setStyleSheet("background-color: #0a1128; color: #ffffff; selection-background-color: #0284c7; selection-color: #ffffff;")
        # ===== VEDANT CHANGE fix_branch_persistence_and_user_friendly_dropdown_ui END | 05-11-2026 15:58 =====
        form_layout.addRow("Manhole Connection Port / Side:", self.side_combo)

        # 2. Angle / Fitting Type (from user uploaded SWR image)
        self.fitting_combo = QComboBox()
        self.fitting_combo.addItems([
            "Plain Bend 45° (Directional Elbow)",
            "Plain Bend 87.5° / 90° (Sweep Elbow)",
            "Plain Tee (90° Lateral Branch)",
            "Plain Y (45° Wye Branch)",
            "Door Bend 87.5° (Sweep Elbow with Inspection Cap)",
            "Door Tee (90° Branch with Inspection Cap)",
            "Plain Cross Tee (4-Way Hub)",
            "Door Cross Tee (4-Way with Cleanout Door)",
            "Door Y (45° Wye with Inspection Cap)",
            "Pipe Cowl (Ventilation / Aeration Cap)",
            "Nahani Trap (Floor Gully Strainer Trap)",
            "Pipe Clip (Mounting Saddle Clamp)",
            "Direct Branch Pipe (Connect without Fitting)"
        ])

        # Preselect fitting if specified
        if getattr(self, 'initial_fitting_name', None):
            for i in range(self.fitting_combo.count()):
                if self.initial_fitting_name.lower() in self.fitting_combo.itemText(i).lower():
                    self.fitting_combo.setCurrentIndex(i)
                    break
        elif getattr(self, 'initial_fitting_aid', None):
            aid_map = {
                "DR-ANG-001": "Plain Bend 45",
                "DR-ANG-002": "Plain Bend 87.5",
                "DR-ANG-003": "Door Bend 87.5",
                "DR-ANG-004": "Plain Tee",
                "DR-ANG-005": "Door Tee",
                "DR-ANG-006": "Plain Cross Tee",
                "DR-ANG-007": "Door Cross Tee",
                "DR-ANG-008": "Plain Y",
                "DR-ANG-009": "Door Y",
                "DR-ANG-010": "Pipe Cowl",
                "DR-ANG-011": "Nahani Trap",
                "DR-ANG-012": "Pipe Clip"
            }
            kw = aid_map.get(self.initial_fitting_aid, "")
            if kw:
                for i in range(self.fitting_combo.count()):
                    if kw.lower() in self.fitting_combo.itemText(i).lower():
                        self.fitting_combo.setCurrentIndex(i)
                        break

        fitting_row = QHBoxLayout()
        fitting_row.addWidget(self.fitting_combo, stretch=1)
        self.browse_lib_btn = QPushButton("📦 Select from Library Assets")
        self.browse_lib_btn.setStyleSheet("background-color: #0284c7; color: #ffffff; font-weight: bold; padding: 6px 10px; font-size: 11px;")
        self.browse_lib_btn.setToolTip("Open Visual Assets Library to select from 12 real SWR / drainage angle fittings")
        self.browse_lib_btn.clicked.connect(self._on_browse_library_clicked)
        fitting_row.addWidget(self.browse_lib_btn)

        if hasattr(self.fitting_combo, 'view') and self.fitting_combo.view():
            self.fitting_combo.view().setStyleSheet("background-color: #0a1128; color: #ffffff; selection-background-color: #0284c7; selection-color: #ffffff;")
        form_layout.addRow("Directional Angle / Fitting:", fitting_row)

        # 3. Branch Pipe Diameter
        self.dia_spin = QDoubleSpinBox()
        self.dia_spin.setRange(150.0, 2400.0)
        self.dia_spin.setSingleStep(50.0)
        self.dia_spin.setSuffix(" mm")
        init_dia = 900.0
        p_cfg = self.current_drainage_data.get("pipe", {})
        if "internal_diameter_mm" in p_cfg:
            init_dia = float(p_cfg["internal_diameter_mm"])
        self.dia_spin.setValue(init_dia)
        form_layout.addRow("Pipe Internal Diameter:", self.dia_spin)

        # 4. Branch Pipe Length
        self.len_spin = QDoubleSpinBox()
        self.len_spin.setRange(0.5, 30.0)
        self.len_spin.setSingleStep(0.5)
        self.len_spin.setSuffix(" m")
        self.len_spin.setValue(3.5)
        form_layout.addRow("Pipe Extension Length:", self.len_spin)

        # 5. Pipe Material
        self.mat_combo = QComboBox()
        self.mat_combo.addItems([
            "Precast RCC Concrete Spun Pipe (IS 458 / Class NP3)",
            "uPVC / SWR Rigid Smooth Bore Drainage Pipe (IS 15328)",
            "HDPE Double-Wall Corrugated (DWC / IS 16098)",
            "Carbon Steel Heavy-Duty Jacking Pipe"
        ])
        form_layout.addRow("Branch Pipe Material:", self.mat_combo)

        # 6. Slope Gradient
        self.slope_spin = QDoubleSpinBox()
        self.slope_spin.setRange(0.0, 10.0)
        self.slope_spin.setSingleStep(0.25)
        self.slope_spin.setSuffix(" %")
        self.slope_spin.setValue(1.5)
        form_layout.addRow("Downward Slope Gradient:", self.slope_spin)

        content_hbox.addWidget(form_frame, stretch=1)

        # Live 2D Schematic Preview
        self.preview_widget = AnglePlacementPreviewWidget(self)
        content_hbox.addWidget(self.preview_widget, stretch=1)
        main_vbox.addLayout(content_hbox)

        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        self.save_btn = QPushButton("✔ Connect Angle Fitting")
        self.save_btn.setStyleSheet("background-color: #0284c7; color: #ffffff;")
        self.save_btn.clicked.connect(self._on_connect_clicked)
        btn_box.addWidget(self.save_btn)
        main_vbox.addLayout(btn_box)

        # Connect signals for interactive real-time preview updates
        self.mode_combo.currentIndexChanged.connect(self._on_config_changed)
        self.side_combo.currentIndexChanged.connect(self._on_config_changed)
        self.fitting_combo.currentIndexChanged.connect(self._on_config_changed)
        self.dia_spin.valueChanged.connect(self._on_config_changed)
        self.len_spin.valueChanged.connect(self._on_config_changed)

        self._on_config_changed()

    def _on_config_changed(self):
        mode_idx = self.mode_combo.currentIndex()
        if mode_idx == 0:
            place_mode = "angle_only"
            self.fitting_combo.setEnabled(True)
            self.browse_lib_btn.setEnabled(True)
            self.len_spin.setEnabled(False)
            self.slope_spin.setEnabled(False)
            self.mat_combo.setEnabled(False)
            self.save_btn.setText("✔ Connect Angle Fitting Only")
        elif mode_idx == 1:
            place_mode = "pipe_only"
            self.fitting_combo.setEnabled(False)
            self.browse_lib_btn.setEnabled(False)
            self.len_spin.setEnabled(True)
            self.slope_spin.setEnabled(True)
            self.mat_combo.setEnabled(True)
            self.save_btn.setText("✔ Insert Direct Branch Pipe Only")
        else:
            place_mode = "both"
            self.fitting_combo.setEnabled(True)
            self.browse_lib_btn.setEnabled(True)
            self.len_spin.setEnabled(True)
            self.slope_spin.setEnabled(True)
            self.mat_combo.setEnabled(True)
            self.save_btn.setText("✔ Connect Angle & Insert Pipe")

        side_text = self.side_combo.currentText().lower()
        if "right" in side_text and ("45" in side_text or "wye" in side_text or "forward" in side_text):
            side_key = "skew_forward_right"
        elif "left" in side_text and ("45" in side_text or "wye" in side_text or "forward" in side_text):
            side_key = "skew_forward"
        elif "left" in side_text or "shoulder" in side_text:
            side_key = "shoulder_left"
        elif "right" in side_text or "median" in side_text:
            side_key = "median_right"
        elif "outlet" in side_text or "downstream" in side_text or "extension" in side_text:
            side_key = "downstream"
        elif "inlet" in side_text or "upstream" in side_text:
            side_key = "upstream"
        else:
            side_key = "skew_forward"

        fitting_text = self.fitting_combo.currentText()
        target_t = "pipe" if getattr(self, 'is_pipe_target', False) else "manhole"
        mh_shape = "cylindrical" if ("cylind" in str(getattr(self.target_actor, '_drainage_component_name', '')).lower() or "circular" in str(getattr(self.target_actor, '_drainage_component_name', '')).lower()) else "square"
        self.preview_widget.set_config(
            side_key=side_key,
            side_label=self.side_combo.currentText(),
            fitting_name=fitting_text,
            fitting_id=getattr(self, 'initial_fitting_aid', 'DR-ANG-001'),
            place_mode=place_mode,
            diameter_mm=self.dia_spin.value(),
            length_m=self.len_spin.value(),
            slope_pct=self.slope_spin.value(),
            target_type=target_t,
            mh_shape=mh_shape
        )

    def _on_browse_library_clicked(self):
        try:
            dlg = DrainageAssetsLibraryDialog(parent=self, target_slot=self.target_actor, is_angle_mode=True)
            if dlg.exec_() == QDialog.Accepted and dlg.selected_asset:
                a_name = dlg.selected_asset.get("name", "")
                for i in range(self.fitting_combo.count()):
                    txt = self.fitting_combo.itemText(i)
                    if a_name and a_name.lower() in txt.lower():
                        self.fitting_combo.setCurrentIndex(i)
                        break
        except Exception as e:
            print(f"Error opening library for angle selection: {e}")

    def _on_connect_clicked(self):
        mode_idx = self.mode_combo.currentIndex()
        place_mode = "angle_only" if mode_idx == 0 else ("pipe_only" if mode_idx == 1 else "both")

        side_text = self.side_combo.currentText().lower()
        if "right" in side_text and ("45" in side_text or "wye" in side_text or "forward" in side_text):
            side_key = "skew_forward_right"
        elif "left" in side_text and ("45" in side_text or "wye" in side_text or "forward" in side_text):
            side_key = "skew_forward"
        elif "left" in side_text or "shoulder" in side_text:
            side_key = "shoulder_left"
        elif "right" in side_text or "median" in side_text:
            side_key = "median_right"
        elif "outlet" in side_text or "downstream" in side_text or "extension" in side_text:
            side_key = "downstream"
        elif "inlet" in side_text or "upstream" in side_text:
            side_key = "upstream"
        else:
            side_key = "skew_forward" 
        fitting_text = self.fitting_combo.currentText()
        fitting_aid = "DIRECT_PIPE"
        aid_lookup = [
            ("Plain Bend 45", "DR-ANG-001"),
            ("Door Bend 87.5", "DR-ANG-003"),
            ("Plain Bend 87.5", "DR-ANG-002"),
            ("Plain Cross Tee", "DR-ANG-006"),
            ("Door Cross Tee", "DR-ANG-007"),
            ("Plain Tee", "DR-ANG-004"),
            ("Door Tee", "DR-ANG-005"),
            ("Plain Y", "DR-ANG-008"),
            ("Door Y", "DR-ANG-009"),
            ("Cowl", "DR-ANG-010"),
            ("Nahani", "DR-ANG-011"),
            ("Clip", "DR-ANG-012")
        ]
        for kw, aid_val in aid_lookup:
            if kw.lower() in fitting_text.lower():
                fitting_aid = aid_val
                break
        self.result_data = {
            "action": "add_branch_pipe",
            "place_mode": place_mode,
            "side_key": side_key,
            "side_label": side_text,
            "fitting_id": fitting_aid if place_mode != "pipe_only" else "DIRECT_PIPE",
            "fitting_name": fitting_text if place_mode != "pipe_only" else "Direct Branch Pipe",
            "diameter_mm": self.dia_spin.value(),
            "length_m": self.len_spin.value(),
            "material": self.mat_combo.currentText(),
            "slope_pct": self.slope_spin.value(),
            "slot": self.target_actor
        }
        self.accept()
    # ===== VEDANT CHANGE manhole_angle_and_pipe_preview_and_isolated_placement END | 05-11-2026 15:40 =====


# ===========================================================================================================================
# VEDANT CHANGE pipe_branch_placement_dialog START | 09-12-2026 11:00 new dialog for pipe branch placement in existing pipelayer
# ===========================================================================================================================
class PipeBranchPlacementDialog(QDialog):
    """Dialog for placing a branch pipe in an existing Urban pipelayer.
    Similar to AddAngleBranchDialog's Direct Branch Pipe mode but without Material dropdown
    and with Is Branch option for pipeline networks."""
    # VEDANT CHANGE pipe_branch_placement_dialog START | 09-12-2026 11:00
    def __init__(self, asset, matching_pipelayers, current_config=None, parent=None):
        super().__init__(parent)
        self.asset = asset
        self.matching_pipelayers = matching_pipelayers  # List of (layer_name, layer_path)
        self.current_config = current_config or {}
        self.result_data = None
        self._init_ui()
    # VEDANT CHANGE pipe_branch_placement_dialog END | 09-12-2026 11:00

    def _init_ui(self):
        asset_name = getattr(self.asset, 'name', str(self.asset.get('name', 'Asset') if isinstance(self.asset, dict) else 'Asset'))
        asset_id = getattr(self.asset, 'id', str(self.asset.get('id', '—') if isinstance(self.asset, dict) else '—'))
        category = getattr(self.asset, 'category', str(self.asset.get('category', '') if isinstance(self.asset, dict) else ''))

        self.setWindowTitle(f"Place Branch Pipe: {asset_name}")
        self.setModal(True)
        self.resize(520, 500)
        self.setStyleSheet("""
            QDialog { background-color: #0b1329; color: #ffffff; font-family: 'Segoe UI', Arial, sans-serif; }
            QLabel { color: #e0e6ed; font-size: 12px; font-weight: 500; }
            QDoubleSpinBox, QLineEdit {
                background-color: #16213e; color: #ffffff; border: 1px solid #1f4068;
                border-radius: 5px; padding: 6px 8px; font-size: 13px;
            }
            QComboBox {
                background-color: #16213e;
                color: #ffffff;
                border: 1px solid #2563eb;
                border-radius: 5px;
                padding: 6px 10px;
                font-size: 13px;
                min-height: 26px;
            }
            QComboBox:hover {
                border-color: #38bdf8;
                background-color: #1a2744;
            }
            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: top right;
                width: 26px;
                border-left: 1px solid #1e3a5f;
                border-top-right-radius: 5px;
                border-bottom-right-radius: 5px;
                background-color: #0f1c3f;
            }
            QComboBox::down-arrow {
                image: none;
                border-left: 5px solid transparent;
                border-right: 5px solid transparent;
                border-top: 6px solid #38bdf8;
                width: 0px;
                height: 0px;
            }
            QComboBox QAbstractItemView {
                background-color: #0a1128;
                color: #ffffff;
                border: 1px solid #38bdf8;
                border-radius: 4px;
                selection-background-color: #0284c7;
                selection-color: #ffffff;
                padding: 4px;
                outline: none;
            }
            QComboBox QAbstractItemView::item {
                color: #ffffff;
                background-color: #0a1128;
                padding: 6px 10px;
                min-height: 28px;
                font-size: 12px;
            }
            QComboBox QAbstractItemView::item:hover {
                background-color: #1e3a8a;
                color: #38bdf8;
            }
            QComboBox QAbstractItemView::item:selected {
                background-color: #0284c7;
                color: #ffffff;
                font-weight: bold;
            }
            QCheckBox {
                color: #e0e6ed;
                font-size: 12px;
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 18px;
                height: 18px;
                border: 2px solid #38bdf8;
                border-radius: 4px;
                background-color: #0a1128;
            }
            QCheckBox::indicator:checked {
                background-color: #0284c7;
                border: 2px solid #38bdf8;
                image: url(data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMTIiIGhlaWdodD0iOSIgdmlld0JveD0iMCAwIDEyIDkiIGZpbGw9Im5vbmUiIHhtbG5zPSJodHRwOi8vd3d3LnczLm9yZy8yMDAwL3N2ZyI+CjxwYXRoIGQ9Ik0xIDQuNUw0LjUgOEwxMSAxIiBzdHJva2U9IndoaXRlIiBzdHJva2Utd2lkdGg9IjIiIHN0cm9rZS1saW5lY2FwPSJyb3VuZCIgc3Ryb2tlLWxpbmVqb2luPSJyb3VuZCIvPgo8L3N2Zz4=);
            }
            QPushButton { border-radius: 5px; font-weight: 600; font-size: 13px; padding: 8px 16px; }
        """)
        main_vbox = QVBoxLayout(self)
        main_vbox.setContentsMargins(18, 18, 18, 18)
        main_vbox.setSpacing(12)

        # Header
        header = QFrame()
        header.setStyleSheet("background-color: #16213e; border: 1px solid #1f4068; border-radius: 6px; padding: 10px;")
        h_layout = QVBoxLayout(header)
        h_layout.setSpacing(4)

        tag_lbl = QLabel(f"<b>{category.upper()}</b>  •  {asset_id}")
        tag_lbl.setStyleSheet("color: #4da8da; font-size: 11px; letter-spacing: 0.5px;")
        h_layout.addWidget(tag_lbl)

        title_lbl = QLabel(asset_name)
        title_lbl.setStyleSheet("color: #ffffff; font-size: 15px; font-weight: bold;")
        title_lbl.setWordWrap(True)
        h_layout.addWidget(title_lbl)

        main_vbox.addWidget(header)

        # Form
        form_frame = QFrame()
        form_frame.setStyleSheet("background-color: #121c38; border-radius: 6px; padding: 12px;")
        form_layout = QFormLayout(form_frame)
        form_layout.setSpacing(10)
        form_layout.setLabelAlignment(Qt.AlignLeft)

        # Pipeline Name
        self.pipeline_name_edit = QLineEdit()
        self.pipeline_name_edit.setPlaceholderText("Enter pipeline name (e.g., Main Water Line)")
        self.pipeline_name_edit.setText(str(self.current_config.get("pipeline_name", "Pipeline 1")))
        form_layout.addRow("Pipeline Name:", self.pipeline_name_edit)

        # Target Pipelayer
        self.target_pipelayer_combo = QComboBox()
        for layer_name, layer_path in self.matching_pipelayers:
            self.target_pipelayer_combo.addItem(layer_name, {"layer_name": layer_name, "layer_path": layer_path})
        if self.target_pipelayer_combo.count() == 0:
            self.target_pipelayer_combo.addItem("No Matching Pipelayer", None)
        form_layout.addRow("Target Pipelayer:", self.target_pipelayer_combo)

        # Pipe Internal Diameter
        self.dia_spin = QDoubleSpinBox()
        self.dia_spin.setRange(150.0, 3500.0)
        self.dia_spin.setSingleStep(50.0)
        self.dia_spin.setSuffix(" mm")
        init_dia = float(self.current_config.get("internal_diameter_mm", 1200.0))
        self.dia_spin.setValue(init_dia)
        form_layout.addRow("Pipe Internal Diameter:", self.dia_spin)

        # Wall Thickness
        self.thick_spin = QDoubleSpinBox()
        self.thick_spin.setRange(10.0, 400.0)
        self.thick_spin.setSingleStep(5.0)
        self.thick_spin.setSuffix(" mm")
        init_thick = float(self.current_config.get("wall_thickness_mm", 100.0))
        self.thick_spin.setValue(init_thick)
        form_layout.addRow("Wall Thickness:", self.thick_spin)

        # Segment Length
        self.len_spin = QDoubleSpinBox()
        self.len_spin.setRange(0.5, 12.0)
        self.len_spin.setSingleStep(0.5)
        self.len_spin.setSuffix(" m")
        default_l = 2.5 if "rcc" in asset_name.lower() else (6.0 if any(k in asset_name.lower() for k in ["steel", "hdpe", "pvc", "upvc"]) else 2.5)
        init_len = float(self.current_config.get("segment_length_m", default_l))
        self.len_spin.setValue(init_len)
        form_layout.addRow("Segment Length:", self.len_spin)

        # Slope Gradient
        self.slope_spin = QDoubleSpinBox()
        self.slope_spin.setRange(0.0, 10.0)
        self.slope_spin.setSingleStep(0.25)
        self.slope_spin.setSuffix(" %")
        self.slope_spin.setValue(float(self.current_config.get("slope_pct", 1.0)))
        form_layout.addRow("Slope Gradient:", self.slope_spin)

        # Is Branch checkbox
        self.is_branch_check = QCheckBox("Is Branch Connection")
        self.is_branch_check.setChecked(bool(self.current_config.get("is_branch", True)))
        self.is_branch_check.setToolTip("Enable if this pipe is a branch connection from main line (tee/wye). Disable for main line continuation.")
        form_layout.addRow("", self.is_branch_check)

        main_vbox.addWidget(form_frame)

        # Buttons
        btn_box = QHBoxLayout()
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setStyleSheet("background-color: #2b3956; color: #ffffff;")
        cancel_btn.clicked.connect(self.reject)
        btn_box.addWidget(cancel_btn)

        self.save_btn = QPushButton("✔ Place Branch Pipe")
        self.save_btn.setStyleSheet("background-color: #0284c7; color: #ffffff;")
        self.save_btn.clicked.connect(self._on_place_clicked)
        btn_box.addWidget(self.save_btn)
        main_vbox.addLayout(btn_box)

    def _on_place_clicked(self):
        # Validate target pipelayer
        target_data = self.target_pipelayer_combo.currentData()
        if not target_data:
            QMessageBox.warning(self, "No Pipelayer Selected", "Please select a valid target pipelayer.")
            return

        pipeline_name = self.pipeline_name_edit.text().strip()
        if not pipeline_name:
            QMessageBox.warning(self, "Pipeline Name Required", "Please enter a pipeline name.")
            return

        self.result_data = {
            "action": "place_pipeline_branch",
            "scope": "place_pipeline_branch",
            "pipeline_name": pipeline_name,
            "target_pipelayer": target_data,
            "internal_diameter_mm": self.dia_spin.value(),
            "wall_thickness_mm": self.thick_spin.value(),
            "segment_length_m": self.len_spin.value(),
            "slope_pct": self.slope_spin.value(),
            "is_branch": self.is_branch_check.isChecked(),
            "asset_id": getattr(self.asset, 'id', ''),
            "asset_name": getattr(self.asset, 'name', ''),
            "asset_category": getattr(self.asset, 'category', ''),
        }
        self.accept()
# ===== VEDANT CHANGE pipe_branch_placement_dialog END | 09-12-2026 11:00 =====
# // VEDANT CHANGE pipe_branch_placement_dialog END | 09-12-2026 11:00


def create_library_asset_actor(asset_id, center, dir_tan, dir_perp, up, spec=None, length=None, dia_mm=1200.0, depth_m=1.8):
    """
    Generate an authentic, high-quality 3D VTK actor for any of the 28 assets in the library.
    Correctly oriented along pipeline tangent (dir_tan), cross/lateral (dir_perp), and vertical (up) at 3D center.
    """
    import vtk
    import numpy as np

    if spec is None:
        spec = {}
    # ===== VEDANT CHANGE hud_edit_value_series_flow START | 04-11-2026 15:07 =====
    # Safely extract edited_values whether inside nested dict or at top-level
    ev = spec.get('edited_values') if isinstance(spec.get('edited_values'), dict) else (spec if isinstance(spec, dict) else {})
    # ===== VEDANT CHANGE hud_edit_value_series_flow END | 04-11-2026 15:07 =====
    # ===== VEDANT CHANGE library_asset_respect_sliced_length_and_fit_manhole START | 04-11-2026 16:22 =====
    # Respect exact passed slice length for manhole flush connection and do not overwrite with global spec
    if length is None:
        if 'segment_length_m' in ev:
            try:
                length = float(ev['segment_length_m'])
            except Exception:
                pass
    if length is None:
        length = 3.5
    if 'internal_diameter_mm' in ev:
        try:
            dia_mm = float(ev['internal_diameter_mm'])
        except Exception:
            pass

    # Compute pipe dimensions strictly from individual configuration without copying from other drainage
    thick_mm = float(ev.get('wall_thickness_mm', 100.0))
    r_in = max(0.15, (dia_mm / 2000.0))
    r_out = r_in + (thick_mm / 1000.0)
    L = max(0.15, float(length))
    D = max(1.0, float(depth_m))
    # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 extract user configurable outlet hole diameter
    hole_dia_mm = float(ev.get('outlet_hole_dia_mm') or ev.get('hole_diameter_mm') or dia_mm)
    r_hole_val = max(0.08, (hole_dia_mm / 2000.0) * 1.01)
    # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
    # ===== VEDANT CHANGE library_asset_respect_sliced_length_and_fit_manhole END | 04-11-2026 16:22 ===== 

    app = vtk.vtkAppendPolyData()
    aid = str(asset_id or '').upper().strip()
    color_rgb = (0.75, 0.75, 0.75)
    amb, diff, spec_v, spec_pow = 0.35, 0.75, 0.20, 15.0

    # ===== VEDANT CHANGE hollow_cylindrical_manhole_and_catchpit_flow_pipe START | 05-11-2026 12:00 =====
    # 1. PIPES & CONDUITS (DR-PIP-001 to DR-PIP-006) - Rendered as authentic HOLLOW pipes with water flow bore
    # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot START | 20-11-2026 11:05 authentic precast concrete pipe matching standard pipeline
    if aid == 'DR-PIP-001' or (('concrete' in str(ev.get('material', '')).lower() or 'rcc' in str(ev.get('material', '')).lower()) and aid in ('DR-PIP-001', '')): # RCC Reinforced Concrete Spun Pipe
        app.AddInputData(_make_concrete_pipe_spigot_socket(r_out, r_in, L, 'x'))
        color_rgb = (0.71, 0.73, 0.75) # IRC:SP:20 Cl. 7.7.2 Precast Concrete NP3 Stone Grey
        amb, diff, spec_v, spec_pow = 0.38, 0.80, 0.10, 8.0
    # VEDANT CHANGE match_concrete_pipe_actor_and_isolate_slot END | 20-11-2026 11:05

    elif aid == 'DR-PIP-002': # Carbon Steel Heavy-Duty Pipe
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if L >= 0.8:
            app.AddInputData(_make_pipe_hollow(r_out * 1.15, r_out, 0.08, 'x', offset=(L * 0.48, 0, 0)))
            app.AddInputData(_make_pipe_hollow(r_out * 1.15, r_out, 0.08, 'x', offset=(-L * 0.48, 0, 0)))
        color_rgb = (0.24, 0.27, 0.30)
        amb, diff, spec_v, spec_pow = 0.30, 0.85, 0.65, 30.0

    elif aid == 'DR-PIP-003': # HDPE Corrugated Subsurface Pipe
        app.AddInputData(_make_pipe_hollow(r_out * 0.96, r_in, L, 'x'))
        n_ribs = max(3, int(L / 0.18))
        for i in range(n_ribs + 1):
            rx = -L/2.0 + (i * L / n_ribs)
            app.AddInputData(_make_pipe_hollow(r_out * 1.05, r_out * 0.96, 0.05, 'x', offset=(rx, 0, 0), res=16))
        color_rgb = (0.08, 0.42, 0.82)
        amb, diff, spec_v, spec_pow = 0.32, 0.82, 0.40, 20.0

    elif aid == 'DR-PIP-004': # uPVC Smooth Bore Drainage Pipe
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if L >= 0.8:
            app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, min(0.30, L * 0.10), 'x', offset=(L * 0.44, 0, 0)))
        color_rgb = (0.78, 0.35, 0.18)
        amb, diff, spec_v, spec_pow = 0.35, 0.85, 0.30, 15.0

    elif aid == 'DR-PIP-005': # Corrugated Metal Pipe (CMP)
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        n_waves = max(4, int(L / 0.12))
        for i in range(n_waves + 1):
            wx = -L/2.0 + (i * L / n_waves)
            app.AddInputData(_make_pipe_hollow(r_out * 1.06, r_out, 0.04, 'x', offset=(wx, 0, 0), res=16))
        color_rgb = (0.68, 0.72, 0.76)
        amb, diff, spec_v, spec_pow = 0.30, 0.85, 0.70, 35.0

    elif aid == 'DR-PIP-006': # Outflow Discharge Culvert Pipe
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L * 0.85, 'x', offset=(-L * 0.075, 0, 0)))
        app.AddInputData(_make_pipe_hollow(r_out * 1.25, r_out, L * 0.15, 'x', offset=(L * 0.425, 0, 0)))
        color_rgb = (0.75, 0.74, 0.72)
        amb, diff, spec_v, spec_pow = 0.35, 0.75, 0.20, 12.0
    # ===== VEDANT CHANGE hollow_cylindrical_manhole_and_catchpit_flow_pipe END | 05-11-2026 12:00 =====

    # VEDANT CHANGE utility_pipes_assets_and_simple_nav START | 08-12-2026 16:00 3D actors for Water, Gas, Optical Fiber & Sewer pipes
    elif aid.startswith('WAT-PIP-'):
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if L >= 0.8:
            app.AddInputData(_make_pipe_hollow(r_out * 1.12, r_out, min(0.28, L * 0.09), 'x', offset=(L * 0.45, 0, 0)))
        color_rgb = (0.12, 0.47, 0.85)  # IS 2379 Sky Blue (Water)
        amb, diff, spec_v, spec_pow = 0.35, 0.82, 0.45, 22.0

    elif aid.startswith('GAS-PIP-'):
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if L >= 0.8:
            app.AddInputData(_make_pipe_hollow(r_out * 1.10, r_out, min(0.24, L * 0.08), 'x', offset=(L * 0.46, 0, 0)))
        color_rgb = (0.95, 0.80, 0.10)  # IS 2379 Safety Yellow (Gas)
        amb, diff, spec_v, spec_pow = 0.32, 0.85, 0.55, 25.0

    elif aid.startswith('OFC-PIP-'):
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if aid == 'OFC-PIP-002':
            n_ribs = max(3, int(L / 0.18))
            for i in range(n_ribs + 1):
                rx = -L / 2.0 + (i * L / n_ribs)
                app.AddInputData(_make_pipe_hollow(r_out * 1.06, r_out * 0.98, 0.05, 'x', offset=(rx, 0, 0), res=16))
        color_rgb = (0.95, 0.48, 0.08)  # Telecom Orange (OFC / Duct)
        amb, diff, spec_v, spec_pow = 0.32, 0.82, 0.45, 20.0

    elif aid in ('DR-PIP-007', 'DR-PIP-008'):
        app.AddInputData(_make_pipe_hollow(r_out, r_in, L, 'x'))
        if L >= 0.8:
            app.AddInputData(_make_pipe_hollow(r_out * 1.12, r_out, min(0.26, L * 0.10), 'x', offset=(L * 0.44, 0, 0)))
        color_rgb = (0.45, 0.26, 0.14) if aid == 'DR-PIP-007' else (0.55, 0.60, 0.65)
        amb, diff, spec_v, spec_pow = 0.35, 0.80, 0.25, 14.0
    # // VEDANT CHANGE utility_pipes_assets_and_simple_nav END | 08-12-2026 16:00

        # ===== VEDANT CHANGE chnage_manhole_to_look_like_real START | 05-11-2026 11:35 =====
    # chnage manhole to look like real
    # 2. MANHOLES & CHAMBERS (DR-MNH-001 to DR-MNH-009)
    # Generate authentic precast chambers with wall thickness, knockout holes, invert benching, and open top
    elif aid == 'DR-MNH-001': # Precast Inspection Manhole
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        mh_box_l = float(ev.get('chamber_external_length_m') or length or (float(ev.get('chamber_length_m', 1.2)) + 2.0 * t_wall_m))
        mh_box_w = float(ev.get('chamber_external_width_m') or (float(ev.get('chamber_width_m', 1.2)) + 2.0 * t_wall_m))
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_precast_chamber(mh_box_l, mh_box_w, D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-002': # Deep Drop Junction Manhole
        dh = D * 1.35
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        mh_box_l = float(ev.get('chamber_external_length_m') or length or (float(ev.get('chamber_length_m', 1.2)) + 2.0 * t_wall_m))
        mh_box_w = float(ev.get('chamber_external_width_m') or (float(ev.get('chamber_width_m', 1.2)) + 2.0 * t_wall_m))
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_precast_chamber(mh_box_l, mh_box_w, dh, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        app.AddInputData(_make_cyl(0.20, dh * 0.9, 'z', offset=(0, mh_box_w / 2.0 + 0.15, 0)))
        color_rgb = (0.72, 0.74, 0.76)

    elif aid == 'DR-MNH-003': # 2-Way Turn Manhole (90 deg Bend Chamber)
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        mh_box_l = float(ev.get('chamber_external_length_m') or length or (float(ev.get('chamber_length_m', 1.3)) + 2.0 * t_wall_m))
        mh_box_w = float(ev.get('chamber_external_width_m') or (float(ev.get('chamber_width_m', 1.3)) + 2.0 * t_wall_m))
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_precast_chamber(mh_box_l, mh_box_w, D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'y_pos'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-004': # 3-Way Junction Manhole (Tee)
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        mh_box_l = float(ev.get('chamber_external_length_m') or length or (float(ev.get('chamber_length_m', 1.4)) + 2.0 * t_wall_m))
        mh_box_w = float(ev.get('chamber_external_width_m') or (float(ev.get('chamber_width_m', 1.3)) + 2.0 * t_wall_m))
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_precast_chamber(mh_box_l, mh_box_w, D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg', 'y_pos'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-005': # 4-Way Cross Junction Manhole
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        mh_box_l = float(ev.get('chamber_external_length_m') or length or (float(ev.get('chamber_length_m', 1.4)) + 2.0 * t_wall_m))
        mh_box_w = float(ev.get('chamber_external_width_m') or (float(ev.get('chamber_width_m', 1.4)) + 2.0 * t_wall_m))
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_precast_chamber(mh_box_l, mh_box_w, D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg', 'y_pos', 'y_neg'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)
    # ===== VEDANT CHANGE chnage_manhole_to_look_like_real END | 05-11-2026 11:35 =====

    # ===== VEDANT CHANGE manhole_change_to_real START | 05-11-2026 14:15 =====
    # chnage manhole to look like real with cylindrical barrel, reducer cone, cast iron cover, foundation base slab, and pipe connections
    elif aid == 'DR-MNH-006': # Standard Straight Cylindrical Manhole (2-way straight)
        dia = float(ev.get('chamber_diameter_m', 1.5))
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_cylindrical_manhole(dia_m=dia, depth=D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-007': # 2-Way 90-Deg Turn Cylindrical Manhole
        dia = float(ev.get('chamber_diameter_m', 1.5))
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_cylindrical_manhole(dia_m=dia, depth=D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_neg', 'y_pos'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-008': # 3-Way Tee Cylindrical Manhole
        dia = float(ev.get('chamber_diameter_m', 1.5))
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_cylindrical_manhole(dia_m=dia, depth=D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg', 'y_pos'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)

    elif aid == 'DR-MNH-009': # 4-Way Cross Cylindrical Manhole
        dia = float(ev.get('chamber_diameter_m', 1.5))
        t_wall_m = float(ev.get('wall_thickness_mm', 150.0)) / 1000.0
        # VEDANT CHANGE manhole_outlet_knockout_hole_diameter START | 20-11-2026 16:55 pass configurable r_hole
        app.AddInputData(_make_real_cylindrical_manhole(dia_m=dia, depth=D, t_wall=t_wall_m, r_pipe=r_out, ports=('x_pos', 'x_neg', 'y_pos', 'y_neg'), r_hole=r_hole_val))
        # // VEDANT CHANGE manhole_outlet_knockout_hole_diameter END | 20-11-2026 16:55
        color_rgb = (0.74, 0.76, 0.78)
    # ===== VEDANT CHANGE manhole_change_to_real END | 05-11-2026 14:15 ===== 

    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection START | 05-11-2026 14:45 =====
    # Pipe Angles & Directional Fittings (DR-ANG-001 to DR-ANG-012)
    elif aid == 'DR-ANG-001': # Plain Bend 45°
        app.AddInputData(_make_pipe_elbow(r_out, r_in, 45.0, has_door=False))
        color_rgb = (0.43, 0.55, 0.69) # SWR blue-grey
    elif aid == 'DR-ANG-002': # Plain Bend 87.5° / 90°
        app.AddInputData(_make_pipe_elbow(r_out, r_in, 87.5, has_door=False))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-003': # Door Bend 87.5°
        app.AddInputData(_make_pipe_elbow(r_out, r_in, 87.5, has_door=True))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-004': # Plain Tee (90°)
        app.AddInputData(_make_pipe_tee(r_out, r_in, has_door=False))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-005': # Door Tee (90°)
        app.AddInputData(_make_pipe_tee(r_out, r_in, has_door=True))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-006': # Plain Cross Tee
        app.AddInputData(_make_pipe_tee(r_out, r_in, is_cross=True, has_door=False))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-007': # Door Cross Tee
        app.AddInputData(_make_pipe_tee(r_out, r_in, is_cross=True, has_door=True))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-008': # Plain Y (45° Wye)
        app.AddInputData(_make_pipe_wye(r_out, r_in, 45.0, has_door=False))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-009': # Door Y (45° Wye)
        app.AddInputData(_make_pipe_wye(r_out, r_in, 45.0, has_door=True))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-010': # Pipe Cowl
        app.AddInputData(_make_pipe_cowl(r_out, r_in))
        color_rgb = (0.40, 0.45, 0.52)
    elif aid == 'DR-ANG-011': # Nahani Trap
        app.AddInputData(_make_nahani_trap(r_out, r_in))
        color_rgb = (0.43, 0.55, 0.69)
    elif aid == 'DR-ANG-012': # Pipe Clip
        app.AddInputData(_make_pipe_clip(r_out))
        color_rgb = (0.35, 0.38, 0.42)
    # ===== VEDANT CHANGE enable_add_angle_and_branch_pipe_connection END | 05-11-2026 14:45 =====

    # 3. SURFACE INLETS & MOUTHS (DR-MTH-001 to DR-MTH-003)
    elif aid == 'DR-MTH-001': # Curb Opening Inlet
        app.AddInputData(_make_box(0.9, 0.7, 1.0, offset=(0, 0, 0)))
        app.AddInputData(_make_box(0.8, 0.3, 0.25, offset=(0, -0.35, 0.55)))
        color_rgb = (0.70, 0.72, 0.74)

    elif aid == 'DR-MTH-002': # Grated Stormwater Catch Basin
        app.AddInputData(_make_box(0.8, 0.6, 0.9, offset=(0, 0, 0)))
        for gb in range(5):
            gy = -0.20 + gb * 0.10
            app.AddInputData(_make_box(0.70, 0.03, 0.04, offset=(0, gy, 0.47)))
        color_rgb = (0.22, 0.24, 0.26)
        amb, diff, spec_v = 0.35, 0.85, 0.40

    elif aid == 'DR-MTH-003': # Combination Curb & Grate Inlet
        app.AddInputData(_make_box(1.0, 0.8, 1.0, offset=(0, 0, 0)))
        app.AddInputData(_make_box(0.8, 0.3, 0.25, offset=(0, -0.4, 0.55)))
        for gb in range(4):
            gy = -0.10 + gb * 0.10
            app.AddInputData(_make_box(0.70, 0.03, 0.04, offset=(0, gy, 0.52)))
        color_rgb = (0.68, 0.70, 0.72)

    # 4. CHUTES & OUTFALLS (DR-CHT-001, DR-OUTF-001)
    elif aid == 'DR-CHT-001': # Embankment Chute Drain
        app.AddInputData(_make_box(L, 0.8, 0.35, offset=(0, 0, 0)))
        app.AddInputData(_make_box(L, 0.12, 0.25, offset=(0, 0.35, 0.20)))
        app.AddInputData(_make_box(L, 0.12, 0.25, offset=(0, -0.35, 0.20)))
        color_rgb = (0.73, 0.75, 0.76)

    elif aid == 'DR-OUTF-001': # Outfall Headwall & Dissipator Apron
        app.AddInputData(_make_box(0.4, 2.2, 1.8, offset=(0, 0, 0)))
        app.AddInputData(_make_box(1.8, 2.4, 0.25, offset=(1.0, 0, -0.8)))
        app.AddInputData(_make_box(0.25, 0.35, 0.30, offset=(1.2, 0.4, -0.55)))
        app.AddInputData(_make_box(0.25, 0.35, 0.30, offset=(1.2, -0.4, -0.55)))
        color_rgb = (0.72, 0.74, 0.75)

    # 5. BEDDINGS & FOUNDATIONS (DR-BED-001, DR-BED-002)
    elif aid == 'DR-BED-001': # Concrete Cradle Bedding (Type A)
        app.AddInputData(_make_box(L, 1.4, 0.30, offset=(0, 0, -r_out * 0.8)))
        color_rgb = (0.65, 0.67, 0.69)

    elif aid == 'DR-BED-002': # First Class Granular Bedding (Type B)
        app.AddInputData(_make_box(L, 1.4, 0.22, offset=(0, 0, -r_out * 0.8)))
        color_rgb = (0.68, 0.62, 0.48)

    # VEDANT CHANGE pipe_support_stands_assets_library START | 30-11-2026 17:05 wire 5 Pipe Support & Stand 3D actors
    elif aid in ('DR-SUP-001', 'DR-SUP-002', 'DR-SUP-003', 'DR-SUP-004', 'DR-SUP-005'):
        app.AddInputData(_make_pipe_support_stand(aid, r_out, ev))
        color_rgb = (0.73, 0.76, 0.80)
        amb, diff, spec_v, spec_pow = 0.32, 0.85, 0.55, 28.0
    # // VEDANT CHANGE pipe_support_stands_assets_library END | 30-11-2026 17:05

    # 6. ROAD ASSETS & FURNITURE (RD-POL-001 to RD-MRK-001)
    elif aid == 'RD-POL-001': # Octagonal Street Light Pole
        app.AddInputData(_make_box(0.5, 0.5, 0.05, offset=(0, 0, 0)))
        app.AddInputData(_make_cyl(0.12, 9.0, 'z', offset=(0, 0, 4.5), res=8))
        app.AddInputData(_make_cyl(0.05, 2.0, 'y', offset=(0, 1.0, 9.0)))
        app.AddInputData(_make_box(0.25, 0.45, 0.12, offset=(0, 2.0, 8.95)))
        color_rgb = (0.75, 0.78, 0.82)
        amb, diff, spec_v = 0.30, 0.85, 0.65

    elif aid == 'RD-WAL-001': # Precast Concrete Crash Barrier / Side Wall
        app.AddInputData(_make_box(L, 0.45, 0.90, offset=(0, 0, 0.45)))
        color_rgb = (0.74, 0.76, 0.77)

    elif aid == 'RD-FTP-001': # Pedestrian Footpath with Kerb Stone
        app.AddInputData(_make_box(L, 1.8, 0.15, offset=(0, 0, 0.075)))
        app.AddInputData(_make_box(L, 0.15, 0.25, offset=(0, -0.9, 0.125)))
        color_rgb = (0.68, 0.70, 0.72)

    elif aid == 'RD-DIV-001': # New Jersey Concrete Median Divider
        app.AddInputData(_make_box(L, 0.60, 0.95, offset=(0, 0, 0.475)))
        color_rgb = (0.72, 0.74, 0.75)

    elif aid == 'RD-SIG-001': # Cantilever Mast-Arm Traffic Signal Pole
        app.AddInputData(_make_cyl(0.15, 6.0, 'z', offset=(0, 0, 3.0)))
        app.AddInputData(_make_cyl(0.09, 4.5, 'y', offset=(0, 2.25, 5.8)))
        app.AddInputData(_make_box(0.30, 0.35, 0.90, offset=(0, 4.2, 5.3)))
        color_rgb = (0.20, 0.22, 0.24)
        amb, diff, spec_v = 0.30, 0.85, 0.30

    elif aid == 'RD-MRK-001': # Thermoplastic Road Marking
        app.AddInputData(_make_box(L, 0.15, 0.01, offset=(0, 0, 0.005)))
        color_rgb = (0.95, 0.82, 0.10)
        amb, diff, spec_v = 0.50, 0.80, 0.10

    else:
        # Fallback default pipe cylinder
        app.AddInputData(_make_cyl(r_out, L, 'x'))
        color_rgb = (0.78, 0.77, 0.75)

    app.Update()
    pd = app.GetOutput()
    if not pd or pd.GetNumberOfPoints() == 0:
        return None

    tan_v = np.array(dir_tan, dtype=float)
    perp_v = np.array(dir_perp, dtype=float)
    up_v = np.array(up, dtype=float)
    c_v = np.array(center, dtype=float)

    if np.linalg.norm(tan_v) > 1e-6:
        tan_v = tan_v / np.linalg.norm(tan_v)
    else:
        tan_v = np.array([1.0, 0.0, 0.0])

    if np.linalg.norm(perp_v) > 1e-6:
        perp_v = perp_v / np.linalg.norm(perp_v)
    else:
        perp_v = np.array([0.0, 1.0, 0.0])

    if np.linalg.norm(up_v) > 1e-6:
        up_v = up_v / np.linalg.norm(up_v)
    else:
        up_v = np.array([0.0, 0.0, 1.0])

    # VEDANT CHANGE interactive_mouse_turn_object START | 20-11-2026 10:20 rotate asset around vertical axis
    rot_deg = float(ev.get("rotation_deg") or ev.get("angle_deg") or 0.0)
    if abs(rot_deg) > 1e-3:
        rot_rad = np.radians(rot_deg)
        cos_a = np.cos(rot_rad)
        sin_a = np.sin(rot_rad)
        new_tan = cos_a * tan_v + sin_a * perp_v
        new_perp = -sin_a * tan_v + cos_a * perp_v
        tan_v = new_tan
        perp_v = new_perp
    # VEDANT CHANGE interactive_mouse_turn_object END | 20-11-2026 10:20

    mat = vtk.vtkMatrix4x4()
    for i in range(3):
        mat.SetElement(i, 0, float(tan_v[i]))
        mat.SetElement(i, 1, float(perp_v[i]))
        mat.SetElement(i, 2, float(up_v[i]))
        mat.SetElement(i, 3, float(c_v[i]))
    mat.SetElement(3, 3, 1.0)

    tf = vtk.vtkTransform()
    tf.SetMatrix(mat)

    tf_f = vtk.vtkTransformPolyDataFilter()
    tf_f.SetInputData(pd)
    tf_f.SetTransform(tf)
    tf_f.Update()

    normals = vtk.vtkPolyDataNormals()
    normals.SetInputConnection(tf_f.GetOutputPort())
    normals.ComputePointNormalsOn()
    normals.SetSplitting(True)
    normals.SetFeatureAngle(40.0)
    normals.Update()

    mapper = vtk.vtkPolyDataMapper()
    mapper.SetInputConnection(normals.GetOutputPort())
    if pd.GetCellData().GetScalars() is not None:
        mapper.ScalarVisibilityOn()
        mapper.SetScalarModeToUseCellData()
    else:
        mapper.ScalarVisibilityOff()

    act = vtk.vtkActor()
    act.SetMapper(mapper)
    if pd.GetCellData().GetScalars() is None:
        act.GetProperty().SetColor(*color_rgb)
    act.GetProperty().SetAmbient(amb)
    act.GetProperty().SetDiffuse(diff)
    act.GetProperty().SetSpecular(spec_v)
    act.GetProperty().SetSpecularPower(spec_pow)
    # ===== VEDANT CHANGE hollow_cylindrical_manhole_and_catchpit_flow_pipe START | 05-11-2026 12:00 =====
    # Disable backface culling on all library actors so hollow inner cavities are shaded with full depth
    act.GetProperty().BackfaceCullingOff()
    # ===== VEDANT CHANGE hollow_cylindrical_manhole_and_catchpit_flow_pipe END | 05-11-2026 12:00 =====
    act._asset_id = aid
    act._rotation_deg = rot_deg
    act._is_edited_component = True
    return act
# ===== VEDANT CHANGE library_asset_3d_actor_generators END | 04-11-2026 12:50 =====

# ===== VEDANT CHANGE separate_assetslibrary_module END | 04-11-2026 09:35 =====
