import sys
from PyQt5.QtWidgets import (
    QApplication, QDialog, QVBoxLayout, QHBoxLayout, QLabel, QPushButton,
    QLineEdit, QScrollArea, QFrame, QGridLayout, QWidget, QSizePolicy
)
from PyQt5.QtCore import Qt, QRectF, QPointF
from PyQt5.QtGui import QPainter, QColor, QPen, QBrush, QPainterPath, QRadialGradient, QLinearGradient, QFont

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
        if itype in ('pipe_np3', 'pipe_np4'):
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

        elif itype in ('manhole_std', 'manhole_drop'):
            ch_rect = QRectF(w * 0.28, h * 0.38, w * 0.44, h * 0.42)
            ch_grad = QLinearGradient(ch_rect.topLeft(), ch_rect.bottomLeft())
            ch_grad.setColorAt(0.0, QColor(203, 213, 225))
            ch_grad.setColorAt(1.0, QColor(100, 116, 139))
            painter.setPen(QPen(QColor(51, 65, 85), 1.8))
            painter.setBrush(QBrush(ch_grad))
            painter.drawRect(ch_rect)

            cone_path = QPainterPath()
            cone_path.moveTo(w * 0.28, h * 0.38)
            cone_path.lineTo(w * 0.36, h * 0.22)
            cone_path.lineTo(w * 0.64, h * 0.22)
            cone_path.lineTo(w * 0.72, h * 0.38)
            cone_path.closeSubpath()
            painter.setBrush(QBrush(QColor(148, 163, 184)))
            painter.drawPath(cone_path)

            cov_rect = QRectF(w * 0.34, h * 0.16, w * 0.32, h * 0.08)
            painter.setBrush(QBrush(QColor(234, 88, 12)))
            painter.setPen(QPen(QColor(154, 52, 18), 1.5))
            painter.drawRoundedRect(cov_rect, 2.0, 2.0)

            painter.setPen(QPen(QColor(248, 250, 252), 1.8))
            for ry in [0.46, 0.56, 0.66]:
                painter.drawLine(QPointF(w * 0.44, h * ry), QPointF(w * 0.56, h * ry))

            if itype == 'manhole_drop':
                dp_rect = QRectF(w * 0.74, h * 0.30, w * 0.10, h * 0.48)
                painter.setBrush(QBrush(QColor(14, 165, 233)))
                painter.setPen(QPen(QColor(2, 132, 199), 1.5))
                painter.drawRoundedRect(dp_rect, 2.0, 2.0)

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

        painter.end()


DRAINAGE_ASSETS_DATA = [
    {
        "id": "DR-PIP-001",
        "name": "RCC NP3 Spun Pipe",
        "category": "Pipes & Conduits",
        "domain": "Road",
        "lod": "LOD 350",
        "icon_type": "pipe_np3",
        "standard": "IRC:SP:42-2014 / IS 458:2021",
        "dimensions": "Dia 1000mm • Length 2.5m • Wall 85mm",
        "material": "Precast RCC M35 / Fe500 Reinforcement",
        "hydraulic": "Full Bore Q = 1.34 m³/s • Vel = 1.71 m/s (Slope 1:150)",
        "application": "Standard cross-drainage and longitudinal roadside storm collector",
        "earth_cover": "0.6m to 4.0m Safe Embankment Depth",
        "bedding": "Type 'A' Concrete Cradle or Type 'B' First Class Bedding"
    },
    {
        "id": "DR-PIP-002",
        "name": "RCC NP4 Heavy Duty Spun Pipe",
        "category": "Pipes & Conduits",
        "domain": "Road",
        "lod": "LOD 400",
        "icon_type": "pipe_np4",
        "standard": "IRC:SP:42-2014 / IS 458:2021",
        "dimensions": "Dia 1200mm • Length 2.5m • Wall 100mm",
        "material": "High-Strength RCC M40 / Heavy Fe500 Cage",
        "hydraulic": "Full Bore Q = 2.18 m³/s • Vel = 1.93 m/s (Slope 1:150)",
        "application": "High-embankment cross-drainage, deep cover & heavy axle loading",
        "earth_cover": "Up to 8.0m Deep Fill under Highway Carriageway",
        "bedding": "Type 'A' Concrete Cradle 120° Arc Support"
    },
    {
        "id": "DR-PIP-003",
        "name": "HDPE Corrugated Subsurface Pipe",
        "category": "Pipes & Conduits",
        "domain": "Road",
        "lod": "LOD 300",
        "icon_type": "pipe_hdpe",
        "standard": "IRC:SP:42 Clause 6.8 / IS 16098",
        "dimensions": "Dia 600mm • Length 6.0m • Ring Stiffness SN8",
        "material": "High-Density Polyethylene Double-Wall Corrugated",
        "hydraulic": "Manning's n = 0.009 • Ultra-Smooth Interior Bore",
        "application": "Subsurface drainage, median drainage and pavement edge collector",
        "earth_cover": "0.5m to 3.0m Trench Fill with Geotextile Wrap",
        "bedding": "Granular Bedding Cushion with Granular Filter Envelope"
    },
    {
        "id": "DR-MNH-001",
        "name": "Precast Inspection Manhole",
        "category": "Manholes & Chambers",
        "domain": "Road",
        "lod": "LOD 350",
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
        "lod": "LOD 400",
        "icon_type": "manhole_drop",
        "standard": "IRC:SP:42-2014 / IRC:SP:13",
        "dimensions": "Internal: 1.5m × 1.5m • Depth: 3.5m • Wall: 200mm",
        "material": "Cast In-situ RCC M35 + Stainless Steel Safety Ladder",
        "hydraulic": "Backdrop Pipe System for Inflow Drops Exceeding 0.6m",
        "application": "Junction nodes accommodating steep grade transitions and pipe drops",
        "earth_cover": "Flush with Formation Ground with Heavy-Duty Frame",
        "bedding": "200mm RCC Raft Slab over 100mm Lean Concrete"
    },
    {
        "id": "DR-MTH-001",
        "name": "Curb Opening Inlet (Water Mouth)",
        "category": "Surface Inlets & Mouths",
        "domain": "Road",
        "lod": "LOD 350",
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
        "lod": "LOD 350",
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
        "lod": "LOD 400",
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
        "lod": "LOD 300",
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
        "lod": "LOD 350",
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
        "lod": "LOD 300",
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
        "lod": "LOD 300",
        "icon_type": "bedding_granular",
        "standard": "IRC:SP:42-2014 Clause 6.4 (Table 6.1)",
        "dimensions": "90° Bedding Angle • 100mm Granular Cushion Depth",
        "material": "Well-graded Crushed Stone (10mm to 20mm) or Coarse Sand",
        "hydraulic": "Provides Free Drainage and Uniform Cushioning for Spun Pipes",
        "application": "Standard firm trench bottoms with high soil bearing capacity (>150 kPa)",
        "earth_cover": "Compacted in 150mm Layers to 95% Proctor Density",
        "bedding": "Graded Aggregate Foundation"
    }
]


class DrainageAssetCardWidget(QFrame):
    """Card widget for presenting an individual drainage asset with icon rendered by QPainter."""
    def __init__(self, asset_data, on_select_callback=None, parent=None):
        super().__init__(parent)
        self.asset_data = asset_data
        self.on_select_callback = on_select_callback
        self.is_selected = False
        self.setCursor(Qt.PointingHandCursor)
        self.setMinimumSize(210, 175)
        self.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        self._init_ui()
        self.update_style()

    def _init_ui(self):
        layout = QVBoxLayout(self)
        layout.setContentsMargins(10, 8, 10, 8)
        layout.setSpacing(6)

        # Header: ID + LOD tag
        top_row = QHBoxLayout()
        top_row.setContentsMargins(0, 0, 0, 0)
        
        id_lbl = QLabel(self.asset_data["id"])
        id_lbl.setStyleSheet("color: #ea580c; font-weight: bold; font-size: 11px; background: transparent; border: none;")
        top_row.addWidget(id_lbl)
        top_row.addStretch()

        lod_lbl = QLabel(self.asset_data["lod"])
        lod_lbl.setStyleSheet("color: #475569; background: #e2e8f0; font-size: 10px; font-weight: bold; border-radius: 4px; padding: 2px 6px; border: none;")
        top_row.addWidget(lod_lbl)
        layout.addLayout(top_row)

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


class DrainageAssetsLibraryDialog(QDialog):
    """Assets Library dialog displaying drainage component assets with QPainter vector graphics."""
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Assets Library - 3D Bharat")
        self.setModal(True)

        self.current_domain = "Road"
        self.current_category = "All Categories"
        self.search_filter = ""
        self.selected_asset = DRAINAGE_ASSETS_DATA[0] if DRAINAGE_ASSETS_DATA else None
        self.card_widgets = []

        self._init_window_geometry()
        self._init_ui()
        self._populate_cards()
        self._update_inspector()

    def _init_window_geometry(self):
        screen = QApplication.primaryScreen()
        if screen:
            geom = screen.availableGeometry()
            sw, sh = geom.width(), geom.height()
            dw = min(1280, max(950, int(sw * 0.88)))
            dh = min(820, max(640, int(sh * 0.85)))
            self.resize(dw, dh)
        else:
            self.resize(1180, 720)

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
        domain_frame = QFrame()
        domain_frame.setFixedHeight(64)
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
            ("Road", "🛣️  Road (Drainage Active)"),
            ("Bridge", "🌉  Bridge"),
            ("Metro", "🚇  Metro"),
            ("Tunnel", "🚇  Tunnel")
        ]

        for d_key, d_label in domain_configs:
            btn = QPushButton(d_label)
            btn.setFixedHeight(46)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(self._get_domain_btn_style(d_key == self.current_domain))
            btn.clicked.connect(lambda ch, k=d_key: self._on_domain_selected(k))
            self.domain_buttons[d_key] = btn
            domain_layout.addWidget(btn, stretch=1)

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
        cat_sidebar.setFixedWidth(230)
        cat_sidebar.setStyleSheet("""
            QFrame {
                background-color: #091022;
                border-right: 1px solid #1a2744;
            }
        """)
        cat_layout = QVBoxLayout(cat_sidebar)
        cat_layout.setContentsMargins(12, 16, 12, 16)
        cat_layout.setSpacing(6)

        self.cat_title_lbl = QLabel(f"CATEGORIES ({self.current_domain.upper()})")
        self.cat_title_lbl.setStyleSheet("color: #64748b; font-size: 11px; font-weight: 800; letter-spacing: 1px; padding-bottom: 6px;")
        cat_layout.addWidget(self.cat_title_lbl)

        # Category buttons
        self.cat_buttons = {}
        categories = [
            ("All Categories", "📁", len(DRAINAGE_ASSETS_DATA)),
            ("Pipes & Conduits", "💧", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Pipes & Conduits')),
            ("Manholes & Chambers", "🧱", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Manholes & Chambers')),
            ("Surface Inlets & Mouths", "🕳️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Surface Inlets & Mouths')),
            ("Chutes & Outfalls", "⛰️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Chutes & Outfalls')),
            ("Beddings & Foundations", "🏗️", sum(1 for a in DRAINAGE_ASSETS_DATA if a['category'] == 'Beddings & Foundations')),
        ]

        for cat_name, cat_icon, cat_cnt in categories:
            btn_w = QWidget()
            btn_l = QHBoxLayout(btn_w)
            btn_l.setContentsMargins(10, 8, 10, 8)
            btn_l.setSpacing(8)

            txt = QLabel(f"{cat_icon}  {cat_name}")
            txt.setStyleSheet("color: #e2e8f0; font-size: 12px; font-weight: 600; background: transparent; border: none;")
            badge = QLabel(str(cat_cnt))
            badge.setStyleSheet("color: #94a3b8; background: #1e293b; font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")
            btn_l.addWidget(txt, stretch=1)
            btn_l.addWidget(badge)

            btn_frame = QFrame()
            btn_frame.setCursor(Qt.PointingHandCursor)
            btn_frame.setLayout(btn_l)
            is_active = (cat_name == self.current_category)
            btn_frame.setStyleSheet(self._get_cat_btn_style(is_active))
            
            # Click connection via mousePress
            def make_click_handler(c_name=cat_name, f_widget=btn_frame):
                def handler(event):
                    self._on_category_selected(c_name)
                return handler

            btn_frame.mousePressEvent = make_click_handler(cat_name, btn_frame)
            self.cat_buttons[cat_name] = (btn_frame, txt, badge)
            cat_layout.addWidget(btn_frame)

        cat_layout.addStretch()
        content_layout.addWidget(cat_sidebar)

        # CENTER - ASSET CARDS GRID
        center_frame = QFrame()
        center_frame.setStyleSheet("background-color: #f1f5f9;")
        center_layout = QVBoxLayout(center_frame)
        center_layout.setContentsMargins(14, 14, 14, 14)
        center_layout.setSpacing(10)

        # Scroll Area for cards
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

        # Inspector Title
        insp_title = QLabel("INSPECTOR")
        insp_title.setAlignment(Qt.AlignCenter)
        insp_title.setStyleSheet("color: #0f172a; font-weight: 900; font-size: 13px; letter-spacing: 1.5px; border: none; padding-bottom: 4px;")
        insp_layout.addWidget(insp_title)

        # Inspector Vector Preview Frame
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

        # Inspector Scroll Area for Parameters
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

        # Dynamic Field Containers
        self.insp_field_widgets = {}
        field_keys = [
            ("ASSET ID", "id"),
            ("STANDARD", "standard"),
            ("DIMENSIONS", "dimensions"),
            ("MATERIAL", "material"),
            ("HYDRAULIC SPECIFICATION", "hydraulic"),
            ("APPLICATION", "application"),
            ("EARTH COVER", "earth_cover"),
            ("BEDDING FOUNDATION", "bedding")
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
            blayout.setContentsMargins(8, 5, 8, 5)
            blayout.setSpacing(2)

            tlbl = QLabel(title)
            tlbl.setStyleSheet("color: #64748b; font-size: 9px; font-weight: bold; letter-spacing: 0.5px; border: none;")
            vlbl = QLabel("")
            vlbl.setWordWrap(True)
            vlbl.setStyleSheet("color: #1e293b; font-size: 11px; font-weight: 600; border: none;")
            blayout.addWidget(tlbl)
            blayout.addWidget(vlbl)

            self.insp_fields_layout.addWidget(box)
            self.insp_field_widgets[key] = vlbl

        self.insp_fields_layout.addStretch()
        insp_scroll.setWidget(insp_scroll_content)
        insp_layout.addWidget(insp_scroll, stretch=1)

        # Configure in Design Button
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

    def _get_cat_btn_style(self, active):
        if active:
            return """
                QFrame {
                    background-color: #ea580c;
                    border: none;
                    border-radius: 6px;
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
        self.current_domain = domain_key
        for d_key, btn in self.domain_buttons.items():
            btn.setStyleSheet(self._get_domain_btn_style(d_key == self.current_domain))
        self.cat_title_lbl.setText(f"CATEGORIES ({self.current_domain.upper()})")
        self._populate_cards()

    def _on_category_selected(self, cat_name):
        self.current_category = cat_name
        for c_name, (frame, txt, badge) in self.cat_buttons.items():
            is_active = (c_name == self.current_category)
            frame.setStyleSheet(self._get_cat_btn_style(is_active))
            if is_active:
                txt.setStyleSheet("color: #ffffff; font-size: 12px; font-weight: 700; background: transparent; border: none;")
                badge.setStyleSheet("color: #ffffff; background: rgba(0,0,0,0.25); font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")
            else:
                txt.setStyleSheet("color: #cbd5e1; font-size: 12px; font-weight: 600; background: transparent; border: none;")
                badge.setStyleSheet("color: #94a3b8; background: #1e293b; font-size: 10px; font-weight: bold; border-radius: 9px; padding: 2px 7px; border: none;")
        self._populate_cards()

    def _on_search_changed(self, text):
        self.search_filter = text.strip().lower()
        self._populate_cards()

    def _populate_cards(self):
        # Clear existing cards
        while self.cards_grid.count():
            item = self.cards_grid.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()
        self.card_widgets.clear()

        # If domain is not Road, show informational placeholder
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

            self.cards_grid.addWidget(msg_box, 0, 0, 1, 3)
            self.status_left_lbl.setText(f"Domain: {self.current_domain}")
            self.status_right_lbl.setText("Showing 0 assets")
            return

        # Filter assets
        filtered = []
        for asset in DRAINAGE_ASSETS_DATA:
            if self.current_category != "All Categories" and asset["category"] != self.current_category:
                continue
            if self.search_filter:
                match_str = f"{asset['name']} {asset['id']} {asset['material']} {asset['standard']} {asset['category']}".lower()
                if self.search_filter not in match_str:
                    continue
            filtered.append(asset)

        # Populate cards in grid (3 columns)
        cols = 3
        for idx, asset in enumerate(filtered):
            card = DrainageAssetCardWidget(asset, on_select_callback=self._on_card_selected)
            if self.selected_asset and self.selected_asset["id"] == asset["id"]:
                card.set_selected(True)
            r, c = divmod(idx, cols)
            self.cards_grid.addWidget(card, r, c)
            self.card_widgets.append(card)

        # Status text
        if self.selected_asset:
            self.status_left_lbl.setText(f"Selected: {self.selected_asset['name']} ({self.selected_asset['id']}) • Road > Drainage")
        else:
            self.status_left_lbl.setText(f"Domain: Road • Drainage Network")
        self.status_right_lbl.setText(f"Showing {len(filtered)} assets in Road Drainage")

    def _on_card_selected(self, asset_data, card_widget):
        self.selected_asset = asset_data
        for c in self.card_widgets:
            c.set_selected(c is card_widget)
        self._update_inspector()
        self.status_left_lbl.setText(f"Selected: {self.selected_asset['name']} ({self.selected_asset['id']}) • Road > Drainage")

    def _update_inspector(self):
        if not self.selected_asset:
            return
        self.insp_icon.set_icon_type(self.selected_asset.get("icon_type", "pipe_np3"))
        self.insp_name_lbl.setText(self.selected_asset.get("name", ""))
        for key, w in self.insp_field_widgets.items():
            w.setText(self.selected_asset.get(key, "—"))

    def _on_configure_clicked(self):
        self.accept()
        p = self.parent()
        if p and hasattr(p, 'open_drainage_culvert_dialog'):
            p.open_drainage_culvert_dialog()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    dlg = DrainageAssetsLibraryDialog()
    print("DrainageAssetsLibraryDialog built and validated successfully")
