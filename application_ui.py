# Application_UI.py
import os
from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QVBoxLayout, QHBoxLayout, QLabel, QProgressBar, QWidget, QGroupBox, QMenu, QAction, QComboBox, QLineEdit,
    QFrame, QPushButton, QToolButton, QSizePolicy, QTextEdit, QCheckBox, QScrollArea, QSlider, QListWidget, QStackedWidget, QMessageBox, QDialog,
    QRadioButton, QGraphicsOpacityEffect
    
)
from PyQt5.QtCore import Qt, QByteArray, QSize, QRectF, QTimer, QPoint, QEvent, QPropertyAnimation, QEasingCurve, QRect, QParallelAnimationGroup
from datetime import datetime, timedelta
from PyQt5.QtGui import QPixmap, QPainter, QIcon, QFont, QDoubleValidator, QCursor, QColor, QRegion, QPen, QBrush, QPainterPath
import os
from utils import resource_path
from PyQt5.QtSvg import QSvgRenderer

import matplotlib.pyplot as plt
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
from matplotlib.figure import Figure
import matplotlib.ticker as ticker

# VTK imports
from vtkmodules.qt.QVTKRenderWindowInteractor import QVTKRenderWindowInteractor
from vtkmodules.vtkInteractionStyle import vtkInteractorStyleTrackballCamera
from vtkmodules.vtkRenderingCore import (vtkRenderer)
from vtkmodules.vtkCommonColor import vtkNamedColors

from digging_point import DiggingPointInput
from API import WorksheetAPI
from dialogs import ShareWithBuddiesDialog, ExpandingRoadDialog

# ===== VEDANT CHANGE bridge_ui_user_profile_card START | 25-11-2026 10:42 add Bridge UserProfileCard UI =====
class UserProfileCard(QWidget):
    """Floating user profile card shown when avatar button is clicked."""
    def __init__(self, parent=None):
        super().__init__(parent, Qt.Popup | Qt.FramelessWindowHint)
        self.setAttribute(Qt.WA_StyledBackground, True)
        self.setFixedWidth(280)
        self.setStyleSheet("""
            UserProfileCard {
                background: #ffffff;
                border: 1px solid #e0e0e0;
                border-radius: 12px;
            }
        """)
        from PyQt5.QtWidgets import QGraphicsDropShadowEffect
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setBlurRadius(20)
        shadow.setColor(QColor(0, 0, 0, 60))
        shadow.setOffset(0, 4)
        self.setGraphicsEffect(shadow)

        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(0)

        header = QFrame()
        header.setFixedHeight(70)
        header.setStyleSheet("background: qlineargradient(x1:0,y1:0,x2:1,y2:1,stop:0 #3f51b5,stop:1 #5c6bc0); border-radius: 12px 12px 0 0;")
        h_lay = QHBoxLayout(header)
        h_lay.setContentsMargins(15, 10, 15, 10)

        self.avatar_lbl = QLabel("👤")
        self.avatar_lbl.setStyleSheet("font-size: 32px; background: transparent; border: none;")
        h_lay.addWidget(self.avatar_lbl)

        name_col = QVBoxLayout()
        self.name_lbl = QLabel("User")
        self.name_lbl.setStyleSheet("color: white; font-weight: bold; font-size: 14px; background: transparent; border: none;")
        self.role_lbl = QLabel("Student")
        self.role_lbl.setStyleSheet("color: rgba(255,255,255,0.75); font-size: 11px; background: transparent; border: none;")
        name_col.addWidget(self.name_lbl)
        name_col.addWidget(self.role_lbl)
        h_lay.addLayout(name_col)
        layout.addWidget(header)

        info_frame = QFrame()
        info_frame.setStyleSheet("background: white; border: none;")
        info_lay = QVBoxLayout(info_frame)
        info_lay.setContentsMargins(15, 12, 15, 8)
        info_lay.setSpacing(8)

        self.email_row = self._row("📧", "email@example.com")
        self.expiry_row = self._row("📅", "License: --")
        info_lay.addLayout(self.email_row[0])
        info_lay.addLayout(self.expiry_row[0])
        layout.addWidget(info_frame)

        div = QFrame()
        div.setFrameShape(QFrame.HLine)
        div.setStyleSheet("color: #eeeeee;")
        layout.addWidget(div)

        logout_container = QFrame()
        logout_container.setStyleSheet("background: #fafafa; border-radius: 0 0 12px 12px;")
        logout_lay = QVBoxLayout(logout_container)
        logout_lay.setContentsMargins(10, 6, 10, 8)
        logout_lay.setAlignment(Qt.AlignCenter)

        self.logout_btn = QPushButton("🚪  Logout")
        self.logout_btn.setFixedSize(110, 28)
        self.logout_btn.setCursor(Qt.PointingHandCursor)
        self.logout_btn.setToolTip("Logout")
        logout_icon_path = resource_path(os.path.join("data", "logout_pill.png"))
        if os.path.exists(logout_icon_path):
            self.logout_btn.setText("")
            self.logout_btn.setFixedSize(88, 28)
            self.logout_btn.setIcon(QIcon(logout_icon_path))
            self.logout_btn.setIconSize(QSize(84, 27))
        self.logout_btn.setStyleSheet("""
            QPushButton {
                background: transparent;
                border: none;
                border-radius: 14px;
                color: #c62828;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background: rgba(209, 79, 79, 0.12);
            }
            QPushButton:pressed {
                background: rgba(209, 79, 79, 0.25);
            }
        """)
        logout_lay.addWidget(self.logout_btn, alignment=Qt.AlignCenter)
        layout.addWidget(logout_container)

    def _row(self, icon, text):
        row = QHBoxLayout()
        icon_lbl = QLabel(icon)
        icon_lbl.setFixedWidth(22)
        icon_lbl.setStyleSheet("font-size: 14px; background: transparent; border: none;")
        val_lbl = QLabel(text)
        val_lbl.setStyleSheet("font-size: 12px; color: #444; background: transparent; border: none;")
        val_lbl.setWordWrap(True)
        row.addWidget(icon_lbl)
        row.addWidget(val_lbl)
        return row, val_lbl

    def update_info(self, name, email, expiry_date_str):
        self.name_lbl.setText(name)
        self.email_row[1].setText(email)
        self.expiry_row[1].setText(f"License Expires: {expiry_date_str}")
        try:
            exp = datetime.strptime(expiry_date_str, "%d %b %Y")
            days_left = (exp - datetime.now()).days
            color = "#e53935" if days_left <= 7 else "#2e7d32"
            self.expiry_row[1].setStyleSheet(f"font-size: 12px; font-weight: bold; color: {color}; background: transparent; border: none;")
        except Exception:
            pass
# ===== VEDANT CHANGE bridge_ui_user_profile_card END | 25-11-2026 10:42 =====
# =====================================================================================================================================
#                                               ***  CLASS - Start Page ***
# =====================================================================================================================================
class StartOverlay(QFrame):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setObjectName("StartOverlay")
        self.setStyleSheet("""
            #StartOverlay {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                    stop:0 rgba(15, 25, 45, 0.98), 
                    stop:1 rgba(10, 15, 30, 1.0));
                border: 2px solid rgba(0, 200, 255, 0.5);
                border-radius: 20px;
            }
            #StartOverlay QLabel {
                background: transparent;
                border: none;
            }
            #StartOverlay QWidget#card_container {
                background: transparent;
            }
        """)
        
        # Main layout for overlay
        overlay_layout = QVBoxLayout(self)
        overlay_layout.setContentsMargins(0, 0, 0, 0)
        overlay_layout.setSpacing(0)
        
        # Centered container for cards
        center_container = QWidget()
        center_container.setObjectName("card_container")
        center_layout = QHBoxLayout(center_container)
        center_layout.setContentsMargins(50, 50, 50, 50)
        center_layout.setSpacing(60)
        center_layout.setAlignment(Qt.AlignCenter)
        
        # 1. Create New Worksheet Card (AutoCAD "Start Drawing" style)
        self.create_card = self.create_action_card(
            "Create New Worksheet", 
            "Initialize a new project, define project boundaries, and set up your design workspace.", 
            "📄", 
            "#00BCD4"
        )
        center_layout.addWidget(self.create_card)
        
        # 2. Open Existing Worksheet Card
        self.open_card = self.create_action_card(
            "Open Existing Worksheet",
            "Load and continue working on your previously saved projects and measurements.",
            "📂",
            "#FF9800"
        )
        center_layout.addWidget(self.open_card)

        # 3. View System Design Card (NEW)
        self.view_design_card = self.create_action_card(
            "View System Design",
            "Browse and load 3D system designs from the road design library.",
            "🖼️",
            "#4CAF50"
        )
        center_layout.addWidget(self.view_design_card)

        overlay_layout.addStretch(1)
        overlay_layout.addWidget(center_container)
        overlay_layout.addStretch(1)
        
        # Footer
        footer = QLabel("3D Bharat Road Design Tool")
        footer.setAlignment(Qt.AlignCenter)
        footer.setStyleSheet("color: #fff; font-size: 28px; margin-bottom: 20px;")
        overlay_layout.addWidget(footer)

    def create_action_card(self, title, desc, icon_char, accent_color):
        card = QFrame()
        card.setFixedSize(380, 500)
        card.setCursor(Qt.PointingHandCursor)
        card.setStyleSheet(f"""
            QFrame {{
                background-color: #252525;
                border: 1px solid #3d3d3d;
                border-radius: 8px;
            }}
            QFrame:hover {{
                background-color: #2d2d2d;
                border: 2px solid {accent_color};
            }}
        """)
        
        card_layout = QVBoxLayout(card)
        card_layout.setContentsMargins(30, 40, 30, 40)
        card_layout.setSpacing(25)
        
        # Large Icon placeholder
        icon_label = QLabel(icon_char)
        icon_label.setAlignment(Qt.AlignCenter)
        icon_label.setStyleSheet(f"font-size: 100px; color: {accent_color}; background: transparent; border: none;")
        card_layout.addWidget(icon_label)
        
        # Title
        title_label = QLabel(title)
        title_label.setAlignment(Qt.AlignCenter)
        title_label.setWordWrap(True)
        title_label.setStyleSheet(f"font-size: 26px; font-weight: bold; color: #fff; background: transparent; border: none;")
        card_layout.addWidget(title_label)
        
        # Description
        desc_label = QLabel(desc)
        desc_label.setAlignment(Qt.AlignCenter)
        desc_label.setWordWrap(True)
        desc_label.setStyleSheet("font-size: 14px; color: #aaa; background: transparent; border: none; line-height: 1.5;")
        card_layout.addWidget(desc_label)
        
        card_layout.addStretch()
        
        # Selection Indicator / Button
        self.btn = QPushButton("GET STARTED")
        self.btn.setFixedHeight(50)
        self.btn.setStyleSheet(f"""
            QPushButton {{
                background-color: transparent;
                color: {accent_color};
                border: 2px solid {accent_color};
                border-radius: 5px;
                font-weight: bold;
                font-size: 16px;
            }}
            QPushButton:hover {{
                background-color: {accent_color};
                color: white;
            }}
        """)
        card_layout.addWidget(self.btn)
        
        # Store for referencing
        card.action_button = self.btn
        
        return card

# =====================================================================================================================================
#                                               ***  CLASS - Appilcation UI Constructor ***
# =====================================================================================================================================
class ApplicationUI(QMainWindow):
    def __init__(self):
        super().__init__()
        self.point_cloud = None
        self.vtk_widget = None
        self.renderer = None
        self.message_section = None
        self.message_text = None
        self.message_visible = False
        self.canvas = None
        self.ax = None
        self.scale_ax = None # For scale graph
        self.start_point = None
        self.end_point = None
        self.total_distance = 100.0
        self.original_total_distance = self.total_distance
        self.zero_line_actor = None
        self.zero_start_actor = None
        self.zero_end_actor = None
        self.zero_graph_line = None
        self.zero_line_set = False
        self.zero_start_point = None
        self.zero_end_point = None
        self.zero_start_km = None
        self.zero_start_chainage = None
        self.zero_end_km = None
        self.zero_end_chainage = None
        self.zero_interval = None
        self.zero_physical_dist = 0.0
        self.zero_start_z = 0.0 # Reference zero elevation (Z of Point_1)
        self.drawing_zero_line = False
        self.zero_points = []
        self.temp_zero_actors = []
        self.line_types = {
            'construction': {'color': 'red', 'polylines': [], 'artists': []},
            'surface': {'color': 'green', 'polylines': [], 'artists': []},
            'zero': {'color':'purple', 'polylines': [], 'artists':[]},
            'road_surface': {'color': 'blue', 'polylines': [], 'artists': []},
            'deck_line': {'color': 'blue', 'polylines': [], 'artists': []},
            'projection_line': {'color': 'green', 'polylines': [], 'artists': []},
            'construction_dots': {'color': 'red', 'polylines': [], 'artists': []},
            'material': {'color': 'orange', 'polylines': [], 'artists': []}
        }
        self.active_line_type = None
        self.current_points = []
        self.current_artist = None
        self.cid_click = None
        self.cid_key = None

# --------------------------------------------------------------------------------------------------------------------------------
        self.PENCIL_SVG = """<svg xmlns="http://www.w3.org/2000/svg" width="24" height="24"
        viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2"
        stroke-linecap="round" stroke-linejoin="round">
        <path d="M12 20h9"/> <path d="M16.5 3.5a2.121 2.121 0 0 1 3 3L7 19l-4 1 1-4L16.5 3.5z"/>
        </svg>"""

# --------------------------------------------------------------------------------------------------------------------------------
        self.svg_left = b"""<svg width="30" height="30" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M15 18L9 12L15 6" stroke="white" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>"""
        self.svg_right = b"""<svg width="30" height="30" viewBox="0 0 24 24" fill="none" xmlns="http://www.w3.org/2000/svg">
        <path d="M9 6L15 12L9 18" stroke="white" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>"""
# --------------------------------------------------------------------------------------------------------------------------------
        self.baseline_actors = []
        self.measurement_actors = []
        self.measurement_points = []
        self.point_cloud = None
        self.point_cloud_actor = None
        # Colors
        self.colors = vtkNamedColors()
        self.measurement_active = True
        self.current_measurement = None
        self.measurement_started = False
        self.main_line_actor = None
        self.point_a_actor = None
        self.point_b_actor = None

        self.current_vertical_points = []        # stores the two points of the current vertical line
        self.is_presized_mode = False
        # Initialize actors for horizontal line measurement
        self.horizontal_line_actor = None
        self.point_p_actor = None
        self.point_q_actor = None
        self.horizontal_distance_label_actor = None
        # To save and load actors
        self.vertical_points = [] # for vertical line
        self.horizontal_points = [] # for horizontal line
        # For polygon
        self.polygon_points = []
        self.polygon_actors = []
        self.vertical_height_meters = 0.0 # Store vertical height
        self.distance_label_actor = None # Store distance label actor
        self.polygon_area_meters = 0.0 # Store polygon Surface Area
        self.horizontal_length_meters = 0.0 # Store horizontal length
        self.polygon_perimeter_meters = 0.0
        self.polygon_volume_meters = 0.0
        self.polygon_outer_surface_meters = 0.0
        self.presized_volume = 0.0
        self.presized_outer_surface = 0.0
        # ============ Aniket Addded on 07-05-2026 : for the point cloud data freez on X & Y axis ======
        # NEW: View control states
        self.freeze_view = False # Track if view is frozen
        self.rotation_values = {
            'x_left': 90.0,
            'x_right': 90.0,
            'y_left': 90.0,
            'y_right': 90.0,
        }
        self.rotation_lock_active = False
        self.rotation_lock_dragging = False
        self.rotation_lock_observer_tags = []
        self.rotation_lock_state = None
        # ===============================================================================
        self.plotting_active = True # Track if plotting is active
        self.preview_actors = []
        self.all_graph_lines = []
        self.redo_stack = []
        self.current_redo_points = []

        # Initialize the list to track items
        self.material_items = []  # Important: add this in __init__ or here

        # Add this new variable to store point labels
        self.point_labels = []  # For storing point label annotations
        self.current_point_labels = []  # For current drawing session

        self.three_D_layers_layout = None
        self.two_D_layers_layout = None

        # ADD THESE TWO LINES
        self.three_D_frame = None   # Will hold the 3D Layers frame
        self.two_D_frame = None     # Will hold the 2D Layers frame

        self.current_worksheet_name = None
        self.current_project_name = None

        # App-level mode must exist before initUI() applies the initial mode.
        self.app_mode = "Design"

        self.initUI()
        self.create_progress_bar()
        self.create_file_load_section()
        self.create_action_section()
        self.create_measurement_section()
        self.create_output_section()
        self.create_menu_section()
        self.create_simulation_panel()

        # Add curve-related attributes here:
        self.curve_annotation = None
        self.curve_arrow_annotation = None
        self.curve_pick_id = None
        self.curve_annotation_x_pos = None

        # To store the last point of the surface line (for curve annotation)
        self.last_surface_point_x = None

        self.curve_annotation_x_pos = None  # To remember where it is placed

        # ADD THESE NEW VARIABLES (near other self. variables)
        self.curve_pick_id = None  # For clickable annotation
        self.curve_annotation = None
        self.curve_arrow_annotation = None
        self.current_curve_config = {'outer_curve': False, 'inner_curve': False, 'angle': 0.0}
        self.curve_active = False  # NEW: Track if a curve is currently active

        # Add these attributes
        self.current_mode = None  # 'road' or 'bridge'
        self.road_lines_data = {}  # Store road lines when switching to bridge
        self.bridge_lines_data = {}  # Store bridge lines when switching to road

        # Add these to the __init__ method
        self.road_lines_data = {
            'construction': {'polylines': [], 'artists': []},
            'surface': {'polylines': [], 'artists': []},
            'road_surface': {'polylines': [], 'artists': []},
            'zero': {'polylines': [], 'artists': []}
        }

        self.bridge_lines_data = {
            'deck_line': {'polylines': [], 'artists': []},
            'projection_line': {'polylines': [], 'artists': []},
            'construction_dots': {'polylines': [], 'artists': []},
            'zero': {'polylines': [], 'artists': []}
        }

        self.current_mode = None 

        # Per-layer actor tracking: { layer_full_path: [vtk_actor, ...] }
        # Used to independently remove a specific layer's 3D actors when eye is toggled off
        self._per_layer_actors = {}

        # In the __init__ method, add these attributes:
        self.last_click_time = 0
        self.double_click_threshold = 0.5

        self.construction_dot_artists = [] 

        self.material_items = []

        # Create a layout for material items if it doesn't exist
        if not hasattr(self, 'material_items_layout'):
            self.material_items_layout = QVBoxLayout()
            self.material_items_layout.setContentsMargins(0, 0, 0, 0)
            self.material_items_layout.setSpacing(5)
            
            # Create a widget to hold the material items
            material_items_widget = QWidget()
            material_items_widget.setLayout(self.material_items_layout)

        # Track last clicked point for elevation angle
        self.last_clicked_surface_point = None  # Store (chainage, elevation)
        self.last_clicked_point_index = -1      # Index in current polyline

# ========================================================================================================================================================
#                                                           *** Application UI Function ***
# =========================================================================================================================================================
    def show_viewer(self):
        """Switch to the 3D/2D viewer and show side panels."""
        self.set_menu_buttons_enabled(True)
        if hasattr(self, 'start_page'):
            self.start_page.setVisible(False)
        # Force a re-render with a small delay once visible to avoid OpenGL glitches
        if hasattr(self, 'vtk_widget'):
            QTimer.singleShot(100, lambda: self.vtk_widget.GetRenderWindow().Render())
        if hasattr(self, 'threeD_button'):
            QTimer.singleShot(0, self.update_3d_button_position)
        # Show floating overlay buttons (hidden during start screen)
        for _btn in ('threeD_button', 'camera_floating_button', 'rotation_state_badge'):
            if hasattr(self, _btn):
                getattr(self, _btn).setVisible(True)
                getattr(self, _btn).raise_()
        # Show the left panel
        if hasattr(self, 'left_section'):
            self.left_section.setVisible(True)

    def show_start_screen(self):
        """Switch to the AutoCAD-like start screen."""
        self.set_menu_buttons_enabled(False)
        if hasattr(self, 'start_page'):
            self.start_page.setVisible(True)
            self.start_page.raise_()
        # Make sure the left panel is visible even on start screen
        if hasattr(self, 'left_section'):
            self.left_section.setVisible(True)

        # Hide floating overlay buttons — not relevant on the start screen
        for _btn in ('threeD_button', 'camera_floating_button', 'rotation_state_badge'):
            if hasattr(self, _btn):
                getattr(self, _btn).setVisible(False)
    
    def set_menu_buttons_enabled(self, enabled):
        buttons = [
            'edit_button', 'clear_button', 'copy_button', 'paste_button',
            'save_file_button', 'save_worksheet_button', 'tunnel_excavation_button',
            'expanding_road_button', 'excavation_btn', 'digging_menu_btn'
        ]
        for btn_name in buttons:
            if hasattr(self, btn_name):
                getattr(self, btn_name).setEnabled(enabled)

    def _slow_mouse_move(self, obj, event):
        """Slow down mouse rotation, panning, and zooming by scaling the delta."""
        if not hasattr(self, 'interactor') or not self.interactor:
            return
        style = self.interactor.GetInteractorStyle()
        if style:
            state = style.GetState()
            if state != 0:  # 1=Rotate, 2=Pan, 3=Spin, 4=Dolly/Zoom
                last = self.interactor.GetLastEventPosition()
                curr = self.interactor.GetEventPosition()
                dx = curr[0] - last[0]
                dy = curr[1] - last[1]
                # Scale down movement to reduce speed (e.g., 5% of original speed)
                speed_factor = 0.0005
                self.interactor.SetEventPosition(int(last[0] + dx * speed_factor), int(last[1] + dy * speed_factor))

    # ===== VEDANT CHANGE user_profile_and_assets_toolbar START | 06-10-2026 =====
    # Toolbar configured as requested with Assets button and original button widths
    # ===== VEDANT CHANGE user_profile_and_assets_toolbar END | 06-10-2026 =====

    def initUI(self):
        self.setWindowTitle('3D Bharat Design & Measurement Tool')
        self.setWindowIcon(QIcon(resource_path(os.path.join("data", "MI_logo.png"))))
        self.setGeometry(100, 100, 1200, 800)
        # ===== VEDANT CHANGE bridge_ui_titlebar_and_ribbon START | 25-11-2026 10:42 adopt Bridge frameless title bar and dark ribbon =====
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.Window)
        self._drag_pos = None

        # Main vertical layout for the entire window
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Custom Title Bar (Bridge UI style)
        title_bar = QFrame()
        title_bar.setObjectName("CustomTitleBar")
        title_bar.setFixedHeight(40)
        title_bar.setStyleSheet("""
            QFrame#CustomTitleBar {
                background: #ffffff;
                border: none;
                border-bottom: 1px solid #e0e0e0;
            }
            QPushButton {
                background: transparent; color: #263238; border: none;
                font-size: 14px; padding: 0 10px;
            }
            QPushButton:hover#btn_min   { background: #f0f0f0; }
            QPushButton:hover#btn_max   { background: #f0f0f0; }
            QPushButton:hover#btn_close { background: #e53935; color: white; }
            QPushButton:pressed#btn_min { background: #e0e0e0; }
            QPushButton:pressed#btn_max { background: #e0e0e0; }
            QPushButton:pressed#btn_close { background: #c62828; color: white; }
        """)
        tb_layout = QHBoxLayout(title_bar)
        tb_layout.setContentsMargins(10, 0, 0, 0)
        tb_layout.setSpacing(0)

        tb_icon = QLabel()
        tb_logo_path = resource_path(os.path.join("data", "3D Bharat logo.png"))
        if os.path.exists(tb_logo_path):
            pix = QPixmap(tb_logo_path).scaled(30, 30, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            tb_icon.setPixmap(pix)
        tb_icon.setStyleSheet("background:transparent; border:none; margin-right:8px;")
        tb_layout.addWidget(tb_icon)

        tb_title = QLabel("3D Bharat Road Design Tool")
        tb_title.setStyleSheet("color:#1a237e; font-size:15px; font-weight:bold; background:transparent; border:none;")
        tb_layout.addWidget(tb_title)

        tb_layout.addStretch()

        # Compact Earnings pill in title bar (preserves Road earning_frame feature)
        self.earning_frame = QFrame()
        self.earning_frame.setFixedHeight(28)
        self.earning_frame.setCursor(Qt.PointingHandCursor)
        self.earning_frame.setToolTip("My Earnings — Click for details")
        self.earning_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0, stop:0 #e8f5e9, stop:1 #f1f8e9);
                border: 1px solid #81c784;
                border-radius: 14px;
                padding: 0 8px;
                margin-right: 10px;
            }
            QFrame:hover {
                background: #c8e6c9;
                border-color: #4caf50;
            }
            QLabel {
                background: transparent;
                border: none;
                color: #1b5e20;
                font-family: "Segoe UI", Arial, sans-serif;
                font-size: 12px;
                font-weight: bold;
            }
        """)
        earning_layout = QHBoxLayout(self.earning_frame)
        earning_layout.setContentsMargins(6, 0, 6, 0)
        earning_layout.setSpacing(5)
        top_earning_label = QLabel("💰 Earnings:")
        amount_label = QLabel("$ 20.20")
        earning_layout.addWidget(top_earning_label)
        earning_layout.addWidget(amount_label)
        self.earning_frame.mousePressEvent = self.show_how_to_earn_dialog
        tb_layout.addWidget(self.earning_frame)

        # User Profile Card + Avatar Button (Bridge UI style)
        self.user_profile_card = UserProfileCard(self)
        self.user_profile_card.logout_btn.clicked.connect(self.close)
        self.user_profile_card.hide()

        self.user_menu_btn = QPushButton("👤")
        self.user_menu_btn.setObjectName("user_menu_btn")
        self.user_menu_btn.setFixedSize(30, 30)
        self.user_menu_btn.setToolTip("My Profile")
        self.user_menu_btn.setCursor(Qt.PointingHandCursor)
        self.user_menu_btn.setStyleSheet("""
            QPushButton {
                background: #3f51b5; color: white;
                font-size: 13px; font-weight: bold;
                border: 2px solid #e8eaf6;
                border-radius: 15px; padding: 0;
            }
            QPushButton:hover { background: #303f9f; border-color: #3f51b5; }
        """)

        def _toggle_profile_card():
            if self.user_profile_card.isVisible():
                self.user_profile_card.hide()
            else:
                btn_pos = self.user_menu_btn.mapToGlobal(QPoint(0, self.user_menu_btn.height() + 4))
                card_x = btn_pos.x() - self.user_profile_card.width() + self.user_menu_btn.width()
                self.user_profile_card.move(card_x, btn_pos.y())
                self.user_profile_card.show()
                self.user_profile_card.raise_()

        self.user_menu_btn.clicked.connect(_toggle_profile_card)
        tb_layout.addWidget(self.user_menu_btn)

        sep = QFrame()
        sep.setFixedWidth(10)
        sep.setStyleSheet("background:transparent; border:none;")
        tb_layout.addWidget(sep)

        btn_min = QPushButton("─")
        btn_min.setObjectName("btn_min")
        btn_min.setFixedSize(46, 40)
        btn_min.clicked.connect(self.showMinimized)

        self._is_maximized = False
        btn_max = QPushButton("□")
        btn_max.setObjectName("btn_max")
        btn_max.setFixedSize(46, 40)

        def _toggle_max():
            if self._is_maximized:
                self.showNormal()
                btn_max.setText("□")
            else:
                self.showMaximized()
                btn_max.setText("❐")
            self._is_maximized = not self._is_maximized

        btn_max.clicked.connect(_toggle_max)

        btn_close = QPushButton("✕")
        btn_close.setObjectName("btn_close")
        btn_close.setFixedSize(46, 40)
        btn_close.clicked.connect(self.close)

        for b in (btn_min, btn_max, btn_close):
            b.setStyleSheet(b.styleSheet())
            tb_layout.addWidget(b)

        title_bar.mousePressEvent = self._tb_mouse_press
        title_bar.mouseMoveEvent = self._tb_mouse_move
        title_bar.mouseDoubleClickEvent = lambda e: _toggle_max()

        self.title_bar = title_bar
        main_layout.addWidget(title_bar)

        # -----------------------------------------------------------------
        # TOP SECTION – Ribbon Tab Bar (Bridge UI Style)
        # ------------------------------------------------------------------
        top_section = QFrame()
        top_section.setObjectName("TopSection")
        top_section.setFixedHeight(34)
        top_section.setStyleSheet("""
            QFrame#TopSection {
                background-color: #262e38;
                border: none;
                border-bottom: 1px solid #1c222a;
            }
        """)
        top_layout = QHBoxLayout(top_section)
        top_layout.setContentsMargins(6, 3, 6, 3)
        top_layout.setSpacing(4)
        top_layout.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)

        tab_btn_style = """
            QPushButton {
                background: transparent;
                color: #d2d8e0;
                border: none;
                border-radius: 2px;
                padding: 0 10px;
                font-size: 12px;
                font-weight: bold;
                min-height: 26px;
                max-height: 26px;
            }
            QPushButton:hover {
                background-color: #374251;
                color: #ffffff;
            }
            QPushButton:checked {
                background-color: #1a2029;
                color: #ffffff;
                border-bottom: 2px solid #0078d4;
            }
            QPushButton:pressed {
                background-color: #141920;
            }
        """
        self.tab_btn_style = tab_btn_style

        # Left Panel Toggle Button (green arrow button at far left)
        self.left_panel_toggle_btn = QToolButton(top_section)
        self.left_panel_toggle_btn.setFixedSize(36, 24)
        self.left_panel_toggle_btn.setText("▶")
        self.left_panel_toggle_btn.setCursor(Qt.PointingHandCursor)
        self.left_panel_toggle_btn.setStyleSheet("""
            QToolButton {
                background-color: #28a745;
                border: none;
                border-radius: 3px;
                color: white;
                font-weight: bold;
                font-size: 14px;
            }
            QToolButton:hover { background-color: #218838; }
            QToolButton:pressed { background-color: #1e7e34; }
            QToolTip {
                background-color: #fffacd;
                color: black;
                border: 1px solid gray;
                padding: 4px;
                border-radius: 3px;
                font-weight: bold;
                font-size: 12px;
            }
        """)
        self.left_panel_toggle_btn.setToolTip("Open Left Panel")
        self.left_panel_toggle_btn.clicked.connect(self.toggle_left_panel)
        top_layout.addWidget(self.left_panel_toggle_btn)

        # ------------------------------------------------------------------
        # Helper: create a ribbon tab button with white popup dropdown
        # ------------------------------------------------------------------
        def create_dropdown_button(text, emoji="", width=None, options=None):
            clean_text = text.replace("\n", "").strip()
            btn = QPushButton(clean_text)
            btn.setFixedHeight(28)
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            btn.setStyleSheet(tab_btn_style)

            dropdown = QWidget()
            dropdown.setWindowFlags(Qt.Popup)
            dropdown_layout = QVBoxLayout(dropdown)
            dropdown_layout.setContentsMargins(4, 4, 4, 4)
            dropdown_layout.setSpacing(2)
            dropdown.setStyleSheet("QWidget { background-color: white; border: 1px solid #ced4da; }")

            if options is None:
                options = ["New", "Existing"]

            option_buttons = []
            for opt in options:
                opt_btn = QPushButton(opt)
                opt_btn.setFixedHeight(40)
                opt_btn.setFixedWidth(120)
                opt_btn.setCheckable(True)
                opt_btn.setStyleSheet("""
                    QPushButton {
                        text-align: left;
                        padding-left: 10px;
                        background-color: white;
                        border: none;
                        font-size: 13px;
                        color: #212529;
                    }
                    QPushButton:hover {
                        background-color: #f8f9fa;
                    }
                    QPushButton:checked {
                        background-color: #e8eaf6;
                        color: #1a237e;
                        font-weight: bold;
                    }
                """)

                def _update_btn_text(checked, b=opt_btn, o=opt):
                    if checked:
                        b.setText(f"✓   {o}")
                    else:
                        b.setText(f"      {o}")

                opt_btn.toggled.connect(_update_btn_text)
                _update_btn_text(False, opt_btn, opt)

                dropdown_layout.addWidget(opt_btn)
                opt_btn.clicked.connect(lambda checked=False, b=btn, o=opt: self.on_dropdown_choice(b, o))
                option_buttons.append(opt_btn)

            from PyQt5.QtWidgets import QButtonGroup
            btn_group = QButtonGroup(dropdown)
            btn_group.setExclusive(True)
            for opt_btn in option_buttons:
                btn_group.addButton(opt_btn)

            btn.setProperty("dropdown", dropdown)

            def _on_dropdown_hide(event):
                btn.setChecked(False)
            dropdown.hideEvent = _on_dropdown_hide

            def toggle():
                if dropdown.isVisible():
                    dropdown.hide()
                    btn.setChecked(False)
                else:
                    for attr in ['mode_button', 'worksheet_button', 'design_button', 'construction_button', 'measurement_button', 'setting_button', 'menu_bar_button', 'buddy_button']:
                        other = getattr(self, attr, None)
                        if other and other is not btn:
                            other.setChecked(False)
                            dropdown_prop = other.property("dropdown")
                            if dropdown_prop and dropdown_prop.isVisible():
                                dropdown_prop.hide()

                    pos = btn.mapToGlobal(QPoint(0, btn.height()))
                    dropdown.move(pos)
                    dropdown.show()
                    dropdown.raise_()
                    btn.setChecked(True)

            btn.clicked.connect(toggle)
            dropdown.installEventFilter(self)

            return tuple([btn, dropdown] + option_buttons)
        # ===== VEDANT CHANGE bridge_ui_titlebar_and_ribbon END | 25-11-2026 10:42 =====
        

        # ===== VEDANT CHANGE bridge_ui_ribbon_menu_mode START | 25-11-2026 10:42 style Menu and Mode buttons for dark ribbon =====
        self.menu_bar_button = QPushButton("☰ Menu")
        self.menu_bar_button.setFixedHeight(28)
        self.menu_bar_button.setCheckable(True)
        self.menu_bar_button.setCursor(Qt.PointingHandCursor)
        self.menu_bar_button.setStyleSheet(tab_btn_style)
        # ===== VEDANT CHANGE bridge_ui_ribbon_menu_mode END | 25-11-2026 10:42 =====

        self.menu_bar_dropdown = QWidget()
        self.menu_bar_dropdown.setWindowFlags(Qt.Popup)
        self.menu_bar_dropdown.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
                border: 1px solid #c0c0c0;
                border-radius: 4px;
            }
            QPushButton {
                background-color: #f8f9fa;
                border: 1px solid #ced4da;
                border-radius: 4px;
                padding: 6px 10px;
                font-weight: 500;
                color: #212529;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #e2e6ea;
            }
        """)
        menu_bar_dropdown = self.menu_bar_dropdown
        menu_bar_dd_layout = QVBoxLayout(self.menu_bar_dropdown)
        menu_bar_dd_layout.setContentsMargins(4, 4, 4, 4)
        menu_bar_dd_layout.setSpacing(2)

        self.edit_button = QPushButton("Edit")
        self.edit_button.setFixedHeight(40)
        self.edit_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.edit_button)

        self.clear_button = QPushButton("Clear")
        self.clear_button.setFixedHeight(40)
        self.clear_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.clear_button)
        self.clear_button.clicked.connect(self.open_clear_layers_dialog)    
        
        self.copy_button = QPushButton("Copy")
        self.copy_button.setFixedHeight(40)
        self.copy_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.copy_button)
        self.copy_button.clicked.connect(self.open_copy_dialog)

        self.paste_button = QPushButton("Paste")
        self.paste_button.setFixedHeight(40)
        self.paste_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.paste_button)
        self.paste_button.clicked.connect(self.open_paste_dialog)

        self.save_file_button = QPushButton("Save")
        self.save_file_button.setFixedHeight(40)
        self.save_file_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.save_file_button)

        self.save_worksheet_button = QPushButton("Save As")
        self.save_worksheet_button.setFixedHeight(40)
        self.save_worksheet_button.setFixedWidth(120)
        menu_bar_dd_layout.addWidget(self.save_worksheet_button)
        self.save_worksheet_button.clicked.connect(self.save_as_worksheet)

        self.tunnel_excavation_button = QPushButton("Tunnel Excavation ▶")
        self.tunnel_excavation_button.setFixedHeight(40)
        self.tunnel_excavation_button.setFixedWidth(120)
        self.tunnel_excavation_button.setCheckable(True)
        self.tunnel_excavation_button.setVisible(False)
        menu_bar_dd_layout.addWidget(self.tunnel_excavation_button)

        # Sub-dropdown: Tunnel Excavation Options
        self.tunnel_sub_dropdown = QWidget()
        self.tunnel_sub_dropdown.setWindowFlags(Qt.Popup)
        tunnel_sub_layout = QVBoxLayout(self.tunnel_sub_dropdown)
        tunnel_sub_layout.setContentsMargins(4, 4, 4, 4)
        tunnel_sub_layout.setSpacing(2)

        self.tunnel_mark_points_btn = QPushButton("Mark Points")
        self.tunnel_cut_btn = QPushButton("Cut")
        self.tunnel_start_end_btn = QPushButton("Tunnel Start/ End")
        self.tunnel_view_hide_road_btn = QPushButton("View/ Hide Road")
        self.tunnel_view_hide_btn = QPushButton("View/ Hide Tunnel")

        for tbtn in [self.tunnel_mark_points_btn, self.tunnel_cut_btn, self.tunnel_start_end_btn, self.tunnel_view_hide_road_btn, self.tunnel_view_hide_btn]:
            tbtn.setFixedHeight(40)
            tbtn.setFixedWidth(140)
            tunnel_sub_layout.addWidget(tbtn)

        def toggle_tunnel_sub():
            if self.tunnel_excavation_button.isChecked():
                pos = self.tunnel_excavation_button.mapToGlobal(QPoint(self.tunnel_excavation_button.width(), 0))
                self.tunnel_sub_dropdown.move(pos)
                self.tunnel_sub_dropdown.show()
            else:
                self.tunnel_sub_dropdown.hide()

        self.tunnel_excavation_button.clicked.connect(toggle_tunnel_sub)

        self.expanding_road_button = QPushButton("Expanding Road")
        self.expanding_road_button.setFixedHeight(40)   
        self.expanding_road_button.setFixedWidth(120)
        self.expanding_road_button.clicked.connect(self.open_expanding_road_dialog)
        menu_bar_dd_layout.addWidget(self.expanding_road_button)

        # Excavation Button (Moved here as requested by USER)
        self.excavation_btn = QPushButton("⛏ Excavation")
        self.excavation_btn.setFixedHeight(40)
        self.excavation_btn.setFixedWidth(120)
        self.excavation_btn.setCursor(Qt.PointingHandCursor)
        self.excavation_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #0069d9;
            }
        """)
        if hasattr(self, 'handle_excavation_clicked'):
            self.excavation_btn.clicked.connect(self.handle_excavation_clicked)
        menu_bar_dd_layout.addWidget(self.excavation_btn)

        # ===== VEDANT CHANGE digging_define_line_option START | 24-11-2026 11:35 trigger digging options menu from menu bar =====
        self.digging_menu_btn = QPushButton("⛏ Digging")
        self.digging_menu_btn.setFixedHeight(40)
        self.digging_menu_btn.setFixedWidth(120)
        self.digging_menu_btn.setCursor(Qt.PointingHandCursor)
        self.digging_menu_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:disabled {
                background-color: #d6d8db;
                color: #6c757d;
            }
        """)
        menu_bar_dd_layout.addWidget(self.digging_menu_btn)

        def on_digging_btn_clicked():
            if hasattr(self, 'show_digging_options_menu'):
                self.show_digging_options_menu()
            elif hasattr(self, 'start_digging_polygon_mode'):
                menu_bar_dropdown.hide()
                self.menu_bar_button.setChecked(False)
                self.start_digging_polygon_mode()

        self.digging_menu_btn.clicked.connect(on_digging_btn_clicked)
        # ===== VEDANT CHANGE digging_define_line_option END | 24-11-2026 11:35 =====

        # ===== VEDANT CHANGE simulation_button_in_menu_bar START | 17-10-2026 =====
        # Simulation Button added inside Menu dropdown
        self.simulation_button = QPushButton("⚡ Simulation")
        self.simulation_button.setFixedHeight(40)
        self.simulation_button.setFixedWidth(120)
        self.simulation_button.setCursor(Qt.PointingHandCursor)
        self.simulation_button.setStyleSheet("""
            QPushButton {
                background-color: #ff9800;
                color: white;
                font-weight: bold;
                border: none;
                border-radius: 4px;
            }
            QPushButton:hover {
                background-color: #f57c00;
            }
        """)
        menu_bar_dd_layout.addWidget(self.simulation_button)

        def on_sim_btn_clicked():
            menu_bar_dropdown.hide()
            self.menu_bar_button.setChecked(False)
            if hasattr(self, 'toggle_simulation_panel'):
                self.toggle_simulation_panel()

        self.simulation_button.clicked.connect(on_sim_btn_clicked)
        # ===== VEDANT CHANGE simulation_button_in_menu_bar END | 17-10-2026 =====

        # ===== VEDANT CHANGE plan_2d_menu_option START | 22-10-2026 =====
        # 2D Plan button added inside Menu dropdown
        self.plan_2d_button = QPushButton("📐 2D Plan")
        self.plan_2d_button.setFixedHeight(40)
        self.plan_2d_button.setFixedWidth(120)
        self.plan_2d_button.setCursor(Qt.PointingHandCursor)
        self.plan_2d_button.setStyleSheet("""
            QPushButton {
                background-color: #f8f9fa;
                border: 1px solid #ced4da;
                border-radius: 4px;
                padding: 6px 10px;
                font-weight: 500;
                color: #212529;
                text-align: left;
            }
            QPushButton:hover {
                background-color: #e2e6ea;
            }
        """)
        menu_bar_dd_layout.addWidget(self.plan_2d_button)

        def on_plan_2d_clicked():
            menu_bar_dropdown.hide()
            self.menu_bar_button.setChecked(False)
            if hasattr(self, 'open_2d_plan_dialog'):
                self.open_2d_plan_dialog()

        self.plan_2d_button.clicked.connect(on_plan_2d_clicked)
        # ===== VEDANT CHANGE plan_2d_menu_option END | 22-10-2026 =====

        # ===== VEDANT CHANGE bridge_barricades_and_machinery_menu START | 25-11-2026 16:16 add Site Machinery and Safety Barricades buttons to Menu dropdown =====
        self.machinery_button = QPushButton("🚜 Site Machinery")
        self.machinery_button.setStyleSheet(self.plan_2d_button.styleSheet())
        menu_bar_dd_layout.addWidget(self.machinery_button)

        def on_machinery_clicked():
            menu_bar_dropdown.hide()
            self.menu_bar_button.setChecked(False)
            if hasattr(self, 'toggle_site_machinery_mode'):
                self.toggle_site_machinery_mode()

        self.machinery_button.clicked.connect(on_machinery_clicked)

        self.safety_barricades_button = QPushButton("🚧 Safety Barricades")
        self.safety_barricades_button.setStyleSheet(self.plan_2d_button.styleSheet())
        menu_bar_dd_layout.addWidget(self.safety_barricades_button)

        def on_safety_barricades_clicked():
            menu_bar_dropdown.hide()
            self.menu_bar_button.setChecked(False)
            if hasattr(self, 'open_safety_barricades_dialog'):
                self.open_safety_barricades_dialog()

        self.safety_barricades_button.clicked.connect(on_safety_barricades_clicked)
        # ===== VEDANT CHANGE bridge_barricades_and_machinery_menu END | 25-11-2026 16:16 =====

        # ===== VEDANT CHANGE menu_button_open_properly START | 17-10-2026 =====
        # Ensure Menu bar dropdown opens reliably on click and closes safely without getting stuck
        self.menu_bar_button.setProperty("dropdown", self.menu_bar_dropdown)

        def toggle_menu_bar():
            if self.menu_bar_button.isChecked():
                # Safely close other main dropdowns
                for other in [getattr(self, 'worksheet_button', None),
                              getattr(self, 'design_button', None),
                              getattr(self, 'construction_button', None),
                              getattr(self, 'setting_button', None),
                              getattr(self, 'buddy_button', None),
                              getattr(self, 'measurement_button', None)]:
                    try:
                        if other and other is not self.menu_bar_button and other.isChecked():
                            other.setChecked(False)
                            dd = other.property("dropdown")
                            if dd:
                                dd.hide()
                    except Exception:
                        pass

                self.menu_bar_dropdown.adjustSize()
                pos = self.menu_bar_button.mapToGlobal(QPoint(0, self.menu_bar_button.height()))
                self.menu_bar_dropdown.move(pos)
                self.menu_bar_dropdown.show()
                self.menu_bar_dropdown.raise_()
                self.menu_bar_dropdown.activateWindow()
            else:
                self.menu_bar_dropdown.hide()
                if hasattr(self, 'tunnel_excavation_button'):
                    self.tunnel_excavation_button.setChecked(False)
                if hasattr(self, 'tunnel_sub_dropdown'):
                    self.tunnel_sub_dropdown.hide()

        self.menu_bar_button.clicked.connect(toggle_menu_bar)
        self.menu_bar_dropdown.installEventFilter(self)
        # ===== VEDANT CHANGE menu_button_open_properly END | 17-10-2026 =====

        top_layout.addWidget(self.menu_bar_button)

        # ===== VEDANT CHANGE bridge_ui_ribbon_tabs START | 25-11-2026 10:42 restyle Mode, Worksheet, Design, Construction, Measurement, Assets, Settings tabs =====
        (self.mode_button, dropdown0,
        self.design_mode_button,
        self.measurement_mode_button,
        self.comparison_mode_button,
        self.simulation_mode_button) = create_dropdown_button(
            "Mode", options=["Design", "Measurement", "Comparison", "Simulation"]
        )
        self.mode_actions = {
            "Design": self.design_mode_button,
            "Measurement": self.measurement_mode_button,
            "Comparison": self.comparison_mode_button,
            "Simulation": self.simulation_mode_button,
        }
        self.design_mode_button.setChecked(True)
        top_layout.addWidget(self.mode_button)

        (self.worksheet_button, dropdown1,
        self.new_worksheet_button, self.existing_worksheet_button) = create_dropdown_button("Worksheet")
        top_layout.addWidget(self.worksheet_button)

        (self.design_button, dropdown2,
        self.new_design_button, self.existing_design_button) = create_dropdown_button("Design")
        top_layout.addWidget(self.design_button)

        (self.construction_button, dropdown3,
        self.new_construction_button, self.existing_construction_button) = create_dropdown_button("Construction")
        top_layout.addWidget(self.construction_button)

        self.measurement_button = QPushButton("Measurement")
        self.measurement_button.setFixedHeight(28)
        self.measurement_button.setStyleSheet(tab_btn_style)
        self.measurement_button.setCursor(Qt.PointingHandCursor)

        def toggle_measurement_panel():
            panel = getattr(self, 'main_measurement_section', None)
            if panel and panel.isVisible():
                panel.setVisible(False)
            else:
                self.set_mode("Measurement")

        self.measurement_button.clicked.connect(toggle_measurement_panel)
        top_layout.addWidget(self.measurement_button)

        self.layers_button = QPushButton("Create Merger")
        self.layers_button.setStyleSheet(tab_btn_style)
        self.layers_button.setFixedHeight(28)
        self.layers_button.setCursor(Qt.PointingHandCursor)
        top_layout.addWidget(self.layers_button)

        self.feedback_button = QPushButton("Feedback")
        self.feedback_button.setStyleSheet(tab_btn_style)
        self.feedback_button.setFixedHeight(28)
        self.feedback_button.setCursor(Qt.PointingHandCursor)
        top_layout.addWidget(self.feedback_button)

        self.buy_files_button = QPushButton("Buy 3D Files")
        self.buy_files_button.setStyleSheet(tab_btn_style)
        self.buy_files_button.setFixedHeight(28)
        self.buy_files_button.setCursor(Qt.PointingHandCursor)
        top_layout.addWidget(self.buy_files_button)

        self.assets_button = QPushButton("Assets")
        self.assets_button.setStyleSheet(tab_btn_style)
        self.assets_button.setFixedHeight(28)
        self.assets_button.setCursor(Qt.PointingHandCursor)
        top_layout.addWidget(self.assets_button)

        self.setting_button = QPushButton("⚙ Settings")
        self.setting_button.setStyleSheet(tab_btn_style)
        self.setting_button.setFixedHeight(28)
        self.setting_button.setCheckable(True)
        self.setting_button.setCursor(Qt.PointingHandCursor)
        # ===== VEDANT CHANGE bridge_ui_ribbon_tabs END | 25-11-2026 10:42 =====

        # Main Settings Dropdown
        settings_dropdown = QWidget()
        settings_dropdown.setWindowFlags(Qt.Popup)
        settings_layout = QVBoxLayout(settings_dropdown)
        settings_layout.setContentsMargins(4, 4, 4, 4)
        settings_layout.setSpacing(2)

        self.general_setting_btn = QPushButton("General Setting")
        self.camera_setting_btn = QPushButton("Camera Setting ▶")
        self.simulation_setting_btn = QPushButton("Simulation Setting")

        for btn in [self.general_setting_btn, self.camera_setting_btn, self.simulation_setting_btn]:
            btn.setFixedHeight(40)
            btn.setFixedWidth(160)
            settings_layout.addWidget(btn)

        # Upload Design button inside Settings dropdown (blue styled)
        self.upload_design_btn = QPushButton("⬆ Upload Design")
        self.upload_design_btn.setFixedHeight(40)
        self.upload_design_btn.setFixedWidth(160)
        self.upload_design_btn.setStyleSheet("""
            QPushButton {
                background-color: #007bff;
                color: white;
                border: none;
                border-radius: 4px;
                font-weight: bold;
                font-size: 13px;
            }
            QPushButton:hover {
                background-color: #0056b3;
            }
            QPushButton:pressed {
                background-color: #004085;
            }
        """)
        settings_layout.addWidget(self.upload_design_btn)

        # Sub-dropdown: Camera Settings (Angle, Zoom, View)
        camera_sub_dropdown = QWidget()
        camera_sub_dropdown.setWindowFlags(Qt.Popup)
        camera_sub_layout = QVBoxLayout(camera_sub_dropdown)
        camera_sub_layout.setContentsMargins(4, 4, 4, 4)
        camera_sub_layout.setSpacing(2)

        self.angle_btn = QPushButton("Angle")
        self.zoom_btn = QPushButton("Zoom")
        self.view_btn = QPushButton("View ▶")

        for btn in [self.angle_btn, self.zoom_btn, self.view_btn]:
            btn.setFixedHeight(40)
            btn.setFixedWidth(140)
            camera_sub_layout.addWidget(btn)

        # Sub-sub-dropdown: View Options (Top, Left, Right)
        view_sub_dropdown = QWidget()
        view_sub_dropdown.setWindowFlags(Qt.Popup)
        view_sub_layout = QVBoxLayout(view_sub_dropdown)
        view_sub_layout.setContentsMargins(4, 4, 4, 4)
        view_sub_layout.setSpacing(2)

        self.top_view_btn = QPushButton("Top View")
        self.left_side_btn = QPushButton("Left Side")
        self.right_side_btn = QPushButton("Right Side")

        self.top_view_btn.clicked.connect(self.on_view_top_clicked)
        self.left_side_btn.clicked.connect(self.on_view_left_clicked)
        self.right_side_btn.clicked.connect(self.on_view_right_clicked)

        for vbtn in [self.top_view_btn, self.left_side_btn, self.right_side_btn]:
            vbtn.setFixedHeight(40)
            vbtn.setFixedWidth(120)
            view_sub_layout.addWidget(vbtn)

        # Toggle View sub-dropdown (Top/Left/Right)
        def toggle_view_sub():
            if self.view_btn.isChecked():
                pos = self.view_btn.mapToGlobal(QPoint(self.view_btn.width(), 0))
                view_sub_dropdown.move(pos)
                view_sub_dropdown.show()
            else:
                view_sub_dropdown.hide()

        self.view_btn.setCheckable(True)
        self.view_btn.clicked.connect(toggle_view_sub)

        # Toggle Camera sub-dropdown (Angle, Zoom, View)
        def toggle_camera_sub():
            if self.camera_setting_btn.isChecked():
                pos = self.camera_setting_btn.mapToGlobal(QPoint(self.camera_setting_btn.width(), 0))
                camera_sub_dropdown.move(pos)
                camera_sub_dropdown.show()
                # Uncheck View to prevent overlap
                self.view_btn.setChecked(False)
                view_sub_dropdown.hide()
            else:
                camera_sub_dropdown.hide()
                view_sub_dropdown.hide()
                self.view_btn.setChecked(False)

        self.camera_setting_btn.setCheckable(True)
        self.camera_setting_btn.clicked.connect(toggle_camera_sub)

        # Main Settings toggle
        def toggle_settings():
            if self.setting_button.isChecked():
                # Close other main dropdowns
                for other in [self.worksheet_button, self.design_button,
                              self.construction_button, self.menu_bar_button,
                              self.buddy_button]:
                    if other.isChecked():
                        other.setChecked(False)
                        if other.property("dropdown"):
                            other.property("dropdown").hide()
                pos = self.setting_button.mapToGlobal(QPoint(0, self.setting_button.height()))
                settings_dropdown.move(pos)
                settings_dropdown.show()
                self.setting_button.setProperty("dropdown", settings_dropdown)
            else:
                settings_dropdown.hide()
                camera_sub_dropdown.hide()
                view_sub_dropdown.hide()
                self.camera_setting_btn.setChecked(False)
                self.view_btn.setChecked(False)

        self.setting_button.clicked.connect(toggle_settings)
        settings_dropdown.installEventFilter(self)

        top_layout.addWidget(self.setting_button)

        # ===== VEDANT CHANGE bridge_ui_ribbon_buddy_and_right_end START | 25-11-2026 10:42 restyle Buddy, Digging buttons, and right Menu button in dark ribbon =====
        self.buddy_button = QPushButton("Buddy")
        self.buddy_button.setStyleSheet(tab_btn_style)
        self.buddy_button.setFixedHeight(28)
        self.buddy_button.setCheckable(True)
        self.buddy_button.setCursor(Qt.PointingHandCursor)
        # ===== VEDANT CHANGE bridge_ui_ribbon_buddy_and_right_end END | 25-11-2026 10:42 =====

        buddy_bar_dropdown = QWidget()
        buddy_bar_dropdown.setWindowFlags(Qt.Popup)
        buddy_bar_dd_layout = QVBoxLayout(buddy_bar_dropdown)
        buddy_bar_dd_layout.setContentsMargins(4, 4, 4, 4)
        buddy_bar_dd_layout.setSpacing(2)

        self.make_buddy_button = QPushButton("Make Buddy")
        self.make_buddy_button.setFixedHeight(40)
        self.make_buddy_button.setFixedWidth(150)
        buddy_bar_dd_layout.addWidget(self.make_buddy_button)

        self.show_buddy_button = QPushButton("My Buddies")
        self.show_buddy_button.setFixedHeight(40)
        self.show_buddy_button.setFixedWidth(150)
        buddy_bar_dd_layout.addWidget(self.show_buddy_button)

        self.share_data_button = QPushButton("Share with My Buddies")
        self.share_data_button.setFixedHeight(40)
        self.share_data_button.setFixedWidth(150)

        buddy_bar_dd_layout.addWidget(self.share_data_button)

        def toggle_buddy_bar():
            if self.buddy_button.isChecked():
                # Close other dropdowns
                for other in [self.worksheet_button, self.design_button,
                              self.construction_button, self.setting_button,
                                self.menu_bar_button]:
                    if other.isChecked():
                        other.setChecked(False)
                        other.property("dropdown").hide()
                pos = self.buddy_button.mapToGlobal(QPoint(0, self.buddy_button.height()))
                buddy_bar_dropdown.move(pos)
                buddy_bar_dropdown.show()
                self.buddy_button.setProperty("dropdown", buddy_bar_dropdown)
            else:
                buddy_bar_dropdown.hide()

        self.buddy_button.clicked.connect(toggle_buddy_bar)
        buddy_bar_dropdown.installEventFilter(self)

        top_layout.addWidget(self.buddy_button)

        # ===== VEDANT CHANGE bridge_ui_ribbon_end_controls START | 25-11-2026 10:42 compact digging buttons and Bridge-style right Menu button =====
        # ===== VEDANT CHANGE digging_buttons_to_top_menu START | 24-11-2026 10:20 move undo and stop digging buttons to top menu =====
        self.digging_undo_btn = QPushButton("↩ Undo")
        self.digging_undo_btn.setObjectName("DiggingUndoButton")
        self.digging_undo_btn.setFixedHeight(26)
        self.digging_undo_btn.setCursor(Qt.PointingHandCursor)
        self.digging_undo_btn.setStyleSheet("""
            QPushButton#DiggingUndoButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #f39c12, stop:1 #d68910);
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 2px 10px;
            }
            QPushButton#DiggingUndoButton:hover {
                background: #f5b041;
            }
            QPushButton#DiggingUndoButton:pressed {
                background: #b9770e;
            }
        """)
        self.digging_undo_btn.setVisible(False)
        top_layout.addWidget(self.digging_undo_btn)

        self.digging_stop_btn = QPushButton("⏹ Stop Digging")
        self.digging_stop_btn.setObjectName("DiggingStopButton")
        self.digging_stop_btn.setFixedHeight(26)
        self.digging_stop_btn.setCursor(Qt.PointingHandCursor)
        self.digging_stop_btn.setStyleSheet("""
            QPushButton#DiggingStopButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #e74c3c, stop:1 #c0392b);
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 2px 10px;
            }
            QPushButton#DiggingStopButton:hover {
                background: #ff6b6b;
            }
            QPushButton#DiggingStopButton:pressed {
                background: #962d22;
            }
        """)
        self.digging_stop_btn.setVisible(False)
        top_layout.addWidget(self.digging_stop_btn)
        # ===== VEDANT CHANGE digging_cancel_cross_btn START | 26-11-2026 12:47 add cross button to cancel digging =====
        self.digging_cancel_btn = QPushButton("✖")
        self.digging_cancel_btn.setObjectName("DiggingCancelButton")
        self.digging_cancel_btn.setFixedSize(26, 26)
        self.digging_cancel_btn.setToolTip("Cancel Digging")
        self.digging_cancel_btn.setCursor(Qt.PointingHandCursor)
        self.digging_cancel_btn.setStyleSheet("""
            QPushButton#DiggingCancelButton {
                background-color: #64748b;
                color: white;
                font-size: 13px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 0px;
            }
            QPushButton#DiggingCancelButton:hover {
                background-color: #dc2626;
            }
            QPushButton#DiggingCancelButton:pressed {
                background-color: #991b1b;
            }
        """)
        self.digging_cancel_btn.setVisible(False)
        top_layout.addWidget(self.digging_cancel_btn)
        # ===== VEDANT CHANGE digging_cancel_cross_btn END | 26-11-2026 12:47 =====
        # ===== VEDANT CHANGE digging_buttons_to_top_menu END | 24-11-2026 10:20 =====

        # VEDANT CHANGE pipeline_line_draw_buttons START | 30-11-2026 10:20 add undo, stop, cancel buttons for pipeline line drawing
        self.pipeline_undo_btn = QPushButton("↩ Undo")
        self.pipeline_undo_btn.setObjectName("PipelineUndoButton")
        self.pipeline_undo_btn.setFixedHeight(26)
        self.pipeline_undo_btn.setCursor(Qt.PointingHandCursor)
        self.pipeline_undo_btn.setStyleSheet("""
            QPushButton#PipelineUndoButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #f39c12, stop:1 #d68910);
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 2px 10px;
            }
            QPushButton#PipelineUndoButton:hover {
                background: #f5b041;
            }
            QPushButton#PipelineUndoButton:pressed {
                background: #b9770e;
            }
        """)
        self.pipeline_undo_btn.setVisible(False)
        top_layout.addWidget(self.pipeline_undo_btn)

        self.pipeline_stop_btn = QPushButton("⏹ Stop Pipeline")
        self.pipeline_stop_btn.setObjectName("PipelineStopButton")
        self.pipeline_stop_btn.setFixedHeight(26)
        self.pipeline_stop_btn.setCursor(Qt.PointingHandCursor)
        self.pipeline_stop_btn.setStyleSheet("""
            QPushButton#PipelineStopButton {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #0ea5e9, stop:1 #0369a1);
                color: white;
                font-size: 12px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 2px 10px;
            }
            QPushButton#PipelineStopButton:hover {
                background: #38bdf8;
            }
            QPushButton#PipelineStopButton:pressed {
                background: #075985;
            }
        """)
        self.pipeline_stop_btn.setVisible(False)
        top_layout.addWidget(self.pipeline_stop_btn)

        self.pipeline_cancel_btn = QPushButton("✖")
        self.pipeline_cancel_btn.setObjectName("PipelineCancelButton")
        self.pipeline_cancel_btn.setFixedSize(26, 26)
        self.pipeline_cancel_btn.setToolTip("Cancel Pipeline")
        self.pipeline_cancel_btn.setCursor(Qt.PointingHandCursor)
        self.pipeline_cancel_btn.setStyleSheet("""
            QPushButton#PipelineCancelButton {
                background-color: #64748b;
                color: white;
                font-size: 13px;
                font-weight: bold;
                border: 1px solid #ffffff;
                border-radius: 4px;
                padding: 0px;
            }
            QPushButton#PipelineCancelButton:hover {
                background-color: #dc2626;
            }
            QPushButton#PipelineCancelButton:pressed {
                background-color: #991b1b;
            }
        """)
        self.pipeline_cancel_btn.setVisible(False)
        top_layout.addWidget(self.pipeline_cancel_btn)
        # // VEDANT CHANGE pipeline_line_draw_buttons END | 30-11-2026 10:20

        top_layout.addStretch()

        self.menu_button = QToolButton(top_section)
        self.menu_button.setFixedSize(36, 24)
        self.menu_button.setText("🡸")
        self.menu_button.setCursor(Qt.PointingHandCursor)
        self.menu_button.setStyleSheet("""
        QToolButton {
            background-color: #28a745;
            border: none;
            border-radius: 3px;
            color: white;
            font-weight: bold;
            font-size: 14px;
        }
        QToolButton:hover { background-color: #218838; }
        QToolButton:pressed { background-color: #1e7e34; }
        QToolTip {
            background-color: #fffacd;
            color: black;
            border: 1px solid gray;
            padding: 4px;
            border-radius: 3px;
            font-weight: bold;
            font-size: 12px;
        }
        """)
        self.menu_button.setToolTip("Open Assets Menu")
        top_layout.addWidget(self.menu_button)

        main_layout.addWidget(top_section)
        self.top_section = top_section
        QApplication.processEvents()
        # ===== VEDANT CHANGE bridge_ui_ribbon_end_controls END | 25-11-2026 10:42 =====
        
        # -----------------------------------------------------------------
        # BODY AREA: body_widget is the independent parent of BOTH
        # left_section AND content_widget. This makes left_section a SIBLING
        # of the VTK/middle area — NOT nested inside it.
        # -----------------------------------------------------------------
        self.body_widget = QWidget()
        self.body_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        body_layout = QHBoxLayout(self.body_widget)
        body_layout.setContentsMargins(0, 0, 0, 0)
        body_layout.setSpacing(0)

        # content_widget holds ONLY the right/middle VTK area + measurement section
        self.content_widget = QWidget()
        self.content_widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.content_widget.setMinimumWidth(400)
        content_layout = QHBoxLayout(self.content_widget)
        content_layout.setContentsMargins(0, 0, 0, 0)
        content_layout.setSpacing(2)

        # --------------------------------
        # LEFT SECTION – Settings
        # ------------------------------------------------------------------
        # ===== VEDANT CHANGE bridge_ui_left_overlay_panel START | 25-11-2026 10:44 style left panel with Bridge green theme =====
        left_section = QFrame()
        self.left_section = left_section
        left_section.setObjectName("LeftSection")
        left_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        left_section.setStyleSheet("""
            #LeftSection {
                border: none;
                background-color: #E8F5E9;
                margin: 0px;
            }
        """)
        left_section.setMinimumWidth(0)
        left_section.setMaximumWidth(420)
        self.left_layout = QVBoxLayout(left_section)
        self.left_layout.setContentsMargins(8, 8, 8, 8)
        self.left_layout.setSpacing(8)
        # ===== VEDANT CHANGE bridge_ui_left_overlay_panel END | 25-11-2026 10:44 =====

        # ------------------------------------------------------------------
        # NEW: Mode Banner (Measurement / Design) - TOP MOST in left panel
        # ------------------------------------------------------------------
        # ===== VEDANT CHANGE bridge_ui_mode_banner_pill START | 25-11-2026 11:36 style mode_banner as Bridge green pill =====
        self.mode_banner = QLabel("No Mode Active")
        self.mode_banner.setAlignment(Qt.AlignCenter)
        self.mode_banner.setStyleSheet("""
            QLabel {
                border: 1.5px solid #4CAF50;
                border-radius: 8px;
                background-color: #F1F8E9;
                color: #000000;
                font-weight: bold;
                font-size: 11px;
                padding: 4px;
            }
        """)
        self.mode_banner.setVisible(False)  # Hidden until worksheet is loaded
        self.left_layout.addWidget(self.mode_banner)
        # ===== VEDANT CHANGE bridge_ui_mode_banner_pill END | 25-11-2026 11:36 =====

        # ---------------------------------------------------------------------------
        # Merger Layers Section
        # ---------------------------------------------------------------------------
        merger_frame = QFrame()
        merger_frame.setFrameStyle(QFrame.Box | QFrame.Raised)
        merger_frame.setStyleSheet("""
            QFrame { 
                border: 2px solid #42A5F5; 
                border-radius: 10px; 
                background-color: #E3F2FD; 
                margin: 5px; 
            }
        """)
        merger_layout = QVBoxLayout(merger_frame)
        merger_frame.setVisible(False)                    # change

        merger_title = QLabel("Merger Layers")
        merger_title.setAlignment(Qt.AlignCenter)
        merger_title.setStyleSheet("""
            font-weight: bold; 
            font-size: 13px; 
            padding: 8px; 
            background-color: #E3F2FD; 
            border-radius: 5px;
        """)
        merger_layout.addWidget(merger_title)
        merger_layout.addStretch()
        
        # --------------------------------------------------------------------------- 
        # 3D Layers Section
        # ---------------------------------------------------------------------------
        self.three_D_frame = QFrame()
        self.three_D_frame.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.three_D_frame.setStyleSheet("""
            QFrame { 
                border: 2px solid #42A5F5; 
                border-radius: 10px; 
                background-color: #E3F2FD; 
                margin: 5px;
            }
        """)
        # ===== VEDANT CHANGE stable_ui_preserve_panels START | 18-11-2026 10:53 proper stable width and dynamic sizing for 3D Layers frame =====
        self.three_D_frame.setMinimumWidth(330)
        self.three_D_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # // VEDANT CHANGE stable_ui_preserve_panels END | 18-11-2026 10:53
        three_D_layout = QVBoxLayout(self.three_D_frame)
        self.three_D_frame.setVisible(False)

        three_D_title = QLabel("3D Layers")
        three_D_title.setAlignment(Qt.AlignCenter)
        three_D_title.setStyleSheet("""
            font-weight: bold; 
            font-size: 14px; 
            padding: 8px; 
            background-color: #BBDEFB; 
            border-radius: 6px;
            color: #1565C0;
        """)
        three_D_layout.addWidget(three_D_title)

        # Scroll area for 3D layers
        three_D_scroll = QScrollArea()
        three_D_scroll.setWidgetResizable(True)
        three_D_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        # ===== VEDANT CHANGE stable_ui_preserve_panels START | 18-11-2026 10:53 dynamic height and scroll policy for 3D Layers =====
        three_D_scroll.setMinimumHeight(0)
        three_D_scroll.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # // VEDANT CHANGE stable_ui_preserve_panels END | 18-11-2026 10:53
        # ===== VEDANT CHANGE bridge_ui_3d_scroll_style START | 25-11-2026 11:36 match Bridge 3D Layers white bordered scroll box =====
        three_D_scroll.setStyleSheet("""
            QScrollArea {
                background-color: white;
                border: 1px solid #BBDEFB;
                border-radius: 6px;
            }
            QScrollBar:vertical {
                border: none;
                background: #F1F5F9;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #90CAF9;
                min-height: 25px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #42A5F5;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
        """)
        # ===== VEDANT CHANGE bridge_ui_3d_scroll_style END | 25-11-2026 11:36 =====
        
        three_D_content = QWidget()
        three_D_content.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.three_D_layers_layout = QVBoxLayout(three_D_content)
        self.three_D_layers_layout.setAlignment(Qt.AlignTop)
        self.three_D_layers_layout.setSpacing(6)
        self.three_D_layers_layout.addStretch()  # Push items to top
        
        three_D_scroll.setWidget(three_D_content)
        # ===== VEDANT CHANGE stable_ui_preserve_panels START | 18-11-2026 10:53 save scroll area references for 3D layers =====
        self.three_D_scroll = three_D_scroll
        self.three_D_content = three_D_content
        # // VEDANT CHANGE stable_ui_preserve_panels END | 18-11-2026 10:53
        three_D_layout.addWidget(three_D_scroll)

        # ---------------------------------------------------------------------------
        # Worksheets Section
        # ---------------------------------------------------------------------------
        self.worksheets_frame = QFrame()
        self.worksheets_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.worksheets_frame.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.worksheets_frame.setStyleSheet("""
            QFrame { 
                border: 2px solid #9C27B0; 
                border-radius: 10px; 
                background-color: #F3E5F5; 
                margin: 5px;
            }
        """)
        worksheets_layout = QVBoxLayout(self.worksheets_frame)
        worksheets_layout.setContentsMargins(5, 5, 5, 5)
        worksheets_layout.setSpacing(4)
        self.worksheets_frame.setVisible(False)

        worksheets_title = QLabel("Worksheets")
        worksheets_title.setAlignment(Qt.AlignCenter)
        worksheets_title.setStyleSheet("""
            font-weight: bold; 
            font-size: 14px; 
            padding: 8px; 
            background-color: #E1BEE7; 
            border-radius: 6px;
            color: #6A1B9A;
            border: none;
        """)
        worksheets_layout.addWidget(worksheets_title)

        self.add_worksheet_btn = QPushButton("+ Add")
        self.add_worksheet_btn.setStyleSheet("""
            QPushButton {
                background-color: white; 
                border: 1px solid #9C27B0; 
                border-radius: 5px; 
                padding: 2px 8px;
                color: #6A1B9A;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #F3E5F5; }
        """)
        self.add_worksheet_btn.setCursor(Qt.PointingHandCursor)
        add_button_row = QHBoxLayout()
        add_button_row.addStretch()
        add_button_row.addWidget(self.add_worksheet_btn)
        worksheets_layout.addLayout(add_button_row)

        worksheets_scroll = QScrollArea()
        worksheets_scroll.setWidgetResizable(True)
        worksheets_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        worksheets_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        worksheets_scroll.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        worksheets_scroll.setMinimumHeight(0)
        worksheets_scroll.setStyleSheet("""
            QScrollArea { 
                border: none; 
                background-color: #F3E5F5; 
            }
            QScrollBar:vertical {
                background: #E1BEE7;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #9C27B0;
                min-height: 24px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QWidget#WorksheetsContent { background-color: #F3E5F5; }
            QCheckBox { padding: 2px; font-size: 13px; }
        """)

        worksheets_content = QWidget()
        worksheets_content.setObjectName("WorksheetsContent")
        worksheets_content.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        self.worksheets_inner_layout = QVBoxLayout(worksheets_content)
        self.worksheets_inner_layout.setContentsMargins(5, 5, 5, 5)
        self.worksheets_inner_layout.setSpacing(6)
        self.worksheets_inner_layout.setAlignment(Qt.AlignTop)

        worksheets_scroll.setWidget(worksheets_content)

        # Store reference to scroll area for dynamic height updates
        self.worksheets_scroll = worksheets_scroll
        self.worksheets_content = worksheets_content

        worksheets_layout.addWidget(worksheets_scroll)
        
        # --------------------------------------------------------------------------- 
        # 2D Layers Section
        # ---------------------------------------------------------------------------
        # ===== VEDANT CHANGE bridge_ui_2d_layers_card_style START | 25-11-2026 11:36 match Bridge 2D Layers green card with transparent scroll area =====
        self.two_D_frame = QFrame()
        self.two_D_frame.setObjectName("Layers2DGroup")
        self.two_D_frame.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.two_D_frame.setStyleSheet("""
            #Layers2DGroup { 
                border: 1px solid #4CAF50; 
                border-radius: 6px; 
                background-color: #E8F5E9; 
                margin: 2px;
            }
        """)
        self.two_D_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # ===== VEDANT CHANGE two_d_panel_worksheet_width START | 27-09-2026 =====
        # Keep the 2D Layers box the same visible width as the Worksheets box.
        self.two_D_frame.setMinimumWidth(330)
        # ===== VEDANT CHANGE two_d_panel_worksheet_width END | 27-09-2026 =====
        two_D_layout = QVBoxLayout(self.two_D_frame)
        two_D_layout.setContentsMargins(12, 12, 12, 12)
        two_D_layout.setSpacing(8)
        self.two_D_frame.setVisible(False)

        two_D_title = QLabel("2D Layers")
        two_D_title.setAlignment(Qt.AlignCenter)
        two_D_title.setFixedHeight(36)
        two_D_title.setStyleSheet("""
            QLabel {
                font-weight: bold; 
                font-size: 13px; 
                padding: 0px; 
                background-color: #C8E6C9; 
                border: 1px solid #81C784;
                border-radius: 4px;
                color: #2E7D32;
            }
        """)
        two_D_layout.addWidget(two_D_title)

        # Scroll area for 2D layers
        two_D_scroll = QScrollArea()
        two_D_scroll.setWidgetResizable(True)
        two_D_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        two_D_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        two_D_scroll.setMinimumHeight(0)
        two_D_scroll.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        two_D_scroll.setStyleSheet("""
            QScrollArea { background-color: transparent; border: none; }
            QScrollArea > QWidget > QWidget { background-color: transparent; }
            QScrollBar:vertical {
                background: #C8E6C9;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #66BB6A;
                min-height: 24px;
                border-radius: 5px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
        """)
        
        two_D_content = QWidget()
        two_D_content.setStyleSheet("QWidget { background-color: transparent; border: none; }")
        two_D_content.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Minimum)
        # ===== VEDANT CHANGE bridge_ui_2d_layers_card_style END | 25-11-2026 11:36 =====
        self.two_D_layers_layout = QVBoxLayout(two_D_content)
        self.two_D_layers_layout.setAlignment(Qt.AlignTop)
        self.two_D_layers_layout.setSpacing(6)
        self.two_D_layers_layout.addStretch()
        
        two_D_scroll.setWidget(two_D_content)
        
        # Store references for dynamic height updates
        self.two_D_scroll = two_D_scroll
        self.two_D_content = two_D_content
        
        two_D_layout.addWidget(two_D_scroll)

# ======== Aniket Added on 02-05-2026: for the shows the Report section & hide 2D frame ===

        # ---------------------------------------------------------------------------
        # Report Section
        # ---------------------------------------------------------------------------
        self.report_frame = QFrame()
        self.report_frame.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.report_frame.setStyleSheet("""
            QFrame { 
                border: 2px solid #FF9800; 
                border-radius: 10px; 
                background-color: #FFF3E0; 
                margin: 5px;
            }
        """)
        report_layout = QVBoxLayout(self.report_frame)
        self.report_frame.setVisible(False)

        report_title = QLabel("Report")
        report_title.setAlignment(Qt.AlignCenter)
        report_title.setStyleSheet("""
            font-weight: bold; 
            font-size: 14px; 
            padding: 8px; 
            background-color: #FFE0B2; 
            border-radius: 6px;
            color: #E65100;
        """)
        report_layout.addWidget(report_title)

        # Scroll area for report content
        report_scroll = QScrollArea()
        report_scroll.setWidgetResizable(True)
        report_scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        report_scroll.setStyleSheet("background-color: transparent; border: none;")
        
        report_content = QWidget()
        report_content.setStyleSheet("background-color: transparent;")
        self.report_layout = QVBoxLayout(report_content)
        self.report_layout.setAlignment(Qt.AlignTop)
        self.report_layout.setSpacing(6)
        
        # Placeholder text
        placeholder = QLabel("No reports generated yet.")
        placeholder.setAlignment(Qt.AlignCenter)
        placeholder.setStyleSheet("color: #757575; font-style: italic;")
        self.report_layout.addWidget(placeholder)
        
        self.report_layout.addStretch()
        
        report_scroll.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
        report_scroll.setWidget(report_content)
        report_layout.addWidget(report_scroll)
        
        self.report_frame.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Expanding)
        
        # Insert report frame just below the active worksheet (which is at index 1)
        # Give it a stretch factor of 1 so it expands to fill available space down to the Message button
        self.left_layout.insertWidget(2, self.report_frame, 1)

# ====================================== Aniket added =======================================
        # === ADD BOTH FRAMES TO LEFT PANEL ===
        self.checkboxes = self.add_layers_content()
        self.left_layout.addWidget(self.checkboxes)
        self.left_layout.addWidget(merger_frame)
        self.left_layout.addWidget(self.worksheets_frame)
        self.left_layout.addWidget(self.two_D_frame)
        self.left_layout.addWidget(self.three_D_frame)
        self.checkboxes.setVisible(False)

        # Optional: Add stretch at bottom so layers stay at top
        self.left_layout.addStretch()

        # --------------------------------------------------------------------
        # Point Cloud File Section
        # --------------------------------------------------------------------
        self.pc_file_group = QFrame()
        self.pc_file_group.setStyleSheet("""
            QFrame {
                background-color: white;
                border: 1px solid #333333;
                border-radius: 8px;
                margin: 5px 10px;
            }
        """)
        pc_layout = QVBoxLayout(self.pc_file_group)
        pc_layout.setContentsMargins(15, 15, 15, 15)
        pc_layout.setSpacing(15)

        pc_title = QLabel("Point Cloud File")
        pc_title.setAlignment(Qt.AlignCenter)
        pc_title.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 14px;
                color: #000000;
                border: none;
                background: transparent;
                margin: 0px;
            }
        """)
        pc_layout.addWidget(pc_title)

        file_name_layout = QHBoxLayout()
        file_name_layout.setSpacing(5)
        
        file_name_label = QLabel("File Name:")
        file_name_label.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: #333333;
                border: none;
                background: transparent;
                margin: 0px;
            }
        """)
        
        self.pc_file_display = QLabel("Road Design.ply")
        self.pc_file_display.setStyleSheet("""
            QLabel {
                font-size: 12px;
                color: #333333;
                border: none;
                border-bottom: 1px solid #777777;
                border-radius: 0px;
                background: transparent;
                padding-bottom: 2px;
                margin: 0px;
            }
        """)
        self.pc_file_display.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)

        # Pencil edit icon button – opens the file browser
        _pencil_svg = b'''
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" fill="none" stroke="#555555" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
  <path d="M17 3a2.828 2.828 0 1 1 4 4L7.5 20.5 2 22l1.5-5.5L17 3z"></path>
</svg>'''
        def _make_pencil_icon():
            pix = QPixmap(24, 24)
            pix.fill(Qt.transparent)
            try:
                rdr = QSvgRenderer(QByteArray(_pencil_svg))
                p = QPainter(pix)
                p.setRenderHint(QPainter.Antialiasing)
                rdr.render(p)
                p.end()
            except Exception:
                pass
            return QIcon(pix)

        self.pc_edit_btn = QPushButton("")
        self.pc_edit_btn.setIcon(_make_pencil_icon())
        self.pc_edit_btn.setIconSize(QSize(16, 16))
        self.pc_edit_btn.setFixedSize(26, 26)
        self.pc_edit_btn.setToolTip("Browse & update point cloud file")
        self.pc_edit_btn.setCursor(Qt.PointingHandCursor)
        self.pc_edit_btn.setStyleSheet("""
            QPushButton {
                background-color: transparent;
                border: 1px solid #aaaaaa;
                border-radius: 5px;
                padding: 0px;
                margin: 0px;
            }
            QPushButton:hover {
                background-color: #e8f0fe;
                border-color: #3f51b5;
            }
            QPushButton:pressed {
                background-color: #c5cae9;
            }
        """)
        self.pc_edit_btn.clicked.connect(self.handle_point_cloud_update)

        file_name_layout.addWidget(file_name_label)
        file_name_layout.addWidget(self.pc_file_display)
        file_name_layout.addWidget(self.pc_edit_btn)
        
        pc_layout.addLayout(file_name_layout)
        
        self.left_layout.addWidget(self.pc_file_group)
        self.pc_file_group.setVisible(False)


        # ==================== MESSAGE SECTION (COLLAPSIBLE) ====================
        self.message_button = QPushButton("Message")
        self.message_button.setStyleSheet("""
            QPushButton { 
                background-color: #FF8A65; 
                color: white; 
                border: none; 
                padding: 8px;
                border-radius: 5px; 
                font-weight: bold; 
                font-size: 12px; 
                Margin-left: 5px;   
                Margin-right: 5px;
            }
            QPushButton:hover { background-color: #FFCCBC; }
        """)
        self.message_button.clicked.connect(self.toggle_message_section)
        self.left_layout.addWidget(self.message_button)
        
        self.message_section = QFrame()
        self.message_section.setVisible(False)
        self.message_section.setStyleSheet("""
            QFrame { 
                border: 2px solid #FF5722; 
                border-radius: 8px; 
                background-color: #FFF3E0; 
                margin: 5px 10px; 
            }
        """)
        msg_layout = QVBoxLayout(self.message_section)
        msg_title = QLabel("Terminal Output / Errors")
        msg_title.setStyleSheet("font-weight: bold; color: #D84315; padding: 5px;")
        msg_layout.addWidget(msg_title)
        
        self.message_text = QTextEdit()
        self.message_text.setReadOnly(True)
        self.message_text.setStyleSheet("""
            QTextEdit { 
                background-color: #FFF8E1; 
                border: 1px solid #FF8A65; 
                border-radius: 5px;
                font-family: Consolas, monospace; 
                font-size: 11px; 
                padding: 5px; 
            }
        """)
        self.message_text.setMinimumHeight(150)
        msg_layout.addWidget(self.message_text)
        self.left_layout.addWidget(self.message_section)

        # ===== VEDANT CHANGE bridge_ui_reset_buttons_style START | 25-11-2026 11:36 style Reset and Reset_All buttons to match Bridge left panel =====
        # Reset buttons container
        self.reset_buttons_container = QWidget()
        self.reset_buttons_container.setStyleSheet("background: transparent; border: none;")
        self.reset_buttons_layout = QHBoxLayout(self.reset_buttons_container)
        self.reset_buttons_layout.setContentsMargins(5, 2, 5, 2)
        self.reset_buttons_layout.setSpacing(10)

        _reset_btn_style = """
            QPushButton {
                background-color: #ffffff;
                border: 1px solid #ced4da;
                border-radius: 4px;
                padding: 5px 12px;
                font-size: 12px;
                font-weight: 500;
                color: #212529;
            }
            QPushButton:hover {
                background-color: #f1f3f5;
                border-color: #adb5bd;
            }
            QPushButton:pressed {
                background-color: #e9ecef;
            }
        """
        self.reset_action_button = QPushButton("Reset")
        self.reset_action_button.setStyleSheet(_reset_btn_style)
        self.reset_action_button.setCursor(Qt.PointingHandCursor)
        self.reset_all_button = QPushButton("Reset_All")
        self.reset_all_button.setStyleSheet(_reset_btn_style)
        self.reset_all_button.setCursor(Qt.PointingHandCursor)

        self.reset_buttons_layout.addWidget(self.reset_action_button)
        self.reset_buttons_layout.addWidget(self.reset_all_button)

        self.left_layout.addWidget(self.reset_buttons_container)
        # ===== VEDANT CHANGE bridge_ui_reset_buttons_style END | 25-11-2026 11:36 =====

        # Store left_section reference
        self.left_section = left_section
        left_scroll_area = QScrollArea()
        left_scroll_area.setWidget(left_section)
        left_scroll_area.setWidgetResizable(True)
        left_scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        left_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        left_scroll_area.setStyleSheet("""
            QScrollArea {
                border: 2px solid #4CAF50;
                border-radius: 8px;
                background-color: #E8F5E9;
                margin: 0px;
                padding: 0px;
            }
            QScrollBar:vertical {
                border: none;
                background: #f0f0f0;
                width: 10px;
                margin: 0px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical {
                background: #c0c0c0;
                min-height: 30px;
                border-radius: 5px;
            }
            QScrollBar::handle:vertical:hover {
                background: #a0a0a0;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                border: none;
                background: none;
                height: 0px;
            }
        """)
        self.left_scroll_area = left_scroll_area
        left_scroll_area.setMinimumWidth(0)
        left_scroll_area.setFixedWidth(410)
        # ===== VEDANT CHANGE bridge_ui_left_scroll_overlay END | 25-11-2026 10:44 =====

        # ------------------------------------------------------------------
        # RIGHT SECTION (Visualization + Controls) - NOW SCROLLABLE
        # ------------------------------------------------------------------
        # Create the main container widget
        self.right_section = QWidget()
        right_layout = QVBoxLayout(self.right_section)
        # ===== VEDANT CHANGE side_scrollbar_save_button START | 06-10-2026 =====
        # Add bottom margin so Save button has full clearance when scrolling down
        right_layout.setContentsMargins(0, 0, 0, 30)
        # ===== VEDANT CHANGE screen_proper_fit_and_asset_load END | 06-10-2026 =====
        right_layout.setSpacing(2)  # Small spacing between sections
        self.right_section.setStyleSheet("""
            QWidget {
                background-color: #ffffff;
            }
            QFrame { 
                margin: 3px;
            }
        """)

        # Create a scroll area for the right section
        scroll_area = QScrollArea()
        scroll_area.setWidget(self.right_section)
        scroll_area.setWidgetResizable(True)
        scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        # ===== VEDANT CHANGE screen_proper_fit_and_asset_load START | 06-10-2026 =====
        # Responsive scroll area styling
        scroll_area.setStyleSheet("""
            QScrollArea {
                border: none;
                background: #ffffff;
            }
        """)
        # ===== VEDANT CHANGE screen_proper_fit_and_asset_load END | 06-10-2026 =====

        # Make sure the right_section has a minimum size to trigger scrolling
        self.right_section.setMinimumHeight(900) 

        # Store scroll_area as instance variable for event handling
        self.right_scroll_area = scroll_area

        # ------------------------------------------------------------------
        # MIDDLE SECTION – Visualization
        # ------------------------------------------------------------------
        middle_section = QFrame()
        middle_section.setObjectName("MiddleSection")
        middle_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        middle_section.setSizePolicy(
            QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        )
        middle_section.setStyleSheet("""
            #MiddleSection {
                border: 3px solid #BA68C8;
                border-radius: 10px;
                background-color: #ffffff;
            }
        """)
        middle_layout = QVBoxLayout(middle_section)
        middle_layout.setContentsMargins(2, 2, 2, 2)

        # Middle content stack (Viewer vs Start Page)
        from PyQt5.QtWidgets import QGridLayout
        self.middle_stack = QWidget(middle_section)
        self.middle_stack_layout = QGridLayout(self.middle_stack)
        self.middle_stack_layout.setContentsMargins(0, 0, 0, 0)
        middle_layout.addWidget(self.middle_stack)
        
        # 1. VTK Viewer Section
        self.vtk_container = QWidget()
        vtk_container_layout = QVBoxLayout(self.vtk_container)
        vtk_container_layout.setContentsMargins(0, 0, 0, 0)
        self.vtk_container.setStyleSheet("background-color: #ffffff; border: 2px solid rgba(0, 200, 255, 0.5);")
        
        # ===== VEDANT CHANGE fast_responsive_startup START | 06-10-2026 =====
        # Service OS message queue before and after heavy VTK OpenGL context initialization
        QApplication.processEvents()
        self.vtk_widget = QVTKRenderWindowInteractor(self.vtk_container)
        QApplication.processEvents()
        # ===== VEDANT CHANGE fast_responsive_startup END | 06-10-2026 =====
        self.vtk_widget.setSizePolicy(
            QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        )
        self.vtk_widget.setMinimumHeight(380)
        self.vtk_widget.installEventFilter(self)
        self.vtk_widget.setStyleSheet("background-color: #ffffff; border: none;")
        self.renderer = vtkRenderer()
        self.renderer.SetBackground(1, 1, 1)  # white background
        self.vtk_widget.GetRenderWindow().AddRenderer(self.renderer)
        self.interactor = self.vtk_widget.GetRenderWindow().GetInteractor()
        self.interactor.AddObserver('MouseMoveEvent', self._slow_mouse_move, 1.0)
        vtk_container_layout.addWidget(self.vtk_widget)
        # ===== VEDANT CHANGE fast_responsive_startup START | 06-10-2026 =====
        # Keep OS responsive after VTK setup
        QApplication.processEvents()
        # ===== VEDANT CHANGE fast_responsive_startup END | 06-10-2026 =====

        # --- Simulation Stage Floating Label ---
        self.sim_stage_label = QLabel(self.vtk_container)
        self.sim_stage_label.setObjectName("SimStageLabel")
        self.sim_stage_label.setAlignment(Qt.AlignCenter)
        self.sim_stage_label.setVisible(False)
        self.sim_stage_label.setStyleSheet("""
            #SimStageLabel {
                background-color: rgba(26, 35, 126, 0.85);
                color: #ffffff;
                font-weight: bold;
                font-size: 18px;
                padding: 12px 25px;
                border-radius: 15px;
                border: 2px solid #3f51b5;
            }
        """)
        # We will position it dynamically in resizeEvent or just use fixed top-center
        self.sim_stage_label.setFixedHeight(50)
        # --- Floating 3D Button (top-right of VTK viewer) ---
        # Draw an isometric cube as SVG and render it into a QIcon so the button looks 3D
        cube_svg = r'''
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
          <defs>
            <linearGradient id="g1" x1="0" x2="1" y1="0" y2="1">
              <stop offset="0%" stop-color="#4FC3F7"/>
              <stop offset="100%" stop-color="#0288D1"/>
            </linearGradient>
            <linearGradient id="g2" x1="0" x2="1" y1="0" y2="1">
              <stop offset="0%" stop-color="#81D4FA"/>
              <stop offset="100%" stop-color="#039BE5"/>
            </linearGradient>
          </defs>
          <!-- left face -->
          <polygon points="32,6 6,20 6,44 32,58 32,6" fill="url(#g2)" stroke="#01579B" stroke-width="1"/>
          <!-- right face -->
          <polygon points="32,6 58,20 58,44 32,58 32,6" fill="url(#g1)" stroke="#013A63" stroke-width="1"/>
          <!-- top face -->
          <polygon points="32,6 6,20 32,34 58,20 32,6" fill="#B3E5FC" stroke="#0277BD" stroke-width="1"/>
        </svg>
        '''

        # Render SVG to QPixmap and set as icon
        pix = QPixmap(64, 64)
        pix.fill(Qt.transparent)
        try:
            renderer = QSvgRenderer(bytearray(cube_svg, 'utf-8'))
            painter = QPainter(pix)
            renderer.render(painter)
            painter.end()
            icon = QIcon(pix)
        except Exception:
            icon = QIcon()

        self.threeD_button = QPushButton("", self)
        self.threeD_button.setObjectName("ThreeDButton")
        self.threeD_button.setToolTip("Lock 360 Rotation")
        self.threeD_button.setCheckable(True)
        self.threeD_button.setFlat(True)
        self.threeD_button.setAutoDefault(False)
        self.threeD_button.setDefault(False)
        self.threeD_button.setAutoFillBackground(False)
        self.threeD_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.threeD_button.setFixedSize(64, 64)
        self.threeD_button.setCursor(Qt.PointingHandCursor)
        self.threeD_button.setIcon(icon)
        self.threeD_button.setIconSize(QSize(48, 48))
        self.threeD_button.setStyleSheet("""
            #ThreeDButton {
                background-color: transparent;
                border: none;
                padding: 0px;
                margin: 0px;
                outline: none;
            }
            #ThreeDButton:hover {
                background-color: transparent;
            }
            #ThreeDButton:pressed {
                background-color: transparent;
            }
            #ThreeDButton:checked {
                background-color: transparent;
                border: none;
            }
            #ThreeDButton:checked:hover {
                background-color: transparent;
            }
            #ThreeDButton:checked:pressed {
                background-color: transparent;
            }
        """)
        self.threeD_button.setMask(pix.mask())
        self.threeD_button.clicked.connect(self.on_3d_button_clicked)
        # Hidden until point cloud / viewer is active (shown in show_viewer)
        self.threeD_button.setVisible(False)
        self.threeD_button.raise_()

    # ======= Aniket Added on 08-05-2026: for set the camera view ======
        # Floating camera shortcut button below the 3D control
        camera_svg = r'''
        <svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64">
          <rect x="11" y="20" width="42" height="29" rx="7" ry="7" fill="none" stroke="#FFFFFF" stroke-width="4"/>
          <rect x="20" y="14" width="12" height="7" rx="2" ry="2" fill="#FFFFFF"/>
          <circle cx="32" cy="34" r="9" fill="none" stroke="#FFFFFF" stroke-width="4"/>
          <circle cx="45" cy="26" r="2.4" fill="#FFFFFF"/>
        </svg>
        '''

        camera_pix = QPixmap(64, 64)
        camera_pix.fill(Qt.transparent)
        try:
            camera_renderer = QSvgRenderer(bytearray(camera_svg, 'utf-8'))
            camera_painter = QPainter(camera_pix)
            camera_renderer.render(camera_painter)
            camera_painter.end()
            camera_icon = QIcon(camera_pix)
        except Exception:
            camera_icon = QIcon()

        self.camera_floating_button = QPushButton("", self)
        self.camera_floating_button.setObjectName("FloatingCameraButton")
        self.camera_floating_button.setToolTip("Reset Camera View")
        self.camera_floating_button.setCursor(Qt.PointingHandCursor)
        self.camera_floating_button.setFlat(True)
        self.camera_floating_button.setAutoFillBackground(False)
        self.camera_floating_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.camera_floating_button.setFixedSize(58, 58)
        self.camera_floating_button.setIcon(camera_icon)
        self.camera_floating_button.setIconSize(QSize(32, 32))
        self.camera_floating_button.setMask(QRegion(0, 0, 58, 58, QRegion.Ellipse))
        self.camera_floating_button.setStyleSheet("""
            #FloatingCameraButton {
                background-color: #4A148C;
                border: 2px solid rgba(255, 255, 255, 215);
                border-radius: 29px;
                padding: 0px;
            }
            #FloatingCameraButton:hover {
                background-color: #6A1B9A;
                border: 2px solid rgba(255, 255, 255, 245);
            }
            #FloatingCameraButton:pressed {
                background-color: #311B92;
                border: 2px solid rgba(255, 255, 255, 210);
            }
        """)
        self.camera_floating_button.clicked.connect(self.on_floating_camera_button_clicked)
        # Hidden until point cloud / viewer is active (shown in show_viewer)
        self.camera_floating_button.setVisible(False)
        self.camera_floating_button.raise_()

    # ======= Aniket Added on 08-05-2026: Three view shortcut buttons (TOP / LEFT / Right) =======
        # Distinct gradient styles for the three view buttons with a black circular border
        _view_btn_style = """
            QPushButton {{
                background-color: {bg};
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {start}, stop:1 {end});
                color: white;
                border: 2px solid #000000;
                border-radius: {r}px;
                font-size: 11px;
                font-weight: bold;
                padding: 0px;
            }}
            QPushButton:hover {{
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {hover_start}, stop:1 {hover_end});
            }}
            QPushButton:pressed {{
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {pressed_start}, stop:1 {pressed_end});
            }}
        """

        _btn_size  = 44   # diameter — tight circle around short text labels
        _btn_r     = _btn_size // 2

        # --- TOP view button ---
        self.view_top_button = QPushButton("TOP", self)
        self.view_top_button.setObjectName("ViewTopButton")
        self.view_top_button.setToolTip("Set Top View")
        self.view_top_button.setCursor(Qt.PointingHandCursor)
        self.view_top_button.setFlat(True)
        self.view_top_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.view_top_button.setFixedSize(_btn_size, _btn_size)
        self.view_top_button.setMask(QRegion(0, 0, _btn_size, _btn_size, QRegion.Ellipse))
        self.view_top_button.setStyleSheet(_view_btn_style.format(
            bg="#1565C0",
            start="#42A5F5",
            end="#1565C0",
            hover_start="#64B5F6",
            hover_end="#1976D2",
            pressed_start="#0D47A1",
            pressed_end="#1565C0",
            r=_btn_r))
        self.view_top_button.clicked.connect(self.on_view_top_clicked)
        self.view_top_button.setVisible(False)
        self.view_top_button.raise_()

        # --- LEFT view button ---
        self.view_left_button = QPushButton("LEFT", self)
        self.view_left_button.setObjectName("ViewLeftButton")
        self.view_left_button.setToolTip("Set Left View")
        self.view_left_button.setCursor(Qt.PointingHandCursor)
        self.view_left_button.setFlat(True)
        self.view_left_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.view_left_button.setFixedSize(_btn_size, _btn_size)
        self.view_left_button.setMask(QRegion(0, 0, _btn_size, _btn_size, QRegion.Ellipse))
        self.view_left_button.setStyleSheet(_view_btn_style.format(
            bg="#2E7D32",
            start="#66BB6A",
            end="#2E7D32",
            hover_start="#81C784",
            hover_end="#388E3C",
            pressed_start="#1B5E20",
            pressed_end="#2E7D32",
            r=_btn_r))
        self.view_left_button.clicked.connect(self.on_view_left_clicked)
        self.view_left_button.setVisible(False)
        self.view_left_button.raise_()

        # --- RIGHT view button ---
        self.view_right_button = QPushButton("Right", self)
        self.view_right_button.setObjectName("ViewRightButton")
        self.view_right_button.setToolTip("Set Right View")
        self.view_right_button.setCursor(Qt.PointingHandCursor)
        self.view_right_button.setFlat(True)
        self.view_right_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.view_right_button.setFixedSize(_btn_size, _btn_size)
        self.view_right_button.setMask(QRegion(0, 0, _btn_size, _btn_size, QRegion.Ellipse))
        self.view_right_button.setStyleSheet(_view_btn_style.format(
            bg="#EF6C00",
            start="#FFB74D",
            end="#EF6C00",
            hover_start="#FFCC80",
            hover_end="#F57C00",
            pressed_start="#E65100",
            pressed_end="#EF6C00",
            r=_btn_r))
        self.view_right_button.clicked.connect(self.on_view_right_clicked)
        self.view_right_button.setVisible(False)
        self.view_right_button.raise_()

        # --- DIGGING view button ---
        # ===== VEDANT CHANGE digging_robot_camera_view START | 21-11-2026 14:15 add digging view button =====
        self.view_digging_button = QPushButton("DIG", self)
        self.view_digging_button.setObjectName("ViewDiggingButton")
        self.view_digging_button.setToolTip("Place Robot Inside Digging Pit (Arrow Keys to Drive)")
        self.view_digging_button.setCursor(Qt.PointingHandCursor)
        self.view_digging_button.setFlat(True)
        self.view_digging_button.setAttribute(Qt.WA_TranslucentBackground, True)
        self.view_digging_button.setFixedSize(_btn_size, _btn_size)
        self.view_digging_button.setMask(QRegion(0, 0, _btn_size, _btn_size, QRegion.Ellipse))
        self.view_digging_button.setStyleSheet(_view_btn_style.format(
            bg="#5D4037",
            start="#8D6E63",
            end="#4E342E",
            hover_start="#A1887F",
            hover_end="#6D4C41",
            pressed_start="#3E2723",
            pressed_end="#4E342E",
            r=_btn_r))
        self.view_digging_button.clicked.connect(self.on_view_digging_clicked)
        self.view_digging_button.setVisible(False)
        self.view_digging_button.raise_()
        # ===== VEDANT CHANGE digging_robot_camera_view END | 21-11-2026 14:15 =====

        # ===== VEDANT CHANGE digging_buttons_to_top_menu START | 24-11-2026 10:20 undo and stop digging buttons moved to top_layout =====
        # self.digging_undo_btn and self.digging_stop_btn are instantiated in top_layout
        # ===== VEDANT CHANGE digging_buttons_to_top_menu END | 24-11-2026 10:20 =====

        # State flag — whether the three view buttons are currently shown
        self._view_buttons_open = False

        # Small status badge so users can instantly see whether rotation is locked or free
        self.rotation_state_badge = QLabel("UNLOCKED", self)
        self.rotation_state_badge.setObjectName("RotationStateBadge")
        self.rotation_state_badge.setAlignment(Qt.AlignCenter)
        self.rotation_state_badge.setFixedHeight(22)
        self.rotation_state_badge.setFixedWidth(88)
        self.rotation_state_badge.setStyleSheet("""
            #RotationStateBadge {
                background-color: #2E7D32;
                color: white;
                border: 1px solid #1B5E20;
                border-radius: 11px;
                padding-left: 6px;
                padding-right: 6px;
                font-size: 11px;
                font-weight: bold;
            }
        """)
        # Hidden until point cloud / viewer is active (shown in show_viewer)
        self.rotation_state_badge.setVisible(False)
        self.rotation_state_badge.raise_()
        QTimer.singleShot(0, self.update_3d_button_position)
        self.update_rotation_state_badge()
        
        # 2. Start Page Section
        self.start_page = StartOverlay(self)
        # Backward-compatible alias for existing code that still expects the old name.
        self.start_overlay = self.start_page
        
        # Add both to stack
        self.middle_stack_layout.addWidget(self.vtk_container, 0, 0)
        self.middle_stack_layout.addWidget(self.start_page, 0, 0)
        
        # Initially show start overlay
        self.show_start_screen()

        # ------------------------------------------------------------------
        # SCALE SECTION
        # ------------------------------------------------------------------
        scale_section = QFrame()
        scale_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        scale_section.setStyleSheet("""
            QFrame {
                border: 2px solid #FF9800;
                border-radius: 10px;
                background-color: #FFF3E0;
            }
        """)
        scale_section.setFixedHeight(180)
        scale_layout = QVBoxLayout(scale_section)
        scale_layout.setContentsMargins(0, 0, 0, 0)

        # Volume slider
        self.volume_slider = QSlider(Qt.Horizontal)
        self.volume_slider.setRange(0, 100)
        self.volume_slider.setValue(0)
        self.volume_slider.setTickPosition(QSlider.TicksBelow)
        self.volume_slider.setTickInterval(5)
        self.volume_slider.setStyleSheet("""
            QSlider {
                padding-left: 16px;
                padding-right: 17px;
                margin: 2px 2px;
            }
            QSlider::groove:horizontal {
                border: none;
                height: 9px;
                background: #E0E0E0;
                border-radius: 3px;
                margin: 0px 0;
            }
            QSlider::sub-page:horizontal {
                background: #4CAF50;
                border-radius: 3px;
            }
            QSlider::handle:horizontal {
                background: white;
                border: 2px solid #4CAF50;
                width: 18px;
                height: 18px;
                margin: -6px 0;
                border-radius: 9px;
            }
            QSlider::handle:horizontal:hover {
                background: #F1F8E9;
                border: 2px solid #2E7D32;
            }
        """)
        # self.volume_slider.valueChanged.connect(self.volume_changed)
        scale_layout.addWidget(self.volume_slider)

        # Scale figure
        self.scale_figure = Figure(dpi=100)
        self.scale_figure.set_size_inches(8, 1.2)
        self.scale_canvas = FigureCanvas(self.scale_figure)
        self.scale_canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        self.scale_canvas.setMinimumHeight(120)
        self.scale_canvas.setMaximumHeight(140)

        # Initialize the scale axes
        self.scale_ax = self.scale_figure.add_subplot(111)
        self.scale_ax.set_xlim(0, self.total_distance)
        self.scale_ax.set_ylim(0, 1.2)
        self.scale_ax.set_facecolor('#FFF3E0')
        self.scale_ax.set_xlabel('Chainage', labelpad=3)
        self.scale_ax.set_ylabel('')
        self.scale_ax.set_yticks([])
        self.scale_ax.set_yticklabels([])

        # Create initial scale line and marker
        self.scale_line, = self.scale_ax.plot([0, self.total_distance], [0.5, 0.5], 
                                            color='black', linewidth=3)
        self.scale_marker, = self.scale_ax.plot([0, 0], [0, 1], color='red', 
                                            linewidth=2, linestyle='--')

        # Set initial ticks
        self.scale_ax.set_xticks([])
        self.scale_ax.set_xticklabels([])
        self.scale_ax.tick_params(axis='x', which='both', bottom=True, labelbottom=True, pad=5)
        self.scale_ax.grid(True, axis='x', linestyle='-', alpha=0.3)
        self.scale_ax.spines['top'].set_visible(False)
        self.scale_ax.spines['right'].set_visible(False)
        self.scale_ax.spines['left'].set_visible(False)

        # Adjust layout
        self.scale_figure.tight_layout(rect=[0, 0.1, 1, 0.95])
        self.scale_canvas.draw()
        self.scale_canvas.setMinimumWidth(2500) # Ensure wide enough to prevent tick overlap

        scale_scroll_area = QScrollArea()
        scale_scroll_area.setWidget(self.scale_canvas)
        scale_scroll_area.setWidgetResizable(True)
        scale_scroll_area.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scale_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        scale_scroll_area.setStyleSheet("""
            QScrollArea {
                background: transparent;
                border: none;
            }
            QScrollBar:horizontal {
                border: none;
                background: rgba(209, 196, 233, 0.5); /* blend with purple background */
                height: 12px;
                margin: 0px 0px 0px 0px;
                border-radius: 6px;
            }
            QScrollBar::handle:horizontal {
                background: rgba(94, 53, 177, 0.7); /* dark purple thumb */
                min-width: 40px;
                border-radius: 6px;
            }
            QScrollBar::handle:horizontal:hover {
                background: rgba(94, 53, 177, 1.0);
            }
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {
                width: 0px;
                height: 0px;
            }
        """)
        scale_layout.addWidget(scale_scroll_area)

        # HIDE THE SCALE SECTION INITIALLY
        scale_section.setVisible(False)
        self.scale_section = scale_section

        self.scale_section.installEventFilter(self)
        self.volume_slider.installEventFilter(self)
        self.scale_canvas.installEventFilter(self)

        # ------------------------------------------------------------------
        # BOTTOM SECTION – Controls
        # ------------------------------------------------------------------
        self.bottom_section = QFrame()
        self.bottom_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.bottom_section.setSizePolicy(
            QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        )
        self.bottom_section.setStyleSheet("""
            QFrame {
                border: 3px solid #8F8F8F;
                border-radius: 10px;
                background-color: #8FBFEF;
            }
        """)
        self.bottom_section.setMinimumHeight(400)
        bottom_layout = QVBoxLayout(self.bottom_section)
        bottom_layout.setContentsMargins(0, 0, 0, 0)
        bottom_layout.setSpacing(0)
        self.bottom_section.setVisible(False)  # Hide bottom section initially
        
        # ---------------------------------------------------------------------
        # Line Section (Collapsible)
        # ---------------------------------------------------------------------
        self.line_section = QFrame()
        self.line_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.line_section.setSizePolicy(
            QSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        )
        self.line_section.setStyleSheet("""
            QFrame {
                border: 3px solid #BA68C8;
                border-radius: 10px;
                background-color: #E6E6FA;
                margin: 0px;
                padding: 0px;
            }
        """)
        self.line_section.setMinimumWidth(100)
        self.line_section.setMaximumWidth(320)
        line_layout = QVBoxLayout(self.line_section)
        line_layout.setContentsMargins(5, 5, 5, 5)  # Remove margins
        line_layout.setSpacing(5)  # Remove spacing

        # Create a container for the top bar (header)
        self.header_container = QWidget()
        self.header_container.setFixedHeight(45)  # Fixed height for header
        header_layout = QHBoxLayout(self.header_container)
        header_layout.setContentsMargins(5, 5, 5, 5)
        header_layout.setSpacing(5)

        # Collapse button (left aligned)
        self.collapse_button = QPushButton("◀")
        self.collapse_button.setFixedSize(35, 35)
        self.collapse_button.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: none;
                border-radius: 5px;
                font-weight: bold;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #7B1FA2;
            }
            QPushButton:pressed {
                background-color: #6A1B9A;
            }
        """)
        self.collapse_button.clicked.connect(self.toggle_line_section)
        self.collapse_button.setCursor(Qt.PointingHandCursor)
        self.collapse_button.setToolTip("Close Line Section")
        header_layout.addWidget(self.collapse_button)

        # Stretch to push undo/redo to right
        header_layout.addStretch()

        # Undo button
        self.undo_button = QPushButton()
        svg_data_left = QByteArray(self.svg_left)
        renderer_left = QSvgRenderer(svg_data_left)
        pixmap_left = QPixmap(30, 30)
        pixmap_left.fill(Qt.transparent)
        painter_left = QPainter(pixmap_left)
        renderer_left.render(painter_left, QRectF(0, 0, 24, 24))
        painter_left.end()
        self.undo_button.setIcon(QIcon(pixmap_left))
        self.undo_button.setIconSize(QSize(24, 24))
        self.undo_button.setFixedSize(35, 35)
        self.undo_button.setStyleSheet("""
            QPushButton {
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1,
                stop:0 #6366f1, stop:1 #4f46e5);
                border: none;
                padding: 0px;
                margin: 0px;
                border-radius: 5px;
            }
            QPushButton:hover {
                background-color: qlineargradient(spread:pad, x1:0, y1:0, x2:0, y2:1,
                stop:0 #4f46e5, stop:1 #4338ca);
            }
            QPushButton:pressed {
                background-color: #3730a3;
            }
        """)
        self.undo_button.setCursor(Qt.PointingHandCursor)
        self.undo_button.setToolTip("Undo")
        header_layout.addWidget(self.undo_button)

        # Redo button
        self.redo_button = QPushButton()
        svg_data_right = QByteArray(self.svg_right)
        renderer_right = QSvgRenderer(svg_data_right)
        pixmap_right = QPixmap(30, 30)
        pixmap_right.fill(Qt.transparent)
        painter_right = QPainter(pixmap_right)
        renderer_right.render(painter_right, QRectF(0, 0, 24, 24))
        painter_right.end()
        self.redo_button.setIcon(QIcon(pixmap_right))
        self.redo_button.setIconSize(QSize(24, 24))
        self.redo_button.setFixedSize(35, 35)
        self.redo_button.setStyleSheet(self.undo_button.styleSheet())
        self.redo_button.setCursor(Qt.PointingHandCursor)
        self.redo_button.setToolTip("Redo")
        header_layout.addWidget(self.redo_button)

        # Add header container to line layout
        line_layout.addWidget(self.header_container)

        # Create line_content_widget (the collapsible part)
        self.line_content_widget = QWidget()
        self.line_content_layout = QVBoxLayout(self.line_content_widget)
        self.line_content_layout.setContentsMargins(0, 5, 0, 0)
        self.line_content_layout.setSpacing(5)

        # Add line_content_widget to line layout
        line_layout.addWidget(self.line_content_widget)

        # Function to create checkbox rows
        def create_line_checkbox_with_pencil(checkbox_text, info_text, item_id, color_style=""):
            container = QWidget()
            container.setFixedWidth(290)
            container.setStyleSheet("""
                QWidget {
                    background-color: transparent;
                    border: none;
                    margin: 1px;
                }
            """)
            layout = QHBoxLayout(container)
            layout.setContentsMargins(0, 5, 5, 5)
            layout.setSpacing(5)
            
            checkbox = QCheckBox()
            checkbox.setFixedSize(35, 35)
            checkbox.setText("")
            checkbox.setObjectName(item_id)
            
            pencil_button = QPushButton()
            svg_data = QByteArray()
            svg_data.append(self.PENCIL_SVG)
            renderer = QSvgRenderer(svg_data)
            pixmap = QPixmap(24, 24)
            pixmap.fill(Qt.transparent)
            painter = QPainter(pixmap)
            renderer.render(painter, QRectF(pixmap.rect()))
            painter.end()
            icon = QIcon(pixmap)
            pencil_button.setIcon(icon)
            pencil_button.setIconSize(QSize(24, 24))
            pencil_button.setFixedSize(30, 30)
            pencil_button.setStyleSheet("""
                QPushButton {
                    background-color: #28a745;
                    border: none;
                    padding: 0px;
                    margin: 0px;
                    border-radius: 3px;
                }
                QPushButton:hover {
                    background-color: #218838;
                }
                QPushButton:pressed {
                    background-color: #1e7e34;
                }
            """)
            pencil_button.setCursor(Qt.PointingHandCursor)
            
            text_label = QLabel(checkbox_text)
            text_label.setStyleSheet(f"""
                QLabel {{
                    background-color: transparent;
                    border: none;
                    padding: 0px;
                    font-weight: bold;
                    font-size: 16px;
                    color: #000000;
                    text-align: left;
                }}
            """)
            
            layout.addWidget(checkbox)
            layout.addWidget(text_label, 1)
            layout.addWidget(pencil_button)
            
            return container, checkbox, text_label, pencil_button

        # # Create checkbox rows
        # Zero Line
        self.zero_container, self.zero_line, zero_label, self.zero_pencil = create_line_checkbox_with_pencil(
            "Zero Line",
            "Shows the zero reference line for elevation measurements",
            'zero_line'
        )
        self.zero_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.zero_container.setVisible(False)

        # Connect state change → change label text color to purple when checked
        self.zero_line.stateChanged.connect(lambda state: zero_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: purple;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))
        # self.zero_line.stateChanged.connect(lambda state: self.on_checkbox_changed(state, 'zero'))
        # self.zero_pencil.clicked.connect(self.edit_zero_line)
        line_layout.addWidget(self.zero_container)

        # self.zero_container.setVisible(False)
 

        # Surface Line
        self.surface_container, self.surface_baseline, surface_label, self.surface_pencil = create_line_checkbox_with_pencil(
            "Surface Line",
            "Shows the ground surface baseline",
            'surface_line'
        )
        self.surface_baseline.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.surface_container.setVisible(False)

        self.surface_baseline.stateChanged.connect(lambda state: surface_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: green;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.surface_container)

        # Construction Line
        self.construction_container, self.construction_line, construction_label, self.construction_pencil = create_line_checkbox_with_pencil(
            "Construction Line",
            "Shows the construction reference line",
            'construction_line'
        )
        self.construction_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.construction_container.setVisible(False)

        self.construction_line.stateChanged.connect(lambda state: construction_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: red;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.construction_container)

        # Road Surface Line
        self.road_surface_container, self.road_surface_line, road_surface_label, self.road_pencil = create_line_checkbox_with_pencil(
            "Road Surface Line",
            "Shows the road surface elevation profile",
            'road_surface_line'
        )
        self.road_surface_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.road_surface_container.setVisible(False)

        self.road_surface_line.stateChanged.connect(lambda state: road_surface_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: blue;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.road_surface_container)

        # Bridge-specific Zero Line
        self.bridge_zero_container, self.bridge_zero_line, bridge_zero_label, self.bridge_zero_pencil = create_line_checkbox_with_pencil(
            "Zero Line",
            "Shows the bridge zero reference line for elevation measurements",
            'zero_line'
        )
        self.bridge_zero_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.bridge_zero_container.setVisible(False)

        self.bridge_zero_line.stateChanged.connect(lambda state: bridge_zero_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: purple;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.bridge_zero_container)

        # Projection Line
        self.projection_container, self.projection_line, projection_label, projection_pencil = create_line_checkbox_with_pencil(
            " Projection Line",
            "Shows the projection elevation profile",
            'projection_line'
        )
        self.projection_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.projection_container.setVisible(False)

        self.projection_line.stateChanged.connect(lambda state: projection_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: green;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.projection_container)

        # Construction Dots Line
        self.construction_dots_container, self.construction_dots_line, construction_dots_label, self.construction_dots_pencil = create_line_checkbox_with_pencil(
            "Construction Dots",
            "Shows the construction reference dots line",
            'construction_dots_line'
        )
        self.construction_dots_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.construction_dots_container.setVisible(False)

        self.construction_dots_line.stateChanged.connect(lambda state: construction_dots_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: red;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.construction_dots_container)

        # Deck Line
        self.deck_line_container, self.deck_line, deck_label, self.deck_pencil = create_line_checkbox_with_pencil(
            "Deck Line",
            "Shows the deck elevation profile",
            'deck_line'
        )
        self.deck_line.setStyleSheet("""
            QCheckBox {
                color: black;
                font-size: 14px;
                font-weight: bold;
            }
        """)
        self.deck_line_container.setVisible(False)

        self.deck_line.stateChanged.connect(lambda state: deck_label.setStyleSheet("""
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: blue;
            }
        """ if state == Qt.Checked else """
            QLabel {
                background-color: transparent;
                border: none;
                padding: 0px;
                font-weight: bold;
                font-size: 16px;
                color: #000000;
            }
        """))

        line_layout.addWidget(self.deck_line_container)

# ================================================================================================================================== 

        # Additional buttons - "Add Material Line" (now always visible)
        self.add_material_line_button = QPushButton("Add Material Line")
        self.add_material_line_button.setStyleSheet("""
            QPushButton {
                background-color: #28a745;  /* Green */
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:pressed {
                background-color: #1e7e34;
            }
        """)
        # Button is now always visible from the start
        self.add_material_line_button.setVisible(True)

        line_layout.addWidget(self.add_material_line_button)

        # ===== VEDANT CHANGE road_embankment START | 21-09-2026 =====
        # ===== VEDANT CHANGE disable_embankment START | 22-09-2026 =====
        # Comment out the embankment feature as requested.
        # Add Subgrade button directly below Add Material Line button
        # self.subgrade_button = QPushButton("Subgrade")
        # self.subgrade_button.setStyleSheet("""
            # QPushButton {
                # background-color: #6A1B9A;
                # color: white;
                # border: none;
                # padding: 10px;
                # border-radius: 5px;
                # font-weight: bold;
            # }
            # QPushButton:hover {
                # background-color: #4A148C;
            # }
            # QPushButton:pressed {
                # background-color: #38006B;
            # }
        # """)
        # self.subgrade_button.setVisible(True)
        # line_layout.addWidget(self.subgrade_button)
        # ===== VEDANT CHANGE disable_embankment END | 22-09-2026 =====
        # ===== VEDANT CHANGE road_embankment END | 21-09-2026 =====

        # ===== VEDANT CHANGE subgrade_button START | 23-09-2026 =====
        # Show the Subgrade dialog button directly below Add Material Line.
        self.subgrade_button = QPushButton("Subgrade")
        self.subgrade_button.setStyleSheet("""
            QPushButton {
                background-color: #6A1B9A;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #4A148C;
            }
            QPushButton:pressed {
                background-color: #38006B;
            }
        """)
        self.subgrade_button.setVisible(True)
        line_layout.addWidget(self.subgrade_button)
        # ===== VEDANT CHANGE subgrade_button END | 23-09-2026 =====

        # Aniket added 05-05-2026: Scrollable Material List Section (Prevents UI compression)
        self.material_scroll_area = QScrollArea()
        self.material_scroll_area.setWidgetResizable(True)
        self.material_scroll_area.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        self.material_scroll_area.setFrameShape(QFrame.NoFrame)
        self.material_scroll_area.setStyleSheet("""
            QScrollArea, QScrollArea > QWidget, QScrollArea > QWidget > QWidget {
                background-color: transparent;
                border: none;
            }
            QScrollBar:vertical {
                border: none;
                background: #F3E5F5;
                width: 8px;
                border-radius: 4px;
                margin: 0px;
            }
            QScrollBar::handle:vertical {
                background: #9C27B0;
                min-height: 20px;
                border-radius: 4px;
            }
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical {
                height: 0px;
            }
            QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {
                background: none;
            }
            QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {
                background: none;
            }
        """)
        
        # Ensure the viewport does not paint a default opaque background
        self.material_scroll_area.setAttribute(Qt.WA_TranslucentBackground)
        self.material_scroll_area.viewport().setAttribute(Qt.WA_TranslucentBackground)
        self.material_scroll_area.viewport().setAutoFillBackground(False)
        self.material_scroll_area.viewport().setStyleSheet("background-color: transparent;")
        
        self.material_scroll_content = QWidget()
        self.material_scroll_content.setAttribute(Qt.WA_TranslucentBackground)
        self.material_scroll_content.setAutoFillBackground(False)
        self.material_scroll_content.setStyleSheet("background-color: transparent;")
        
        # Create the dedicated layout inside the scrollable content widget
        self.material_items_layout = QVBoxLayout(self.material_scroll_content)
        self.material_items_layout.setSpacing(8)
        self.material_items_layout.setContentsMargins(0, 10, 5, 10)
        self.material_items_layout.setAlignment(Qt.AlignTop)
        
        self.material_scroll_area.setWidget(self.material_scroll_content)
        
        # Add the scroll area to the main line_layout right after the button
        line_layout.addWidget(self.material_scroll_area, 1)

        # Removed stretch to allow scroll area to expand fully

        # Storage for material configurations and UI items
        self.material_configs = []   # list of dicts with material data
        self.material_items = []     # list of UI item dicts

        # Additional buttons
        self.preview_button = QPushButton("Curve")
        self.elivation_angle_button = QPushButton("Elevation Angle")

        # Angle buttons container
        self.angle_buttons_container = QWidget()
        self.angle_buttons_container.setFixedHeight(40)
        self.angle_buttons_layout = QHBoxLayout(self.angle_buttons_container)
        self.angle_buttons_layout.setContentsMargins(0, 0, 0, 0)
        self.angle_buttons_layout.setSpacing(5)
        
        # Set minimum heights for consistency
        self.preview_button.setFixedHeight(35)
        self.preview_button.setFixedWidth(80)
        
        self.elivation_angle_button.setFixedHeight(35)
        self.elivation_angle_button.setFixedWidth(160)

        self.angle_buttons_layout.addWidget(self.preview_button)
        self.angle_buttons_layout.addWidget(self.elivation_angle_button)
        
        self.angle_buttons_layout.addWidget(self.preview_button)
        self.angle_buttons_layout.addWidget(self.elivation_angle_button)

        self.threed_map_button = QPushButton("Map on 3D")
        self.save_button = QPushButton("Save")
        
        self.preview_button.setStyleSheet("""
            QPushButton {
                background-color: #808080;
                color: white;
                border: none;
                padding: 0px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #6E6E6E; }
            QPushButton:pressed { background-color: #5A5A5A; }
        """)

        self.elivation_angle_button.setStyleSheet("""
            QPushButton {
                background-color: #808080;
                color: white;
                border: none;
                padding: 0px;
                border-radius: 5px;
                font-size: 14px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #6E6E6E; }
            QPushButton:pressed { background-color: #5A5A5A; }
        """)
        
        self.threed_map_button.setStyleSheet("""
            QPushButton {
                background-color: #008CBA;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #007bb5; }
            QPushButton:pressed { background-color: #006f9a; }
        """)
        
        self.save_button.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #F57C00; }
            QPushButton:pressed { background-color: #EF6C00; }
        """)
        
        # ===== VEDANT CHANGE save_button_layout_fit START | 06-10-2026 =====
        # Ensure consistent compact height so Save button fits comfortably below Map on 3D
        self.threed_map_button.setFixedHeight(35)
        self.save_button.setFixedHeight(35)
        # ===== VEDANT CHANGE save_button_layout_fit END | 06-10-2026 =====
        
        self.preview_button.setVisible(False)
        self.elivation_angle_button.setVisible(False)
        self.threed_map_button.setVisible(False)
        self.save_button.setVisible(False)
        
        line_layout.addWidget(self.angle_buttons_container)
        line_layout.addSpacing(8)
        line_layout.addWidget(self.threed_map_button)
        line_layout.addWidget(self.save_button)

        # Graph Canvas
        self.figure = Figure(dpi=100)
        base_width = max(self.total_distance / 3.0, 10)  # Minimum 10 inches
        self.figure.set_size_inches(base_width, 6)
        self.canvas = FigureCanvas(self.figure)

        self.canvas.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.canvas.setMinimumWidth(800)  # Adjust as needed

        self.ax = self.figure.add_subplot(111)
        self.ax.grid(True, which='both', linestyle='-', linewidth=0.5, alpha=0.7)
        self.ax.set_xlim(0, self.total_distance)
        self.ax.set_ylim(-3, 3)

        # Set axis labels and title with proper padding
        self.ax.set_xlabel('Y (Distance)', fontsize=12, labelpad=10)  # Added labelpad
        self.ax.set_ylabel('Z (Elevation)', fontsize=12, labelpad=10)  # Added labelpad
        self.ax.set_title('Road Construction Layers', fontsize=12, fontweight='bold', color='#4A148C', pad=8)  # Added pad

        self.ax.xaxis.set_major_locator(ticker.MultipleLocator(5))
        self.ax.yaxis.set_major_locator(ticker.MultipleLocator(1))

        # Adjust subplot parameters to minimize unused space around the graph
        self.figure.subplots_adjust(left=0.08, bottom=0.14, right=0.98, top=0.92)

        self.annotation = self.ax.annotate("", xy=(0,0), xytext=(20,20), textcoords="offset points",
                                        bbox=dict(boxstyle="round,pad=0.5"), arrowprops=dict(arrowstyle="->"),
                                        ha='left', va='bottom')
        self.annotation.set_visible(False)

        self.canvas.draw()

        # ---------------------------------------------------------------------
        # Zoom Controls Toolbar - UPDATED WITH TOGGLE START/STOP BUTTON
        # ---------------------------------------------------------------------
        zoom_toolbar = QWidget()
        zoom_toolbar.setFixedHeight(40)
        zoom_toolbar.setStyleSheet("""
            QWidget {
                background-color: #F5F5F5;
                border: 1px solid #CCCCCC;
                border-radius: 5px;
                margin: 0px;
                padding: 0px;
            }
        """)

        zoom_layout = QHBoxLayout(zoom_toolbar)
        zoom_layout.setContentsMargins(8, 2, 8, 2)  # Reduced margins
        zoom_layout.setSpacing(5)  # Reduced spacing between controls

        # Zoom label
        zoom_label = QLabel("Zoom:")
        zoom_label.setStyleSheet("font-weight: bold; color: #333;")
        zoom_layout.addWidget(zoom_label)

        # Zoom out button
        self.zoom_out_button = QPushButton("-")
        self.zoom_out_button.setFixedWidth(30)
        self.zoom_out_button.setFixedHeight(30)
        self.zoom_out_button.setStyleSheet("""
            QPushButton {
                background-color: #2196F3;
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
                font-size: 16px;
            }
            QPushButton:hover {
                background-color: #1976D2;
            }
            QPushButton:pressed {
                background-color: #0D47A1;
            }
        """)
        zoom_layout.addWidget(self.zoom_out_button)

        # Zoom level display
        self.zoom_label = QLabel("100%")
        self.zoom_label.setFixedWidth(60)
        self.zoom_label.setAlignment(Qt.AlignCenter)
        self.zoom_label.setStyleSheet("""
            QLabel {
                background-color: white;
                border: 1px solid #CCCCCC;
                border-radius: 3px;
                padding: 5px;
                font-weight: bold;
            }
        """)
        zoom_layout.addWidget(self.zoom_label)

        # Zoom in button
        self.zoom_in_button = QPushButton("+")
        self.zoom_in_button.setFixedWidth(30)
        self.zoom_in_button.setFixedHeight(30)
        self.zoom_in_button.setStyleSheet(self.zoom_out_button.styleSheet())
        zoom_layout.addWidget(self.zoom_in_button)

        # Reset zoom button
        self.reset_zoom_button = QPushButton("Reset")
        self.reset_zoom_button.setFixedHeight(30)
        self.reset_zoom_button.setStyleSheet("""
            QPushButton {
                background-color: #FF9800;
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
                padding: 0 15px;
            }
            QPushButton:hover {
                background-color: #F57C00;
            }
        """)
        zoom_layout.addWidget(self.reset_zoom_button)

        # Simple slider
        zoom_layout.addWidget(QLabel("Scale:"))
        self.zoom_slider = QSlider(Qt.Horizontal)
        self.zoom_slider.setRange(10, 200)  # 10% to 200%
        self.zoom_slider.setValue(100)
        self.zoom_slider.setTickPosition(QSlider.NoTicks)
        self.zoom_slider.setFixedWidth(100)
        zoom_layout.addWidget(self.zoom_slider)

        # Pan controls
        zoom_layout.addWidget(QLabel("Pan:"))
        self.pan_left_button = QPushButton("◀")
        self.pan_left_button.setFixedWidth(30)
        self.pan_left_button.setFixedHeight(30)
        self.pan_left_button.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
            }
            QPushButton:hover { background-color: #388E3C; }
        """)
        zoom_layout.addWidget(self.pan_left_button)

        self.pan_right_button = QPushButton("▶")
        self.pan_right_button.setFixedWidth(30)
        self.pan_right_button.setFixedHeight(30)
        self.pan_right_button.setStyleSheet(self.pan_left_button.styleSheet())
        zoom_layout.addWidget(self.pan_right_button)

        self.pan_up_button = QPushButton("▲")
        self.pan_up_button.setFixedWidth(30)
        self.pan_up_button.setFixedHeight(30)
        self.pan_up_button.setStyleSheet(self.pan_left_button.styleSheet())
        zoom_layout.addWidget(self.pan_up_button)

        self.pan_down_button = QPushButton("▼")
        self.pan_down_button.setFixedWidth(30)
        self.pan_down_button.setFixedHeight(30)
        self.pan_down_button.setStyleSheet(self.pan_left_button.styleSheet())
        zoom_layout.addWidget(self.pan_down_button)

        # Auto-fit button
        self.autofit_button = QPushButton("Auto Fit")
        self.autofit_button.setFixedHeight(30)
        self.autofit_button.setStyleSheet("""
            QPushButton {
                background-color: #9C27B0;
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
                padding: 0 15px;
            }
            QPushButton:hover { background-color: #7B1FA2; }
        """)
        zoom_layout.addWidget(self.autofit_button)

        # === NEW: Toggle Start / Stop Button ===
        self.start_stop_button = QPushButton("Start")
        self.start_stop_button.setFixedHeight(30)
        self.start_stop_button.setCheckable(True)  # Allows toggle state
        self.start_stop_button.setStyleSheet("""
            QPushButton {
                color: white;
                border: none;
                border-radius: 3px;
                font-weight: bold;
                padding: 0 15px;
            }
            QPushButton:checked {
                background-color: #D32F2F;  /* Red when "Stop" */
            }
            QPushButton:!checked {
                background-color: #4CAF50;  /* Purple when "Start" */
            }
            QPushButton:hover:checked {
                background-color: #B71C1C;
            }
            QPushButton:hover:!checked {
                background-color: #4CAF50;
            }
        """)
        # Optional: connect to your actual start/stop logic here
        # self.start_stop_button.clicked.connect(self.on_start_stop_clicked)
        zoom_layout.addWidget(self.start_stop_button)

        # Connect the toggle behavior to update text
        def on_start_stop_toggled(checked):
            if checked:
                self.start_stop_button.setText("Stop")
            else:
                self.start_stop_button.setText("Start")

        self.start_stop_button.toggled.connect(on_start_stop_toggled)

        # Add stretch to push everything left
        zoom_layout.addStretch()

        # Add zoom toolbar to the layout BEFORE the graph
        bottom_layout.addWidget(zoom_toolbar)

        # Create horizontal layout for line section and canvas
        content_layout_bottom = QHBoxLayout()
        content_layout_bottom.setContentsMargins(0, 0, 0, 0)
        content_layout_bottom.setSpacing(0)
        content_layout_bottom.addWidget(self.line_section)
        content_layout_bottom.addWidget(self.canvas, 4)
        bottom_layout.addLayout(content_layout_bottom, 1)
        bottom_layout.setAlignment(content_layout_bottom, Qt.AlignRight)

        # ------------------------------------------------------------------
        # HERARCHY SECTION – Controls
        # ------------------------------------------------------------------
        self.herarchy_section = QFrame()
        self.herarchy_section.setVisible(False)

        # Add middle, scale, and bottom sections to right layout
        right_layout.addWidget(middle_section, 3)  # 3 parts for visualization
        right_layout.addWidget(scale_section, 1)   # 1 part for scale
        right_layout.addWidget(self.bottom_section, 1)  # 1 part for controls
        right_layout.addWidget(self.herarchy_section, 1)  # 1 part for controls

        # Add right section to content layout
        content_layout.addWidget(scroll_area, 3)

        # --------------------------------
        # Measurement SECTION – Settings
        # ------------------------------------------------------------------
        self.main_measurement_section = QFrame()  # Changed here
        self.main_measurement_section.setFrameStyle(QFrame.Box | QFrame.Raised)
        self.main_measurement_section.setStyleSheet("""
            QFrame { 
            background-color: #DCEDC8;      /* panel color */
            border: 1px solid black;      /* thin black border */
            border-radius: 6px;           /* rounded corners */
            background-color: #E8F5E9; 
            margin: 3px;
            }
        """)
        self.main_measurement_section.setMinimumWidth(300)
        self.main_measurement_section.setMaximumWidth(300)
        self.main_measurement_section.setVisible(False)

        self.main_measurement_layout = QVBoxLayout(self.main_measurement_section)
        # Remove margins and spacing to minimize empty space
        self.main_measurement_layout.setContentsMargins(5, 5, 5, 5) 
        self.main_measurement_layout.setSpacing(3)

        # Add measurement section to content_widget (right area only)
        content_layout.addWidget(self.main_measurement_section, 1)

        # Now assemble body_layout: left_section | toggle | content_widget(VTK)
        body_layout.addWidget(self.content_widget, 1)  # VTK area takes all remaining space

        # body_widget (left panel + VTK area together) goes into main_layout
        main_layout.addWidget(self.body_widget, 1)

        # Create central widget and set layout
        central_widget = QWidget()
        central_widget.setLayout(main_layout)
        self.setCentralWidget(central_widget)

        # ── Re-parent floating overlay buttons to central_widget ──────────────
        # These buttons were created earlier with `self` as a temporary parent
        # (central_widget didn't exist yet). Now that central_widget is set,
        # reparent them so mapTo(central_widget) works correctly in
        # update_3d_button_position() — same pattern as play_simulation_btn.
        for _overlay_widget in (
            self.threeD_button,
            self.camera_floating_button,
            self.rotation_state_badge,
            self.view_top_button,
            self.view_left_button,
            self.view_right_button,
            getattr(self, 'view_digging_button', None),
        ):
            if _overlay_widget:
                _overlay_widget.setParent(central_widget)
                _overlay_widget.raise_()

        # ===== VEDANT CHANGE bridge_ui_left_overlay_parent START | 25-11-2026 10:44 parent left_scroll_area as hidden slide-over overlay =====
        self.left_scroll_area.setParent(central_widget)
        self.left_scroll_area.hide()
        self.left_scroll_area.raise_()
        # ===== VEDANT CHANGE bridge_ui_left_overlay_parent END | 25-11-2026 10:44 =====

        # Keep floating VTK controls attached to the visible scroll viewport
        # so they remain on screen while the right panel scrolls.
        for _overlay_widget in (
            self.threeD_button,
            self.camera_floating_button,
            self.rotation_state_badge,
            self.view_top_button,
            self.view_left_button,
            self.view_right_button,
            getattr(self, 'view_digging_button', None),
        ):
            if _overlay_widget:
                _overlay_widget.setParent(self.right_scroll_area.viewport())
                _overlay_widget.raise_()

        # Position the overlay widgets once layout is computed
        QTimer.singleShot(50, self.update_3d_button_position)

        # Setup zoom and pan controls
        self.setup_zoom_controls()

        # Initial zoom display
        self.update_zoom_display()

        self.setup_scroll_behavior()

        # Apply the default mode so the initial UI matches the active dropdown state.
        self.set_mode(self.app_mode)

    def show_how_to_earn_dialog(self, event=None):
        msg = QMessageBox(self)
        msg.setWindowTitle("How to Earn")
        msg.setIcon(QMessageBox.Information)
        
        info_text = (
            "<h3>Want to earn more? 🌟</h3>"
            "<p>Here are a few ways to increase your earnings:</p>"
            "<ul>"
            "<li><b>Upload Designs:</b> Share your high-quality pavement and infrastructure designs.</li>"
            "<li><b>Contribute Materials:</b> Add custom materials to the directory.</li>"
            "<li><b>Complete Worksheets:</b> Finish required worksheets accurately and efficiently.</li>"
            "<li><b>Collaborate:</b> Invite and assist your buddies.</li>"
            "</ul>"
            "<p><i>Keep building and watch your earnings grow!</i></p>"
        )
        msg.setText(info_text)
        msg.setStyleSheet("""
            QMessageBox {
                background-color: white;
            }
            QLabel {
                font-size: 14px;
                color: #333333;
            }
            QPushButton {
                background-color: #66bb6a;
                color: white;
                border: none;
                border-radius: 4px;
                padding: 6px 20px;
                font-weight: bold;
                min-width: 80px;
            }
            QPushButton:hover {
                background-color: #4CAF50;
            }
        """)
        msg.exec_()

# ================ Aniket Added 19-05-2026: Expanding Road Dialog =====================
    def open_expanding_road_dialog(self, *args):
        if not getattr(self, "current_worksheet_name", None):
            QMessageBox.warning(self, "No Worksheet", "Please open a worksheet first.")
            return
        dialog = ExpandingRoadDialog(self)
        dialog.exec_()

# ==============================================================================================
    # ===== VEDANT CHANGE bridge_ui_titlebar_and_left_panel_helpers START | 25-11-2026 10:44 add titlebar drag, UserProfileCard info update, and slide-over toggle_left_panel =====
    def _tb_mouse_press(self, event):
        if event.button() == Qt.LeftButton:
            self._drag_pos = event.globalPos() - self.frameGeometry().topLeft()

    def _tb_mouse_move(self, event):
        if event.buttons() == Qt.LeftButton and getattr(self, '_drag_pos', None):
            self.move(event.globalPos() - self._drag_pos)

    def toggle_left_panel(self):
        """Smoothly slide overlay left panel in or out over the middle section."""
        if not hasattr(self, 'left_scroll_area') or self.left_scroll_area is None:
            return

        anchor = getattr(self, 'body_widget', None) or getattr(self, 'content_widget', None)
        if anchor is None:
            return
        content_rect = anchor.geometry()
        panel_width = self.left_scroll_area.width() if self.left_scroll_area.width() > 0 else 410
        is_open = self.left_scroll_area.isVisible() and self.left_scroll_area.x() >= content_rect.left()

        if hasattr(self, '_left_panel_anim') and self._left_panel_anim is not None:
            try:
                self._left_panel_anim.stop()
            except Exception:
                pass

        self._left_panel_anim = QPropertyAnimation(self.left_scroll_area, b"geometry")
        self._left_panel_anim.setDuration(260)
        self._left_panel_anim.setEasingCurve(QEasingCurve.OutCubic)

        if is_open:
            start_rect = self.left_scroll_area.geometry()
            end_rect = QRect(content_rect.left() - panel_width, content_rect.top(), panel_width, content_rect.height())
            self._left_panel_anim.setStartValue(start_rect)
            self._left_panel_anim.setEndValue(end_rect)

            def on_collapse_done():
                self.left_scroll_area.hide()
                if hasattr(self, 'left_panel_toggle_btn'):
                    self.left_panel_toggle_btn.setText("▶")
                    self.left_panel_toggle_btn.setToolTip("Open Left Panel")

            self._left_panel_anim.finished.connect(on_collapse_done)
            self._left_panel_anim.start()
            if hasattr(self, 'left_panel_toggle_btn'):
                self.left_panel_toggle_btn.setText("▶")
                self.left_panel_toggle_btn.setToolTip("Open Left Panel")
        else:
            self.left_scroll_area.show()
            self.left_scroll_area.raise_()
            if hasattr(self, 'left_section') and self.left_section:
                self.left_section.setVisible(True)

            start_rect = QRect(content_rect.left() - panel_width, content_rect.top(), panel_width, content_rect.height())
            end_rect = QRect(content_rect.left(), content_rect.top(), panel_width, content_rect.height())

            self.left_scroll_area.setGeometry(start_rect)
            self._left_panel_anim.setStartValue(start_rect)
            self._left_panel_anim.setEndValue(end_rect)

            def on_expand_done():
                self.left_scroll_area.setGeometry(end_rect)
                self.left_scroll_area.raise_()
                if hasattr(self, 'left_panel_toggle_btn'):
                    self.left_panel_toggle_btn.setText("◀")
                    self.left_panel_toggle_btn.setToolTip("Collapse Left Panel")

            self._left_panel_anim.finished.connect(on_expand_done)
            self._left_panel_anim.start()
            if hasattr(self, 'left_panel_toggle_btn'):
                self.left_panel_toggle_btn.setText("◀")
                self.left_panel_toggle_btn.setToolTip("Collapse Left Panel")

    def update_user_info(self, full_name):
        """Updates avatar button and profile card with user data."""
        if not full_name:
            full_name = "Guest"

        parts = full_name.strip().split()
        initials = (parts[0][0] + (parts[1][0] if len(parts) > 1 else "")).upper() if parts else "G"

        if hasattr(self, 'user_menu_btn'):
            self.user_menu_btn.setText(initials)
            self.user_menu_btn.setToolTip(f"Logged in as: {full_name}")

        email, expiry_str = "N/A", "N/A"
        try:
            if hasattr(self, 'current_user_id') and self.current_user_id:
                config_path = os.path.join(r"C:\D_Tool\user", str(self.current_user_id), "user_config.txt")
                if os.path.exists(config_path):
                    import json as _json
                    with open(config_path, 'r', encoding='utf-8') as f:
                        cfg = _json.load(f)
                    email = cfg.get("email", "N/A")
                    last_login = cfg.get("last_login", "")
                    remaining = int(cfg.get("remaining_days", 0))
                    if last_login:
                        login_dt = datetime.fromisoformat(last_login)
                        expiry_dt = login_dt + timedelta(days=remaining)
                        expiry_str = expiry_dt.strftime("%d %b %Y")
        except Exception as e:
            print(f"[UserCard] Could not load user config: {e}")

        if hasattr(self, 'user_profile_card'):
            self.user_profile_card.update_info(full_name, email, expiry_str)
    # ===== VEDANT CHANGE bridge_ui_titlebar_and_left_panel_helpers END | 25-11-2026 10:44 =====

    def set_mode(self, mode_name):
        self.app_mode = mode_name
        # ===== VEDANT CHANGE measurement_mode_only START | 19-09-2026 =====
        # Hide measurement annotations outside Measurement without deleting results.
        protected = list(getattr(self, 'baseline_actors', []))
        protected.extend(getattr(self, name, None) for name in
                         ('zero_start_actor', 'zero_end_actor', 'zero_line_actor'))
        for actor in getattr(self, 'measurement_actors', []):
            if actor in protected:
                continue
            if mode_name == 'Measurement':
                if hasattr(actor, '_measurement_mode_visibility'):
                    actor.SetVisibility(actor._measurement_mode_visibility)
                    del actor._measurement_mode_visibility
            else:
                if not hasattr(actor, '_measurement_mode_visibility'):
                    actor._measurement_mode_visibility = actor.GetVisibility()
                actor.VisibilityOff()
        # ===== VEDANT CHANGE measurement_mode_only END | 19-09-2026 =====
        # ===== VEDANT CHANGE baseline_mode_display START | 19-09-2026 =====
        # Switch existing design baselines between planes and measurement points.
        if hasattr(self, '_update_baseline_display_mode'):
            self._update_baseline_display_mode(mode_name)
        # ===== VEDANT CHANGE baseline_mode_display END | 19-09-2026 =====
        if hasattr(self, 'mode_banner'):
            self.mode_banner.setText(f"Current Mode: {mode_name}")
            if getattr(self, 'current_worksheet_name', None):
                self.mode_banner.setVisible(True)
            else:
                self.mode_banner.setVisible(False)

        # Keep the mode dropdown in sync with the active mode.
        if hasattr(self, 'mode_actions'):
            for name, action in self.mode_actions.items():
                action.setChecked(name == mode_name)

        # Centralize mode-specific visibility rules for a user-friendly layout.
        show_measurement_panel = mode_name == "Measurement"

        if hasattr(self, 'scale_section') and self.scale_section:
            self.scale_section.setVisible(False)
        if hasattr(self, 'bottom_section') and self.bottom_section:
            if mode_name != "Design":
                self.bottom_section.setVisible(False)
        if hasattr(self, 'main_measurement_section') and self.main_measurement_section:
            self.main_measurement_section.setVisible(show_measurement_panel)

        # Refresh C & T button states across all 2D layer rows
        self._refresh_ct_button_states()

    def _refresh_ct_button_states(self):
        """Enable/disable C & T buttons in all 2D layer rows based on current app_mode.
        Only 'Comparison' mode enables C & T buttons; all other modes disable them."""
        if not hasattr(self, 'two_D_layers_layout') or self.two_D_layers_layout is None:
            return
        enabled = (getattr(self, 'app_mode', 'Design') == "Comparison")

        # ── C button styles (Green / Emerald) ──────────────────────────────
        c_disabled_style = """
            QPushButton {
                border-radius: 13px;
                border: 1px solid #b0c8b0;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #d8e8d8, stop:0.5 #c8dcc8, stop:1 #b8ccb8);
                color: #99aa99;
                font-weight: bold;
                font-size: 11px;
            }
        """
        c_enabled_style = """
            QPushButton {
                border-radius: 13px;
                border: 1px solid #2e7d32;
                border-top: 1px solid #66bb6a;
                border-left: 1px solid #66bb6a;
                border-right: 1px solid #1b5e20;
                border-bottom: 2px solid #1b5e20;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #81c784, stop:0.3 #66bb6a, stop:0.5 #4caf50, stop:1 #388e3c);
                color: white;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #a5d6a7, stop:0.3 #81c784, stop:0.5 #66bb6a, stop:1 #4caf50);
                border: 1px solid #43a047;
                border-bottom: 2px solid #2e7d32;
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #2e7d32, stop:0.5 #388e3c, stop:1 #4caf50);
                border: 1px solid #1b5e20;
                border-top: 2px solid #1b5e20;
                padding-top: 1px;
            }
        """

        # ── T button styles (Purple / Violet) ──────────────────────────────
        t_disabled_style = """
            QPushButton {
                border-radius: 13px;
                border: 1px solid #c0b0d0;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #e0d8e8, stop:0.5 #d4c8dc, stop:1 #c8b8d0);
                color: #aa99bb;
                font-weight: bold;
                font-size: 11px;
            }
        """
        t_enabled_style = """
            QPushButton {
                border-radius: 13px;
                border: 1px solid #6a1b9a;
                border-top: 1px solid #ba68c8;
                border-left: 1px solid #ba68c8;
                border-right: 1px solid #4a148c;
                border-bottom: 2px solid #4a148c;
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #ce93d8, stop:0.3 #ba68c8, stop:0.5 #ab47bc, stop:1 #8e24aa);
                color: white;
                font-weight: bold;
                font-size: 11px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #e1bee7, stop:0.3 #ce93d8, stop:0.5 #ba68c8, stop:1 #ab47bc);
                border: 1px solid #9c27b0;
                border-bottom: 2px solid #7b1fa2;
            }
            QPushButton:pressed {
                background: qlineargradient(x1:0, y1:0, x2:0, y2:1,
                    stop:0 #6a1b9a, stop:0.5 #7b1fa2, stop:1 #9c27b0);
                border: 1px solid #4a148c;
                border-top: 2px solid #4a148c;
                padding-top: 1px;
            }
        """

        for i in range(self.two_D_layers_layout.count()):
            item = self.two_D_layers_layout.itemAt(i)
            if not item or not item.widget():
                continue
            # Each item is a container_widget holding row_widget + optional slider_row
            container_widget = item.widget()
            container_layout = container_widget.layout()
            if container_layout is None:
                continue
            # Traverse container children to find the row_widget (first child)
            for ci in range(container_layout.count()):
                c_item = container_layout.itemAt(ci)
                if not c_item or not c_item.widget():
                    continue
                child_widget = c_item.widget()
                row_layout = child_widget.layout()
                if row_layout is None:
                    continue
                # Look for C and T buttons in this sub-widget
                c_btn = None
                t_btn = None
                for j in range(row_layout.count()):
                    btn_item = row_layout.itemAt(j)
                    if btn_item and btn_item.widget():
                        w = btn_item.widget()
                        if isinstance(w, QPushButton):
                            if w.text() == "C":
                                c_btn = w
                            elif w.text() == "T":
                                t_btn = w
                # Apply C button state
                if c_btn is not None:
                    c_btn.setEnabled(enabled)
                    if not enabled:
                        # Leaving Comparison mode: reset compare_active, use disabled style
                        c_btn.setProperty("compare_active", False)
                        c_btn.setStyleSheet(c_disabled_style)
                        c_btn.setCursor(Qt.ForbiddenCursor)
                    else:
                        # Entering Comparison mode: use enabled style (not active yet)
                        c_btn.setStyleSheet(c_enabled_style)
                        c_btn.setCursor(Qt.PointingHandCursor)
                # Apply T button state
                if t_btn is not None:
                    if not enabled:
                        # Leaving Comparison mode: always disable T, hide slider
                        t_btn.setEnabled(False)
                        t_btn.setStyleSheet(t_disabled_style)
                        t_btn.setCursor(Qt.ForbiddenCursor)
                        t_btn.setProperty("slider_open", False)
                        # Hide any open slider rows (second child in container)
                        for sci in range(container_layout.count()):
                            sc_item = container_layout.itemAt(sci)
                            if sc_item and sc_item.widget() and sc_item.widget() is not child_widget:
                                sc_item.widget().setVisible(False)
                    else:
                        # In Comparison mode: T is only enabled after C is pressed
                        c_is_active = bool(c_btn.property("compare_active")) if c_btn else False
                        t_btn.setEnabled(c_is_active)
                        t_btn.setStyleSheet(t_enabled_style if c_is_active else t_disabled_style)
                        t_btn.setCursor(Qt.PointingHandCursor if c_is_active else Qt.ForbiddenCursor)

                        

    def create_progress_bar(self):
        """Create and configure the progress bar widget"""
        from utils import resource_path
        import os
        logo_path = resource_path(os.path.join("data", "3D Bharat logo.png"))
        self.progress_bar = RectangularProgressWindow(logo_path)
        
        # Center on screen precisely
        screen_geometry = QApplication.desktop().screenGeometry()
        x = (screen_geometry.width() - self.progress_bar.width()) // 2
        y = (screen_geometry.height() - self.progress_bar.height()) // 2
        self.progress_bar.move(x, y)

    def show_progress_bar(self, file_path=None):
        """Show and position the progress bar"""
        if file_path:
            file_name = os.path.basename(file_path)
            # Get and format file size
            try:
                file_size_bytes = os.path.getsize(file_path)
                if file_size_bytes < 1024 * 1024: # Less than 1 MB
                    size_str = f"{file_size_bytes/1024:.1f} KB"
                elif file_size_bytes < 1024 * 1024 * 1024: # Less than 1 GB
                    size_str = f"{file_size_bytes/(1024*1024):.1f} MB"
                else: # GB or more
                    size_str = f"{file_size_bytes/(1024*1024*1024):.1f} GB"
            except:
                size_str = "Unknown"
            
            self.progress_bar.set_file_info(f"File: {file_name}", f"Size: {size_str}")
        
        self.progress_bar.set_progress(0)
        self.progress_bar.show()
        QApplication.processEvents() # Force UI update

    def update_progress(self, value, message=None):
        """Update progress bar value and optionally the message"""
        self.progress_bar.set_progress(value)
        if message:
            self.progress_bar.set_loading_message(message)
        QApplication.processEvents() # Ensure UI updates

    def hide_progress_bar(self):
        """Hide the progress bar with a smooth fade-out"""
        self.progress_bar.hide()
        self.progress_bar.set_progress(0)

    def toggle_line_section(self):
        """Toggle visibility of the line section"""
        if self.line_content_widget.isVisible():
            # Collapse the section
            self.line_content_widget.hide()
            self.collapse_button.setText("▶")
            self.collapse_button.setToolTip("Open Line Section")
            # Hide undo/redo buttons
            self.undo_button.hide()
            self.redo_button.hide()
            # Set fixed width for collapsed state
            self.line_section.setFixedWidth(80)
            # Update the layout to remove space for hidden buttons
            self.header_container.layout().setContentsMargins(0, 5, 0, 5)
        else:
            # Expand the section
            self.line_content_widget.show()
            self.collapse_button.setText("◀")
            self.collapse_button.setToolTip("Close Line Section")
            # Show undo/redo buttons
            self.undo_button.show()
            self.redo_button.show()
            # Aniket updated 05-05-2026: Set fixed width to match new expanded size
            self.line_section.setFixedWidth(320)

        # Force layout update
        self.header_container.updateGeometry()
        self.line_section.updateGeometry()
        QApplication.processEvents()  # Force immediate UI update
        self.canvas.draw()

    def setup_zoom_controls(self):
        """Connect zoom controls to their functions"""
        self.zoom_in_button.clicked.connect(self.zoom_in_simple)
        self.zoom_out_button.clicked.connect(self.zoom_out_simple)
        self.reset_zoom_button.clicked.connect(self.reset_zoom_simple)
        self.zoom_slider.valueChanged.connect(self.zoom_slider_changed_simple)
        
        # Pan controls
        self.pan_left_button.clicked.connect(self.pan_left_simple)
        self.pan_right_button.clicked.connect(self.pan_right_simple)
        self.pan_up_button.clicked.connect(self.pan_up_simple)
        self.pan_down_button.clicked.connect(self.pan_down_simple)
        
        # Set up mouse wheel zoom
        self.canvas.mpl_connect('scroll_event', self.on_mouse_wheel_simple)
        
        # Initialize zoom state
        self.current_zoom = 100  # 100%
        self.original_xlim = (0, self.total_distance)
        self.original_ylim = (-3, 3)

        self.autofit_button.clicked.connect(self.autofit_graph_simple)

    def zoom_in_simple(self):
        """Zoom in by 20%"""
        self.current_zoom = min(500, self.current_zoom * 1.2)  # Cap at 500%
        self.apply_zoom()
        self.update_zoom_display()

    def zoom_out_simple(self):
        """Zoom out by 20%"""
        self.current_zoom = max(10, self.current_zoom / 1.2)  # Minimum 10%
        self.apply_zoom()
        self.update_zoom_display()

    def reset_zoom_simple(self):
        """Reset zoom to original view"""
        self.current_zoom = 100
        self.ax.set_xlim(self.original_xlim)
        self.ax.set_ylim(self.original_ylim)
        self.zoom_slider.setValue(100)
        self.update_zoom_display()
        self.canvas.draw()

    def zoom_slider_changed_simple(self, value):
        """Handle zoom slider changes"""
        self.current_zoom = value
        self.apply_zoom()
        self.update_zoom_display()

    def apply_zoom(self):
        """Apply the current zoom level to the graph - Zoom relative to visible left"""
        current_xlim = self.ax.get_xlim()
        current_left = current_xlim[0]  # Get current left position
        
        # Calculate new range based on zoom level
        original_range = self.original_xlim[1] - self.original_xlim[0]
        new_range = original_range * (100 / self.current_zoom)
        
        # Keep the current left position fixed, adjust right based on zoom
        new_xlim = (current_left, current_left + new_range)
        
        # Apply new limits
        self.ax.set_xlim(new_xlim)
        
        # Keep y-axis at original scale for now
        self.ax.set_ylim(self.original_ylim)
        
        self.canvas.draw()

    def update_zoom_display(self):
        """Update zoom label"""
        self.zoom_label.setText(f"{int(self.current_zoom)}%")

    def on_mouse_wheel_simple(self, event):
        """Mouse wheel zoom - simpler version"""
        if event.inaxes != self.ax:
            return
        
        # Try to detect Ctrl - check both string and Qt modifiers
        ctrl_pressed = False
        
        # Check event.key (matplotlib's representation)
        if event.key and isinstance(event.key, str) and 'control' in event.key.lower():
            ctrl_pressed = True
        
        # Check Qt modifiers if available
        if not ctrl_pressed and hasattr(event, 'guiEvent') and event.guiEvent:
            from PyQt5.QtCore import Qt
            if event.guiEvent.modifiers() & Qt.ControlModifier:
                ctrl_pressed = True
        
        # If Ctrl is pressed, zoom
        if ctrl_pressed:
            if event.button == 'up':
                self.zoom_in_simple()
            elif event.button == 'down':
                self.zoom_out_simple()

    def pan_left_simple(self):
        """Pan graph to the left, but not beyond 0"""
        current_xlim = self.ax.get_xlim()
        
        # Calculate pan amount (10% of current width)
        pan_amount = (current_xlim[1] - current_xlim[0]) * 0.1
        
        # Calculate new left position
        new_left = current_xlim[0] - pan_amount
        
        # Don't go below 0
        if new_left < 0:
            new_left = 0
        
        # Calculate new right position
        new_right = current_xlim[1] - (current_xlim[0] - new_left)
        
        self.ax.set_xlim(new_left, new_right)
        self.canvas.draw()

    def pan_right_simple(self):
        """Pan graph to the right"""
        current_xlim = self.ax.get_xlim()
        pan_amount = (current_xlim[1] - current_xlim[0]) * 0.1
        self.ax.set_xlim(current_xlim[0] + pan_amount, current_xlim[1] + pan_amount)
        self.canvas.draw()

    def pan_up_simple(self):
        """Pan graph up"""
        current_ylim = self.ax.get_ylim()
        pan_amount = (current_ylim[1] - current_ylim[0]) * 0.1
        self.ax.set_ylim(current_ylim[0] + pan_amount, current_ylim[1] + pan_amount)
        self.canvas.draw()

    def pan_down_simple(self):
        """Pan graph down"""
        current_ylim = self.ax.get_ylim()
        pan_amount = (current_ylim[1] - current_ylim[0]) * 0.1
        self.ax.set_ylim(current_ylim[0] - pan_amount, current_ylim[1] - pan_amount)
        self.canvas.draw()

    def autofit_graph_simple(self):
        """Auto-fit the graph to show all lines"""
        try:
            # Get all line data
            all_x = []
            all_y = []
            
            # Check each line type for data
            for line_type, data in self.line_types.items():
                for polyline in data['polylines']:
                    if polyline and len(polyline) > 0:
                        xs = [p[0] for p in polyline]
                        ys = [p[1] for p in polyline]
                        all_x.extend(xs)
                        all_y.extend(ys)
            
            if all_x and all_y:
                # Calculate bounds with minimal asymmetric padding so plot hugs the data
                x_min, x_max = min(all_x), max(all_x)
                y_min, y_max = min(all_y), max(all_y)

                # Protect against zero ranges
                x_range = x_max - x_min
                if x_range <= 0:
                    x_range = 1.0
                y_range = y_max - y_min
                if y_range <= 0:
                    y_range = 1.0

                # Use very small padding (1% left, 0.5% right) to avoid large empty areas
                left_padding = x_range * 0.01
                right_padding = x_range * 0.005
                y_padding = y_range * 0.02

                # Apply new bounds (right edge slightly tighter)
                self.ax.set_xlim(x_min - left_padding, x_max + right_padding)
                self.ax.set_ylim(y_min - y_padding, y_max + y_padding)

                # Reduce extra white space around the axes
                try:
                    self.figure.tight_layout(pad=0.2)
                except Exception:
                    pass
                
                # Update zoom display
                visible_range = (x_max + right_padding) - (x_min - left_padding)
                self.current_zoom = (self.original_xlim[1] / visible_range) * 100
                self.update_zoom_display()
                self.zoom_slider.setValue(int(self.current_zoom))
                
                self.canvas.draw()
                self.message_text.append("Graph auto-fitted to show all data.")
            else:
                self.message_text.append("No data available for auto-fit.")
        except Exception as e:
            self.message_text.append(f"Auto-fit error: {str(e)}")

# =============================================================================
    def _ensure_layer_panel_state(self):
        if not hasattr(self, 'layer_panel_buttons'):
            self.layer_panel_buttons = []
        if not hasattr(self, 'active_layer_highlight_name'):
            self.active_layer_highlight_name = None
        if not hasattr(self, 'active_layer_highlight_subfolder'):
            self.active_layer_highlight_subfolder = None
        if not hasattr(self, 'linked_design_layer_highlight_name'):
            self.linked_design_layer_highlight_name = None

    def _build_layer_button_style(self, is_construction_or_material=False, is_selected=False):
        text_color = "#E65100" if is_construction_or_material else "#0D47A1"
        border_color = "#FB8C00" if is_construction_or_material else "#1976D2"
        hover_bg = "#FFE0B2" if is_construction_or_material else "#BBDEFB"
        selected_bg = "#F6D8A8" if is_construction_or_material else "#D6E7FF"

        base_bg = selected_bg if is_selected else "rgba(255, 255, 255, 0.9)"
        left_border = "6px" if is_selected else "4px"

        return f"""
            QPushButton {{
                text-align: left;
                padding: 8px 12px;
                background-color: {base_bg};
                border-radius: 8px;
                margin: 3px 8px;
                font-size: 13px;
                color: {text_color};
                border: None;
                border-left: {left_border} solid {border_color};
                font-weight: {'bold' if is_selected else 'normal'};
            }}
            QPushButton:hover {{
                background-color: {hover_bg};
            }}
        """

    def _apply_layer_button_style(self, button, is_selected=False):
        is_construction_or_material = bool(button.property("is_construction_or_material"))
        button.setStyleSheet(self._build_layer_button_style(is_construction_or_material, is_selected))
        button.setProperty("is_panel_selected", bool(is_selected))

    def set_layer_panel_highlight(self, active_layer_name=None, active_subfolder=None, linked_design_layer_name=None):
        self._ensure_layer_panel_state()
        self.active_layer_highlight_name = active_layer_name
        self.active_layer_highlight_subfolder = (str(active_subfolder).lower() if active_subfolder else None)
        self.linked_design_layer_highlight_name = linked_design_layer_name
        self._refresh_layer_panel_highlight()

    def _refresh_layer_panel_highlight(self):
        self._ensure_layer_panel_state()

        if not self.layer_panel_buttons:
            return

        active_name = str(self.active_layer_highlight_name or "")
        active_subfolder = str(self.active_layer_highlight_subfolder or "").lower()
        linked_design_name = str(self.linked_design_layer_highlight_name or "")

        alive_buttons = []
        for button in self.layer_panel_buttons:
            if button is None:
                continue

            btn_name = str(button.property("layer_name") or "")
            btn_subfolder = str(button.property("subfolder") or "").lower()
            btn_dimension = str(button.property("dimension") or "")

            is_selected = False
            if btn_name == active_name and (not active_subfolder or btn_subfolder == active_subfolder):
                is_selected = True

            if linked_design_name and btn_name == linked_design_name and btn_subfolder == "designs" and btn_dimension == "2D":
                is_selected = True

            self._apply_layer_button_style(button, is_selected=is_selected)
            alive_buttons.append(button)

        self.layer_panel_buttons = alive_buttons

    def clear_layer_panel_button_registry(self, dimension=None):
        self._ensure_layer_panel_state()
        if dimension is None:
            self.layer_panel_buttons = []
            return

        dim_u = str(dimension).upper()
        self.layer_panel_buttons = [
            btn for btn in self.layer_panel_buttons
            if str(btn.property("dimension") or "") != dim_u
        ]

    def add_layer_to_panel(self, layer_name: str, dimension: str, full_path: str = None, subfolder: str = None):
        """
        Adds a layer label to the correct panel (3D or 2D Layers).
        Used for both worksheet initial layers and design layers.
        For 2D layers, always uses the row-with-actions format (W1 prefix + Eye/C/T buttons)
        to keep the 2D panel consistent before and after visualization.
        """
        self._ensure_layer_panel_state()

        if str(dimension).strip().upper() == "2D":
            # Always use the row-with-actions (Image 2) format for 2D layers.
            # Build a ws_id from the current worksheet name when available.
            ws_name = getattr(self, 'current_worksheet_name', None)
            if ws_name:
                ws_id = f"W1"
            else:
                ws_id = "W1"
            display_name = f"{ws_id} - {layer_name}"

            # Build a minimal ws dict so toggle_eye can open the layer if needed.
            ws_data = None
            if hasattr(self, 'current_worksheet_data') and self.current_worksheet_data:
                ws_data = {
                    "id": ws_id,
                    "data": {
                        "worksheet_data": self.current_worksheet_data,
                        "folder_path": full_path.replace(
                            f"/{subfolder}/{layer_name}", ""
                        ).replace(
                            f"\\{subfolder}\\{layer_name}", ""
                        ) if full_path and subfolder else "",
                    }
                }

            if hasattr(self, 'add_layer_with_actions_to_2d_panel'):
                self.add_layer_with_actions_to_2d_panel(
                    display_name,
                    "2D",
                    full_path,
                    subfolder or "designs",
                    layer_name,
                    ws_data
                )
            return

        # --- 3D layers keep the existing pill-button style ---
        label = QPushButton(f"• {layer_name}")
        label.setCursor(Qt.PointingHandCursor)
        label.setProperty("layer_name", str(layer_name))
        label.setProperty("subfolder", str(subfolder or ""))
        label.setProperty("dimension", "3D")
        label.setProperty("is_construction_or_material", False)
        self._apply_layer_button_style(label, is_selected=False)
        label.setToolTip(f"3D Layer: {layer_name}")

        if full_path and subfolder and hasattr(self, 'switch_to_layer_from_panel'):
            label.clicked.connect(lambda checked=False, ln=layer_name, p=full_path, s=subfolder: self.switch_to_layer_from_panel(ln, p, s))

        if self.three_D_layers_layout:
            self.three_D_layers_layout.insertWidget(self.three_D_layers_layout.count() - 1, label)

        self.layer_panel_buttons.append(label)
        self._refresh_layer_panel_highlight()


 # ==================================================================================================================================
# Define function for the Load Point Cloud Data File & Start Measurements Buttons:
    def create_file_load_section(self):
        self.file_load_group = QGroupBox("File Load") # Section Name
        self.file_load_layout = QVBoxLayout()

        # Remove margins and spacing to minimize empty space
        self.file_load_layout.setContentsMargins(5, 5, 5, 5) 
        self.file_load_layout.setSpacing(3)
        
        self.start_button = QPushButton("Start Measurement") # Button for the start Measurements
        
        # self.start_button.setEnabled(False)
        
        self.file_load_layout.addWidget(self.start_button)

        self.file_load_group.setLayout(self.file_load_layout)

        self.main_measurement_layout.addWidget(self.file_load_group)

        self.file_load_group.setStyleSheet("""
            QGroupBox {
            border: 1px solid gray;
            border-radius: 5px;
            margin-top: 0.5em;
            }
            QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 3px;
            }
            """)

    def handle_point_cloud_update(self):
        loader = getattr(self, "load_point_cloud", None)
        if not callable(loader):
            QMessageBox.information(self, "Point Cloud", "Point cloud loading is not available in this view.")
            return

        loader()

        file_path = getattr(self, "loaded_file_path", "")
        if file_path:
            basename = os.path.basename(file_path)
            # Update the new bottom Point Cloud File section
            if hasattr(self, 'pc_file_display'):
                self.pc_file_display.setText(basename)
            if hasattr(self, 'pc_file_group'):
                self.pc_file_group.setVisible(True)
        else:
            if hasattr(self, 'pc_file_display'):
                self.pc_file_display.setText("")
        
# ==================================================================================================================================
# Define function for Measurement Section:
    def create_measurement_section(self):
        self.measurement_group = QGroupBox("Measurement") # Section Name
        self.measurement_layout = QVBoxLayout()

        self.measurement_layout.setContentsMargins(5, 5, 5, 5)
        
        # Add metrics selection dropdown at the top
        self.metrics_group = QGroupBox("Measurement Metrics")
        metrics_layout = QHBoxLayout()
        self.metrics_group.setFixedHeight(70)
        self.metrics_group.setFixedWidth(230)
        
        self.metrics_combo = QComboBox()
        self.metrics_combo.addItems(["Meter", "Centimeter", "Millimeter"])
        self.metrics_combo.currentTextChanged.connect(self.update_measurement_metrics)
        
        metrics_layout.addWidget(QLabel("Units:"))
        metrics_layout.addWidget(self.metrics_combo)
        self.metrics_group.setLayout(metrics_layout)
        self.measurement_layout.addWidget(self.metrics_group)

        # Create a container widget for measurement buttons that will be shown/hidden
        self.measurement_buttons_container = QWidget()
        self.measurement_buttons_layout = QVBoxLayout()
        self.measurement_buttons_container.setLayout(self.measurement_buttons_layout)
        
        # Measurement buttons
        self.line_button = QPushButton("Line")  # New Line button
        self.line_menu = QMenu()  # Create dropdown menu
        self.vertical_line_action = QAction("Vertical Line", self)  # Vertical line option
        self.horizontal_line_action = QAction("Horizontal Line", self)  # Horizontal line option
        self.measurement_line_action = QAction("Measurement Line", self)
        self.presized_button = QPushButton("Presized")
        self.presized_button.setVisible(False)  # Start hidde
        self.line_menu.addAction(self.vertical_line_action)
        self.line_menu.addAction(self.horizontal_line_action)
        self.line_menu.addAction(self.measurement_line_action)
        self.line_button.setMenu(self.line_menu)  # Attach menu to button

        self.round_pillar_polygon_button = QPushButton("Round Pillar Polygon")
        self.polygon_button = QPushButton("Polygon") # Polygon button to measure a surface area of uneven structure land, angles, and Distances
        
        # Add Complete Polygon button (initially hidden
        self.complete_polygon_button = QPushButton("Complete Polygon")
        self.complete_polygon_button.setVisible(False)  # Start hidden
        self.pillar_dimension = QPushButton("Pillar Dimensions") 

        self.cut_hill_button = QPushButton("Cut Hill")
        self.excavate_button = QPushButton("Excavate and Remove")
        self.excavate_button.setStyleSheet("""
            QPushButton {
                background-color: #DC3545;  /* Red color for destructive action */
                color: white;
                border: none;
                padding: 10px;
                border-radius: 5px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #C82333;  /* Darker red on hover */
            }
            QPushButton:pressed {
                background-color: #BD2130;  /* Even darker when pressed */
            }
        """)
        self.excavate_button.setVisible(False)

        self.Ohe_angle_button = QPushButton("OHE Pole Angle with Rail")
        self.defect_angle_button = QPushButton("Angle of Defect")        
        self.all_angle_button = QPushButton("Angle")        

        self.elivation_btn_catenary_raillevel_button = QPushButton("Distance between Catenary Wire to Rail")
        self.elivation_btn_contact_raillevel_button = QPushButton("Distance between Contact Wire to Rail")

        self.elivation_btn_catenary_contact_button = QPushButton("Distance between Contact and Catenary")
        
        self.elivation_btn_catenary_contact_menu = QMenu()  # Create dropdown menu
        self.contact_action = QAction("Contact Points", self) 
        self.catenary_action = QAction("Catenary Points", self)  
        self.elivation_btn_catenary_contact_menu.addAction(self.contact_action)
        self.elivation_btn_catenary_contact_menu.addAction(self.catenary_action)
        self.elivation_btn_catenary_contact_button.setMenu(self.elivation_btn_catenary_contact_menu)
        
        # Add Complete Eclipse button (initially hidden)
        self.complete_curve_button = QPushButton("Complete Curve")
        self.complete_curve_button.setVisible(False) 

        self.baseline_button = QPushButton("Baseline")
        self.inclination_button = QPushButton("Inclination Angle")

        crop_button_row = QHBoxLayout()
        self.crop_button = QPushButton("Crop Selected Area")
        crop_button_row.addWidget(self.crop_button)
        
        self.save_crop_button = QPushButton("Save Cropped Data")
        self.save_crop_button.setEnabled(False)
        crop_button_row.addWidget(self.save_crop_button)
        self.measurement_buttons_layout.addLayout(crop_button_row)

        # Checkboxes
        self.height_check = QCheckBox("Height") # Checkbox for the height measurement
        self.height_input = QLineEdit()
        self.height_input.setPlaceholderText("Enter the height in meters")
        self.height_input.setValidator(QDoubleValidator(0.1, 100.0, 2))
        self.height_input.setVisible(False)

        self.depth_check = QCheckBox("Depth") # Checkbox for depth measurement
        self.depth_input = QLineEdit()
        self.depth_input.setPlaceholderText("Enter the depth in meters")
        self.depth_input.setValidator(QDoubleValidator(0.1, 100.0, 2))
        self.depth_input.setVisible(False)

        self.volume_check = QCheckBox("Volume")

        self.height_check.toggled.connect(lambda: self.depth_check.setChecked(False) if self.height_check.isChecked() else None)
        self.depth_check.toggled.connect(lambda: self.height_check.setChecked(False) if self.depth_check.isChecked() else None)
        
        # Add all buttons to layout
        self.measurement_buttons_layout.addWidget(self.line_button)
        self.measurement_buttons_layout.addWidget(self.presized_button)
        self.measurement_buttons_layout.addWidget(self.polygon_button)
        self.measurement_buttons_layout.addWidget(self.complete_polygon_button)  # Add complete button
        self.measurement_buttons_layout.addWidget(self.round_pillar_polygon_button)
        self.measurement_buttons_layout.addWidget(self.baseline_button)
        self.measurement_buttons_layout.addWidget(self.inclination_button)
        self.measurement_buttons_layout.addWidget(self.pillar_dimension)
        self.measurement_buttons_layout.addWidget(self.Ohe_angle_button)
        self.measurement_buttons_layout.addWidget(self.all_angle_button)    
        self.measurement_buttons_layout.addWidget(self.defect_angle_button)
        self.measurement_buttons_layout.addWidget(self.elivation_btn_catenary_raillevel_button)
        self.measurement_buttons_layout.addWidget(self.elivation_btn_contact_raillevel_button)
        self.measurement_buttons_layout.addWidget(self.complete_curve_button)  # Add complete button
        self.measurement_buttons_layout.addWidget(self.elivation_btn_catenary_contact_button)
        self.measurement_buttons_layout.addWidget(self.cut_hill_button)
        self.measurement_buttons_layout.addWidget(self.excavate_button)
        
        self.measurement_buttons_layout.addWidget(self.depth_check)
        self.measurement_buttons_layout.addWidget(self.depth_input)

        self.measurement_buttons_layout.addWidget(self.height_check)
        self.measurement_buttons_layout.addWidget(self.height_input)

        self.measurement_buttons_layout.addWidget(self.volume_check)

        # ========== (3) POLYGON-DIGGING CONNECTION ========== #
        # self.create_polygon_digging_connection_section()

        # Add the container to the main layout
        self.measurement_layout.addWidget(self.measurement_buttons_container)
        
        # Initially hide the measurement buttons
        self.measurement_buttons_container.setVisible(False)
        
        self.measurement_group.setLayout(self.measurement_layout)
        self.measurement_group.setEnabled(False)

        # Create a scroll area for the measurement section
        self.measurement_scroll = QScrollArea()
        self.measurement_scroll.setWidgetResizable(True)
        self.measurement_scroll.setWidget(self.measurement_group)
        self.measurement_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        
        # Set a fixed minimum height (e.g., 400 pixels)
        self.measurement_scroll.setMinimumHeight(200)
        self.main_measurement_layout.addWidget(self.measurement_scroll, stretch=3) 
        # self.main_measurement_layout.addWidget(self.measurement_group)

        self.measurement_group.setStyleSheet("""
            QGroupBox {
                border: 1px solid gray;
                border-radius: 5px;
                margin: 0.2em;
                margin-top: 0.5em;
                padding-left: 10px;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                left: 10px;
                padding: 0 3px;
            }
        """)

# ==================================================================================================================================
# Define function for the Output section:
    def create_action_section(self):
        self.action_group = QGroupBox("Action")
        self.action_layout = QVBoxLayout()
        
        # Remove margins and spacing to minimize empty space
        self.action_layout.setContentsMargins(8, 3, 5, 5) 
        self.action_layout.setSpacing(3)  # Increased spacing between checkboxes
        
        # Create checkboxes directly in the layout (no extra group box)
        self.measurement_check = QCheckBox("Measurement")
        self.measurement_check.setMinimumHeight(30)  # Set minimum height for each checkbox
        self.filling_check = QCheckBox("Filling")
        self.filling_check.setMinimumHeight(30)
        self.cutting_check = QCheckBox("Cutting")
        self.cutting_check.setMinimumHeight(30)
        self.extraction_check = QCheckBox("Extraction")
        self.extraction_check.setMinimumHeight(30)
        self.railway_measurement_check = QCheckBox("Railway Measurement")
        self.railway_measurement_check.setMinimumHeight(30)
        
        # Initially disable all checkboxes (will be enabled after Start Measurement)
        self.measurement_check.setEnabled(False)
        self.filling_check.setEnabled(False)
        self.cutting_check.setEnabled(False)
        self.extraction_check.setEnabled(False)
        self.railway_measurement_check.setEnabled(False)
        
        # Add checkboxes directly to the layout with proper spacing
        self.action_layout.addWidget(self.measurement_check)
        self.action_layout.addSpacing(3)  # Add extra spacing between checkboxes
        self.action_layout.addWidget(self.filling_check)
        self.action_layout.addSpacing(3)  # Add extra spacing between checkboxes
        self.action_layout.addWidget(self.cutting_check)
        self.action_layout.addSpacing(3)  # Add extra spacing between checkboxes
        self.action_layout.addWidget(self.extraction_check)
        self.action_layout.addSpacing(3)  # Add extra spacing between checkboxes
        self.action_layout.addWidget(self.railway_measurement_check)
        
        # ========== DIGGING POINT SECTION (TOP) ========== #
        self.digging_point_input = DiggingPointInput(self)
        self.action_layout.addWidget(self.digging_point_input)
        self.digging_point_input.setVisible(False)
        
        # ========== FINALIZE LAYOUT ========== #
        self.action_group.setLayout(self.action_layout)
        
        # Set fixed height for the action group (200 as requested)
        self.action_group.setFixedHeight(170)
        
        # Add attribute to store cropped data
        self.cropped_cloud = None
        
        # Add the action group directly to the left layout (no scroll area)
        self.main_measurement_layout.addWidget(self.action_group)

        self.action_group.setStyleSheet("""
            QGroupBox {
            border: 1px solid gray;
            border-radius: 5px;
            margin-top: 0.5em;
            }
            QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 3px;
            }
            """)
        
# ==================================================================================================================================   
# Define function for the Output section:
    def create_output_section(self):
        self.output_group = QGroupBox("Output") # Section Name
        self.output_layout = QVBoxLayout()

        # Remove margins and spacing to minimize empty space
        self.output_layout.setContentsMargins(5, 5, 5, 5) 
        self.output_layout.setSpacing(3)
        
        self.output_list = QListWidget()
        self.output_list.setMinimumHeight(150)

        self.output_list.setStyleSheet("""
            QListWidget {
                font-size: 17px;  /* Increase font size for output text */
                font-family: Bold;
            }
            QListWidget::item {
                padding: 5px;  /* Add padding for better readability */
            }
        """)
        
        # Add output list to the group
        self.output_layout.addWidget(self.output_list)
        
        # Create Report Button with dropdown menu
        self.save_layer_button = QPushButton("Save Layer")

        self.output_layout.addWidget(self.save_layer_button)
        
        self.output_group.setLayout(self.output_layout)
        self.main_measurement_layout.addWidget(self.output_group)

        self.output_group.setStyleSheet("""
            QGroupBox {
            border: 1px solid gray;
            border-radius: 5px;
            margin-top: 0.5em;
            }
            QGroupBox::title {
            subcontrol-origin: margin;
            left: 10px;
            padding: 0 3px;
            }
            """)
        
    def setup_scroll_behavior(self):
        """Setup proper scroll behavior for the right section.

        Floating overlay buttons (3D cube, camera, rotation badge, left-panel
        toggle) are parented to central_widget and positioned via mapTo().
        They only reposition on resizeEvent by default, so when the user
        scrolls the right_scroll_area the VTK container shifts but the overlays
        stay put — causing visual conflicts / drift.

        Fix: keep the 3D/camera overlays fixed to the VTK viewer; only the
        left drawer continues to use layout-based repositioning.
        """
        # ── Connect the main right scroll-area vertical bar ──────────────────
        if hasattr(self, 'right_scroll_area') and self.right_scroll_area:
            vsb = self.right_scroll_area.verticalScrollBar()
            if vsb:
                try:
                    vsb.valueChanged.disconnect(self._on_scroll_value_changed)
                except TypeError:
                    pass
            # Viewport event filter (for wheel-blocking logic — unchanged)
            self.right_scroll_area.viewport().installEventFilter(self)

        # ── Event filters for scale section widgets (unchanged) ───────────────
        if hasattr(self, 'scale_section') and self.scale_section:
            self.scale_section.installEventFilter(self)
        if hasattr(self, 'volume_slider') and self.volume_slider:
            self.volume_slider.installEventFilter(self)
        if hasattr(self, 'scale_canvas') and self.scale_canvas:
            self.scale_canvas.installEventFilter(self)

    def _on_scroll_value_changed(self, _value):
        """Scroll handler intentionally left empty for the fixed VTK overlays."""
        return

    def _reposition_all_overlays(self):
        """Reposition every floating overlay so they stay locked to the viewer
        after a scroll event. Called via the debounce timer at ≤60 fps."""
        if hasattr(self, 'threeD_button'):
            self.update_3d_button_position()
        if hasattr(self, 'left_toggle_btn'):
            self.update_left_panel_position()



    def resizeEvent(self, event):
        super().resizeEvent(event)
        if hasattr(self, 'sim_stage_label') and self.sim_stage_label.isVisible():
            self.update_sim_label_position()
        # Update floating 3D button position when window resizes
        if hasattr(self, 'threeD_button'):
            self.update_3d_button_position()
        # Update left overlay panel position when window resizes
        if hasattr(self, 'left_toggle_btn'):
            self.update_left_panel_position()
        # ===== VEDANT CHANGE bridge_ui_left_overlay_resize START | 25-11-2026 10:45 keep left_scroll_area aligned with body_widget on resize =====
        if hasattr(self, 'left_scroll_area') and self.left_scroll_area.isVisible():
            anchor = getattr(self, 'body_widget', None) or getattr(self, 'content_widget', None)
            if anchor is not None:
                cr = anchor.geometry()
                pw = self.left_scroll_area.width() if self.left_scroll_area.width() > 0 else 410
                self.left_scroll_area.setGeometry(cr.left(), cr.top(), pw, cr.height())
                self.left_scroll_area.raise_()
        # ===== VEDANT CHANGE bridge_ui_left_overlay_resize END | 25-11-2026 10:45 =====

    # =========================================================================
    # Left Overlay Panel Helpers
    # =========================================================================


    def update_sim_label_position(self):
        if hasattr(self, 'sim_stage_label') and hasattr(self, 'vtk_container'):
            # Force layout to update so widths are correct
            self.sim_stage_label.adjustSize()
            container_width = self.vtk_container.width()
            label_width = self.sim_stage_label.width()
            # Calculate center X
            x = (container_width - label_width) // 2
            # Set Y at 20px from top
            self.sim_stage_label.move(x, 20)
            self.sim_stage_label.raise_()

    def update_3d_button_position(self):
        """
        Position the floating 3D cube button, UNLOCKED badge and camera button
        inside the VTK viewer itself so scrolling the outer layout cannot move them.

        All coordinates are computed in scroll-viewport local space so the overlay
        widgets stay visible even when the right panel scrolls.
        """
        if not hasattr(self, 'vtk_widget') or not hasattr(self, 'threeD_button'):
            return

        if not hasattr(self, 'right_scroll_area') or not self.right_scroll_area:
            return

        viewport = self.right_scroll_area.viewport()
        if not viewport:
            return

        # Anchor to the visible top-right corner of the scroll viewport.
        origin_x = viewport.width()
        origin_y = 0

        margin_x   = 28    # gap from right edge of viewer (moved slightly left)
        margin_y   = 6     # gap from top edge of viewer
        vertical_gap = 8   # gap between stacked buttons

        self.threeD_button.adjustSize()
        btn_w = self.threeD_button.width()
        btn_h = self.threeD_button.height()

        # 3D cube button — top-right, fixed
        x = origin_x - btn_w - margin_x
        y = origin_y + margin_y
        self.threeD_button.move(x, y)
        self.threeD_button.raise_()

        # UNLOCKED / LOCKED badge — centred below the cube button
        if hasattr(self, 'rotation_state_badge'):
            self.rotation_state_badge.adjustSize()
            badge_w = self.rotation_state_badge.width()
            badge_h = self.rotation_state_badge.height()
            badge_x = x + ((btn_w - badge_w) // 2)
            badge_y = y + btn_h + vertical_gap
            self.rotation_state_badge.move(badge_x, badge_y)
            self.rotation_state_badge.raise_()

        # Camera button — centred below the badge
        if hasattr(self, 'camera_floating_button'):
            self.camera_floating_button.adjustSize()
            camera_w = self.camera_floating_button.width()
            camera_h = self.camera_floating_button.height()
            camera_x = x + max(0, (btn_w - camera_w) // 2)
            if hasattr(self, 'rotation_state_badge'):
                camera_y = self.rotation_state_badge.y() + self.rotation_state_badge.height() + vertical_gap
            else:
                camera_y = y + btn_h + vertical_gap
            self.camera_floating_button.move(camera_x, camera_y)
            self.camera_floating_button.raise_()

        # ── Three view shortcut buttons (TOP / LEFT / Right) ──
        if (hasattr(self, 'view_top_button') and
                hasattr(self, 'view_left_button') and
                hasattr(self, 'view_right_button') and
                hasattr(self, 'camera_floating_button')):

            cam_x = self.camera_floating_button.x()
            cam_y = self.camera_floating_button.y()
            cam_w = self.camera_floating_button.width()
            cam_h = self.camera_floating_button.height()

            vb_size = self.view_top_button.width()
            gap     = 8

            v_step = cam_h + gap

            # TOP  → same row as camera, flush left of camera with gap
            top_x = cam_x - gap - vb_size
            top_y = cam_y

            # LEFT → one row below TOP, same column as TOP
            left_x = top_x
            left_y = cam_y + v_step

            # Right → one row below camera, same column as camera
            right_x = cam_x
            right_y = cam_y + v_step

            # ===== VEDANT CHANGE digging_robot_camera_view START | 21-11-2026 14:15 position DIG button =====
            # DIG   → row 3, centered below LEFT and Right buttons
            dig_x = (left_x + right_x) // 2
            dig_y = left_y + v_step

            btn_positions = [
                (self.view_top_button,   top_x,   top_y),
                (self.view_left_button,  left_x,  left_y),
                (self.view_right_button, right_x, right_y),
            ]
            if hasattr(self, 'view_digging_button'):
                btn_positions.append((self.view_digging_button, dig_x, dig_y))

            for btn, bx, by in btn_positions:
                btn.move(bx, by)
                btn.raise_()
            # ===== VEDANT CHANGE digging_robot_camera_view END | 21-11-2026 14:15 =====

            # ===== VEDANT CHANGE digging_buttons_to_top_menu START | 24-11-2026 10:20 undo and stop digging buttons sit in top menu =====
            # No floating screen repositioning needed; buttons are in top_layout
            # ===== VEDANT CHANGE digging_buttons_to_top_menu END | 24-11-2026 10:20 =====

    def update_rotation_state_badge(self):
        """Refresh the lock/unlock badge text and colors."""
        if not hasattr(self, 'rotation_state_badge'):
            return

        locked = bool(getattr(self, 'threeD_mode_active', False))
        if locked:
            self.rotation_state_badge.setText("LOCKED")
            self.rotation_state_badge.setStyleSheet("""
                #RotationStateBadge {
                    background-color: #C62828;
                    color: white;
                    border: 1px solid #8E0000;
                    border-radius: 11px;
                    padding-left: 6px;
                    padding-right: 6px;
                    font-size: 11px;
                    font-weight: bold;
                }
            """)
            self.rotation_state_badge.setToolTip("Rotation is locked to the configured limits")
        else:
            self.rotation_state_badge.setText("UNLOCKED")
            self.rotation_state_badge.setStyleSheet("""
                #RotationStateBadge {
                    background-color: #2E7D32;
                    color: white;
                    border: 1px solid #1B5E20;
                    border-radius: 11px;
                    padding-left: 6px;
                    padding-right: 6px;
                    font-size: 11px;
                    font-weight: bold;
                }
            """)
            self.rotation_state_badge.setToolTip("Rotation is free and can move 360 degrees")

        self.rotation_state_badge.adjustSize()
        self.rotation_state_badge.raise_()
        self.update_3d_button_position()

# ================= Aniket updated 07-05-2026: Add 3D rotation lock functionality ================= #
    def on_3d_button_clicked(self):
        """Handler for 3D button. Toggles bounded rotation lock and provides feedback."""
        locked = self.threeD_button.isChecked()
        self.threeD_mode_active = locked
        if locked:
            self.threeD_button.setToolTip("Unlock 360 Rotation")
            self.apply_rotation_constraint()
        else:
            self.threeD_button.setToolTip("Lock 360 Rotation")
            self.remove_rotation_constraint()
        self.update_rotation_state_badge()

    def on_floating_camera_button_clicked(self):
        """Toggle the three view-shortcut buttons with a spin animation open or closed.
        Clicking the camera icon also resets to FREE mode, deactivates view mode, and removes robot.
        # ======= Aniket Added on 08-05-2026: reset active view mode + spin animation =======
        """
        self._active_view_mode = 'free'   # camera reset → slider auto-view re-enabled
        self._robot_mode_active = False

        # ===== VEDANT CHANGE robot_camera_cleanup START | 21-09-2026 =====
        # Completely remove robot actor, reset references and restore normal mouse control
        if hasattr(self, '_deck_robot_assembly') and self._deck_robot_assembly:
            if hasattr(self, 'renderer') and self.renderer and self.renderer.HasViewProp(self._deck_robot_assembly):
                self.renderer.RemoveActor(self._deck_robot_assembly)
            self._deck_robot_assembly = None
        self._deck_robot_actor = None
        self._robot_walk_state = None

        # Restore standard VTK trackball interactor style for normal mouse controls
        if hasattr(self, 'interactor') and self.interactor:
            import vtk
            self.interactor.SetInteractorStyle(vtk.vtkInteractorStyleTrackballCamera())
        # ===== VEDANT CHANGE robot_camera_cleanup END | 21-09-2026 =====

        try:
            if hasattr(self, 'renderer') and self.renderer and hasattr(self, 'vtk_widget') and self.vtk_widget:
                if hasattr(self, 'focus_camera_on_full_cloud') and hasattr(self, 'point_cloud') and self.point_cloud:
                    self.focus_camera_on_full_cloud()
                else:
                    self.renderer.ResetCamera()
                    self.renderer.ResetCameraClippingRange()
                self.vtk_widget.GetRenderWindow().Render()
        except Exception as e:
            print(f"Error resetting camera view: {e}")

        # Toggle open / closed with spin animation
        self._view_buttons_open = not getattr(self, '_view_buttons_open', False)
        self._animate_view_buttons(opening=self._view_buttons_open)

    # ======= Aniket Added on 08-05-2026: spin animation helper =======
    def _animate_view_buttons(self, opening: bool):
        """Animate the three view buttons with a spin + slide + fade effect.

        Opening  → buttons spin in from the camera-button centre outward to their target positions.
        Closing  → buttons spin out back toward the camera-button centre and disappear.

        Animation breakdown (all three run in parallel):
          • geometry  – slides from camera-centre (collapsed) ↔ target position (expanded)
          • opacity   – fades 0 → 1  (open)  /  1 → 0  (close)
          • spin      – QTimer drives a fast border-radius pulse that gives a "spinning coin"
                        illusion (radius 22 → 0 → 22 while size stays constant)
        """
        DURATION  = 320   # ms — total animation duration
        SPIN_STEPS = 10   # number of spin frames
        BTN_SIZE  = 44    # view-button diameter (matches _btn_size set earlier)

        buttons = []
        # ===== VEDANT CHANGE digging_robot_camera_view START | 21-11-2026 14:15 animate digging view button =====
        for attr in ('view_top_button', 'view_left_button', 'view_right_button', 'view_digging_button'):
            if hasattr(self, attr):
                buttons.append(getattr(self, attr))
        # ===== VEDANT CHANGE digging_robot_camera_view END | 21-11-2026 14:15 =====

        if not buttons:
            return

        # Ensure positions are current before animating
        self.update_3d_button_position()

        cam_x = self.camera_floating_button.x()
        cam_y = self.camera_floating_button.y()

        # Collect each button's resting target position (set by update_3d_button_position)
        target_positions = [btn.pos() for btn in buttons]

        # ── Set up opacity effects (reuse if already attached) ──────────────
        for btn in buttons:
            if btn.graphicsEffect() is None:
                effect = QGraphicsOpacityEffect(btn)
                effect.setOpacity(0.0 if opening else 1.0)
                btn.setGraphicsEffect(effect)

        # ── If opening, make buttons visible immediately at the camera position ──
        if opening:
            for btn in buttons:
                btn.move(cam_x, cam_y)
                btn.setVisible(True)
                btn.raise_()

        # ── Build one QPropertyAnimation per button for geometry + opacity ──
        anim_group = QParallelAnimationGroup(self)

        for btn, target_pos in zip(buttons, target_positions):
            effect = btn.graphicsEffect()

            # Geometry: collapsed (at camera centre) ↔ expanded (target position)
            collapsed_rect = QRect(cam_x, cam_y, BTN_SIZE, BTN_SIZE)
            expanded_rect  = QRect(target_pos.x(), target_pos.y(), BTN_SIZE, BTN_SIZE)

            geo_anim = QPropertyAnimation(btn, b"geometry", self)
            geo_anim.setDuration(DURATION)
            geo_anim.setEasingCurve(
                QEasingCurve.OutBack if opening else QEasingCurve.InBack
            )
            if opening:
                geo_anim.setStartValue(collapsed_rect)
                geo_anim.setEndValue(expanded_rect)
            else:
                geo_anim.setStartValue(expanded_rect)
                geo_anim.setEndValue(collapsed_rect)
            anim_group.addAnimation(geo_anim)

            # Opacity fade
            op_anim = QPropertyAnimation(effect, b"opacity", self)
            op_anim.setDuration(DURATION)
            op_anim.setEasingCurve(QEasingCurve.InOutQuad)
            op_anim.setStartValue(0.0 if opening else 1.0)
            op_anim.setEndValue(1.0 if opening else 0.0)
            anim_group.addAnimation(op_anim)

        # ── After geometry+opacity animation finishes, hide buttons if closing ──
        def _on_finished():
            if not opening:
                for btn in buttons:
                    btn.setVisible(False)
            else:
                # Restore exact target positions (OutBack may overshoot slightly)
                for btn, tp in zip(buttons, target_positions):
                    btn.move(tp)
                    btn.raise_()

        anim_group.finished.connect(_on_finished)
        anim_group.start()

        # Keep a reference so Python doesn't GC the group before it finishes
        self._view_btn_anim_group = anim_group

        # ── Spin effect: QTimer drives border-radius oscillation ────────────
        # This simulates a "spinning coin" by rapidly toggling the border-radius
        # between full-circle (22) and 0, giving a squish/spin visual.
        spin_interval = max(1, DURATION // (SPIN_STEPS * 2))
        spin_cycle    = [0] * 1  # mutable counter

        _view_btn_style_tpl = """
            QPushButton {{
                background-color: {bg};
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {start}, stop:1 {end});
                color: white;
                border: 2px solid #000000;
                border-radius: {r}px;
                font-size: 11px;
                font-weight: bold;
                padding: 0px;
            }}
            QPushButton:hover {{
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {hover_start}, stop:1 {hover_end});
            }}
            QPushButton:pressed {{
                background-image: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                                                  stop:0 {pressed_start}, stop:1 {pressed_end});
            }}
        """

        def _spin_tick():
            step = spin_cycle[0]
            # Radius oscillates: 22 → 0 → 22 over SPIN_STEPS*2 ticks
            half = SPIN_STEPS
            r = int(BTN_SIZE // 2 * abs(half - (step % (half * 2))) / half)
            r = max(4, r)  # never fully square — keep at least slightly rounded
            for btn in buttons:
                name_map = {
                    'view_top_button':   ("#1565C0", "#42A5F5", "#1565C0", "#64B5F6", "#1976D2", "#0D47A1", "#1565C0"),
                    'view_left_button':  ("#2E7D32", "#66BB6A", "#2E7D32", "#81C784", "#388E3C", "#1B5E20", "#2E7D32"),
                    'view_right_button': ("#EF6C00", "#FFB74D", "#EF6C00", "#FFCC80", "#F57C00", "#E65100", "#EF6C00"),
                }
                for attr, colors in name_map.items():
                    if hasattr(self, attr) and getattr(self, attr) is btn:
                        bg, start, end, hover_start, hover_end, pressed_start, pressed_end = colors
                        btn.setStyleSheet(_view_btn_style_tpl.format(
                            bg=bg, start=start, end=end,
                            hover_start=hover_start, hover_end=hover_end,
                            pressed_start=pressed_start, pressed_end=pressed_end,
                            r=r))
                        break
            spin_cycle[0] += 1
            if spin_cycle[0] >= SPIN_STEPS * 2:
                # Animation done — restore final full-circle style
                for btn in buttons:
                    final_map = {
                        'ViewTopButton': ("#1565C0", "#42A5F5", "#1565C0", "#64B5F6", "#1976D2", "#0D47A1", "#1565C0"),
                        'ViewLeftButton': ("#2E7D32", "#66BB6A", "#2E7D32", "#81C784", "#388E3C", "#1B5E20", "#2E7D32"),
                        'ViewRightButton': ("#EF6C00", "#FFB74D", "#EF6C00", "#FFCC80", "#F57C00", "#E65100", "#EF6C00"),
                    }
                    bg, start, end, hover_start, hover_end, pressed_start, pressed_end = final_map.get(
                        btn.objectName(),
                        ("#1A6E8C", "#4FC3F7", "#1A6E8C", "#81D4FA", "#0288D1", "#01579B", "#1A6E8C"),
                    )
                    btn.setStyleSheet(_view_btn_style_tpl.format(
                        bg=bg,
                        start=start,
                        end=end,
                        hover_start=hover_start,
                        hover_end=hover_end,
                        pressed_start=pressed_start,
                        pressed_end=pressed_end,
                        r=BTN_SIZE // 2))
                self._spin_timer.stop()

        self._spin_timer = QTimer(self)
        self._spin_timer.setInterval(spin_interval)
        self._spin_timer.timeout.connect(_spin_tick)
        self._spin_timer.start()

    # ======= Aniket Added on 08-05-2026: individual view-set handlers =======
    def on_view_top_clicked(self):
        """Lock camera to Top-Down view. Slider will keep this view while scrolling."""
        # ======= Aniket Added on 08-05-2026: lock active view mode =======
        self._active_view_mode = 'top'
        try:
            if not hasattr(self, 'renderer') or not self.renderer:
                return
            camera = self.renderer.GetActiveCamera()
            if not camera:
                return
            fp = camera.GetFocalPoint()
            distance = camera.GetDistance()
            camera.SetPosition(fp[0], fp[1], fp[2] + distance)
            camera.SetViewUp(0, 1, 0)
            self.renderer.ResetCameraClippingRange()
            self.vtk_widget.GetRenderWindow().Render()
        except Exception as e:
            print(f"Error setting top view: {e}")

    def on_view_left_clicked(self):
        """Lock camera to Left-Side view. Slider will keep this view while scrolling."""
        # ======= Aniket Added on 08-05-2026: lock active view mode =======
        self._active_view_mode = 'left'
        try:
            if not hasattr(self, 'renderer') or not self.renderer:
                return
            camera = self.renderer.GetActiveCamera()
            if not camera:
                return
            fp = camera.GetFocalPoint()
            distance = camera.GetDistance()
            camera.SetPosition(fp[0] - distance, fp[1], fp[2])
            camera.SetViewUp(0, 0, 1)
            self.renderer.ResetCameraClippingRange()
            self.vtk_widget.GetRenderWindow().Render()
        except Exception as e:
            print(f"Error setting left view: {e}")

    def on_view_right_clicked(self):
        """Lock camera to Right-Side view. Slider will keep this view while scrolling."""
        # ======= Aniket Added on 08-05-2026: lock active view mode =======
        self._active_view_mode = 'right'
        try:
            if not hasattr(self, 'renderer') or not self.renderer:
                return
            camera = self.renderer.GetActiveCamera()
            if not camera:
                return
            fp = camera.GetFocalPoint()
            distance = camera.GetDistance()
            camera.SetPosition(fp[0] + distance, fp[1], fp[2])
            camera.SetViewUp(0, 0, 1)
            self.renderer.ResetCameraClippingRange()
            self.vtk_widget.GetRenderWindow().Render()
        except Exception as e:
            print(f"Error setting right view: {e}")

    # ===== VEDANT CHANGE digging_robot_camera_view START | 21-11-2026 14:15 default hook =====
    def on_view_digging_clicked(self):
        """Place robot inside digging pit. Overridden in PointCloudViewer."""
        pass
    # ===== VEDANT CHANGE digging_robot_camera_view END | 21-11-2026 14:15 =====

    # =============== Aniket  added on 07-05-2026: Rotation constraint implementation =============== #
    def apply_rotation_constraint(self):
        """Freeze the camera rotation to bounded angles while keeping the point cloud visible."""
        if not self.renderer or not self.interactor:
            return

        try:
            import math

            camera = self.renderer.GetActiveCamera()
            if not camera:
                return

            if hasattr(self, 'rotation_lock_observer_tags') and self.rotation_lock_observer_tags:
                self.remove_rotation_constraint()
                camera = self.renderer.GetActiveCamera()
                if not camera:
                    return

            focal_point = camera.GetFocalPoint()
            position = camera.GetPosition()
            view_vector = (
                position[0] - focal_point[0],
                position[1] - focal_point[1],
                position[2] - focal_point[2]
            )
            distance = math.sqrt(
                view_vector[0] ** 2 + view_vector[1] ** 2 + view_vector[2] ** 2
            )
            if distance == 0:
                return

            base_azimuth = math.degrees(math.atan2(view_vector[1], view_vector[0]))
            base_elevation = math.degrees(
                math.atan2(view_vector[2], math.sqrt(view_vector[0] ** 2 + view_vector[1] ** 2))
            )

            x_left = float(self.rotation_values.get('x_left', 90.0))
            x_right = float(self.rotation_values.get('x_right', 90.0))
            y_left = float(self.rotation_values.get('y_left', 90.0))
            y_right = float(self.rotation_values.get('y_right', 90.0))

            self.rotation_lock_state = {
                'focal_point': focal_point,
                'distance': distance,
                'base_azimuth': base_azimuth,
                'base_elevation': base_elevation,
                'x_left': x_left,
                'x_right': x_right,
                'y_left': y_left,
                'y_right': y_right,
            }
            self.rotation_lock_active = True
            self.rotation_lock_dragging = False

            def add_observer(event_name, callback):
                tag = self.interactor.AddObserver(event_name, callback)
                self.rotation_lock_observer_tags.append(tag)

            add_observer('LeftButtonPressEvent', self._on_rotation_lock_press)
            add_observer('LeftButtonReleaseEvent', self._on_rotation_lock_release)
            add_observer('InteractionEvent', self._on_rotation_lock_interaction)

            print(
                f"Rotation locked with angles: X-Left={x_left}°, X-Right={x_right}°, "
                f"Y-Left={y_left}°, Y-Right={y_right}°"
            )
            self.update_rotation_state_badge()
        except Exception as e:
            print(f"Error applying rotation constraint: {e}")

    def remove_rotation_constraint(self):
        """Restore free 360° camera interaction."""
        try:
            self.rotation_lock_active = False
            self.rotation_lock_dragging = False
            self.rotation_lock_state = None

            if hasattr(self, 'rotation_lock_observer_tags') and self.rotation_lock_observer_tags and self.interactor:
                for tag in self.rotation_lock_observer_tags:
                    try:
                        self.interactor.RemoveObserver(tag)
                    except Exception:
                        pass
                self.rotation_lock_observer_tags = []

            if hasattr(self, 'vtk_widget') and self.vtk_widget:
                interactor = self.vtk_widget.GetRenderWindow().GetInteractor()
                if interactor:
                    interactor.SetInteractorStyle(vtkInteractorStyleTrackballCamera())

            self.update_rotation_state_badge()
            print("Rotation unlocked - 360° rotation enabled")
        except Exception as e:
            print(f"Error removing rotation constraint: {e}")

    def _normalize_angle(self, angle):
        """Normalize an angle to the [-180, 180] range."""
        while angle > 180.0:
            angle -= 360.0
        while angle < -180.0:
            angle += 360.0
        return angle

    def _on_rotation_lock_press(self, obj, event):
        if self.rotation_lock_active:
            self.rotation_lock_dragging = True

    def _on_rotation_lock_release(self, obj, event):
        self.rotation_lock_dragging = False

    def _on_rotation_lock_interaction(self, obj, event):
        """Clamp camera movement so the point cloud stays visible and does not rotate below the surface."""
        if not self.rotation_lock_active or not self.rotation_lock_state or not self.rotation_lock_dragging:
            return

        try:
            import math

            camera = self.renderer.GetActiveCamera()
            if not camera:
                return

            focal_point = self.rotation_lock_state['focal_point']
            position = camera.GetPosition()
            view_vector = (
                position[0] - focal_point[0],
                position[1] - focal_point[1],
                position[2] - focal_point[2]
            )

            distance = math.sqrt(
                view_vector[0] ** 2 + view_vector[1] ** 2 + view_vector[2] ** 2
            )
            if distance == 0:
                return

            current_azimuth = math.degrees(math.atan2(view_vector[1], view_vector[0]))
            current_elevation = math.degrees(
                math.atan2(view_vector[2], math.sqrt(view_vector[0] ** 2 + view_vector[1] ** 2))
            )

            base_azimuth = self.rotation_lock_state['base_azimuth']
            base_elevation = self.rotation_lock_state['base_elevation']

            azimuth_delta = self._normalize_angle(current_azimuth - base_azimuth)
            elevation_delta = current_elevation - base_elevation

            y_left = self.rotation_lock_state['y_left']
            y_right = self.rotation_lock_state['y_right']
            x_left = self.rotation_lock_state['x_left']
            x_right = self.rotation_lock_state['x_right']

            clamped_azimuth_delta = max(-y_left, min(y_right, azimuth_delta))

            min_elevation = max(0.01, base_elevation - x_left)
            max_elevation = min(89.99, base_elevation + x_right)
            clamped_elevation = max(min_elevation, min(max_elevation, base_elevation + elevation_delta))

            azimuth = base_azimuth + clamped_azimuth_delta
            elevation = clamped_elevation

            azimuth_rad = math.radians(azimuth)
            elevation_rad = math.radians(elevation)
            cos_elevation = math.cos(elevation_rad)

            new_position = (
                focal_point[0] + distance * cos_elevation * math.cos(azimuth_rad),
                focal_point[1] + distance * cos_elevation * math.sin(azimuth_rad),
                focal_point[2] + distance * math.sin(elevation_rad)
            )

            camera.SetPosition(new_position)
            camera.SetFocalPoint(focal_point)
            camera.SetViewUp(0.0, 0.0, 1.0)
            camera.OrthogonalizeViewUp()
            self.renderer.ResetCameraClippingRange()
            self.vtk_widget.GetRenderWindow().Render()
        except Exception as e:
            print(f"Error applying rotation clamp: {e}")

    def eventFilter(self, obj, event):
        """Handle mouse wheel events to prevent scrolling when over VTK or matplotlib"""
        
        if event.type() == QEvent.Wheel:
            # Check if this is the scroll area viewport
            if hasattr(self, 'right_scroll_area') and obj == self.right_scroll_area.viewport():
                # Get current mouse position
                mouse_pos = QCursor.pos()
                
                # Check if mouse is over VTK widget
                if self.vtk_widget:
                    vtk_global_rect = self.vtk_widget.frameGeometry()
                    vtk_global_rect.moveTopLeft(self.vtk_widget.mapToGlobal(self.vtk_widget.rect().topLeft()))
                    
                    if vtk_global_rect.contains(mouse_pos):
                        # Mouse is over VTK - block scroll, allow zoom
                        return True
                
                # Check if mouse is over matplotlib canvas
                if self.canvas:
                    canvas_global_rect = self.canvas.frameGeometry()
                    canvas_global_rect.moveTopLeft(self.canvas.mapToGlobal(self.canvas.rect().topLeft()))
                    
                    if canvas_global_rect.contains(mouse_pos):
                        # Mouse is over canvas - block scroll
                        return True
                    
                # NEW: Check if mouse is over scale section
                if hasattr(self, 'scale_section') and self.scale_section:
                    scale_global_rect = self.scale_section.frameGeometry()
                    scale_global_rect.moveTopLeft(self.scale_section.mapToGlobal(self.scale_section.rect().topLeft()))
                    
                    if scale_global_rect.contains(mouse_pos):
                        # Mouse is over scale section - block scroll, allow scale slider to work
                        return True
        
        # ===== VEDANT CHANGE menu_button_open_properly START | 17-10-2026 =====
        # Keep Menu button checked state in sync when menu popup is closed by clicking outside
        if hasattr(self, 'menu_bar_dropdown') and obj == self.menu_bar_dropdown and event.type() == QEvent.Hide:
            if hasattr(self, 'menu_bar_button'):
                self.menu_bar_button.setChecked(False)
            if hasattr(self, 'tunnel_excavation_button'):
                self.tunnel_excavation_button.setChecked(False)
            if hasattr(self, 'tunnel_sub_dropdown'):
                self.tunnel_sub_dropdown.hide()
        # ===== VEDANT CHANGE menu_button_open_properly END | 17-10-2026 =====

        return super().eventFilter(obj, event)           

# =================================================================================================================================
    
    def create_menu_section(self):
        """Create right-side menu panel with dynamic asset categories."""
        # --- MENU PANEL SETUP ---
        central_widget = self.centralWidget()
        self.menu_panel = QFrame(central_widget)
        self.menu_panel.setFixedWidth(450)

        # CRITICAL: Set NoFrame to remove any default borders
        self.menu_panel.setFrameShape(QFrame.NoFrame)
        self.menu_panel.setFrameShadow(QFrame.Plain)
        
        # Simple solid background with no borders
        self.menu_panel.setStyleSheet("""
            QFrame {
                background-color: #E8F5E9;
                border: 3px solid #4CAF50;
                border-radius: 5px;
                margin: 0px;
                padding: 0px;
            }
            
            /* Ensure all child widgets have no borders */
            QFrame * {
                border: none;
            }
        """)
        
        # Force white background
        self.menu_panel.setAutoFillBackground(True)
        palette = self.menu_panel.palette()
        palette.setColor(self.menu_panel.backgroundRole(), QColor(255, 255, 255))
        self.menu_panel.setPalette(palette)
        
        # Store animation reference
        self.menu_animation = None
        self.menu_panel.hide()

        # Set up menu layout with no margins at the edges
        menu_layout = QVBoxLayout(self.menu_panel)
        menu_layout.setContentsMargins(0, 0, 0, 0)
        menu_layout.setSpacing(0)
        
        # Create a container widget for the content
        content_widget = QWidget()
        content_widget.setStyleSheet("""
            QWidget {
                background: transparent;
                border: none;
                margin: 0px;
                padding: 15px;
            }
        """)
        
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(15, 15, 15, 15)
        content_layout.setSpacing(10)
        
        # Create a container for the header to remove spacing between label and button
        header_container = QWidget()
        header_layout = QVBoxLayout(header_container)
        header_layout.setContentsMargins(0, 0, 0, 0)
        header_layout.setSpacing(0)

        # Add title
        title_label = QLabel("MENU")
        title_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 18px;
                color: #2c3e50;
                padding: 15px;
                background-color: #6A0DAD;
                color: white;
                border: none;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                margin: 0px;
            }
        """)
        title_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(title_label)
        
        # Add Properties Button
        self.properties_btn = QPushButton("Road & Bridge Properties")
        self.properties_btn.setCursor(Qt.PointingHandCursor)
        self.properties_btn.setCheckable(True)
        self.properties_btn.setStyleSheet("""
            QPushButton {
                background-color: #28a745;
                color: white;
                font-weight: bold;
                font-size: 16px;
                padding: 12px;
                border: none;
                border-top: 1px solid #218838;
                border-bottom-left-radius: 5px;
                border-bottom-right-radius: 5px;
                text-align: center;
                margin: 8px;
            }
            QPushButton:hover {
                background-color: #218838;
            }
            QPushButton:checked {
                background-color: #1e7e34;
                border-bottom-left-radius: 0px;
                border-bottom-right-radius: 0px;
            }
        """)
        header_layout.addWidget(self.properties_btn)

        
        # Create Sub-menu container for "Lane Marking"
        self.properties_submenu = QWidget()
        self.properties_submenu.setVisible(False)
        self.properties_submenu.setStyleSheet("background-color: transparent;")
        submenu_layout = QVBoxLayout(self.properties_submenu)
        submenu_layout.setContentsMargins(0, 0, 0, 0)
        submenu_layout.setSpacing(0)
        
        # Lane Marking Button
        self.lane_marking_btn = QPushButton(" ⛙ Lane Marking")
        self.lane_marking_btn.setCursor(Qt.PointingHandCursor)
        self.lane_marking_btn.setStyleSheet("""
            QPushButton {
                background-color: #f1f3f5;
                color: #2c3e50;
                font-weight: bold;
                font-size: 14px;
                padding: 10px;
                border: 1px solid #dee2e6;
                border-top: none;
                border-bottom-left-radius: 5px;
                border-bottom-right-radius: 5px;
                text-align: left;
                margin: 5px;
            }
            QPushButton:hover {
                background-color: #e9ecef;
                color: #28a745;
            }
        """)

        if hasattr(self, 'open_lane_marking_dialog'):
            self.lane_marking_btn.clicked.connect(self.open_lane_marking_dialog)
        
        submenu_layout.addWidget(self.lane_marking_btn)
        header_layout.addWidget(self.properties_submenu)

        # ASSETS Label
        assets_label = QLabel("ASSETS")
        assets_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 16px;
                color: white;
                padding: 10px;
                background-color: #6A0DAD;
                border: none;
                margin: 10px;
            }
        """)
        assets_label.setAlignment(Qt.AlignCenter)
        header_layout.addWidget(assets_label)

        # Toggle Logic
        self.properties_btn.toggled.connect(self.properties_submenu.setVisible)
        
        content_layout.addWidget(header_container)
        
        # Scroll area for assets
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setStyleSheet("background: transparent; border: none;")
        scroll_content = QWidget()
        scroll_content.setStyleSheet("background: transparent;")
        scroll_layout = QVBoxLayout(scroll_content)
        scroll_layout.setContentsMargins(0, 0, 0, 0)
        scroll_layout.setSpacing(10)
        scroll_area.setWidget(scroll_content)
        content_layout.addWidget(scroll_area)

        # Main Categories
        self.asset_categories = {
            1: {"name": "Road", "icon": "🛣️", "layout": None, "container": None, "button": None},
            2: {"name": "Bridge", "icon": "🌉", "layout": None, "container": None, "button": None},
            3: {"name": "Building", "icon": "🏢", "layout": None, "container": None, "button": None}
        }
        
        # Create Category Buttons and Containers based on metadata ONLY
        for cat_id, cat_data in self.asset_categories.items():
            btn = QPushButton(f"{cat_data['icon']} {cat_data['name']}")
            btn.setStyleSheet("""
                QPushButton {
                    text-align: left;
                    padding: 12px;
                    font-size: 16px;
                    font-weight: bold;
                    background-color: #f1f3f5;
                    border: 1px solid #ced4da;
                    border-radius: 5px;
                    color: #495057;
                }
                QPushButton:hover {
                    background-color: #e9ecef;
                    color: #28a745;
                }
                QPushButton:checked {
                    background-color: #28a745;
                    color: white;
                }
            """)
            btn.setCheckable(True)
            btn.setCursor(Qt.PointingHandCursor)
            
            container = QWidget()
            container.setVisible(False)
            container_layout = QVBoxLayout(container)
            container_layout.setContentsMargins(20, 5, 5, 5)
            container_layout.setSpacing(5)
            
            # Handler to fetch assets dynamically when category is expanded
            def on_category_toggled(checked, c_id=cat_id, c_layout=container_layout, c_widget=container):
                c_widget.setVisible(checked)
                if checked:
                    # Clear existing items first
                    while c_layout.count() > 1: # Keep the stretch
                        item = c_layout.takeAt(0)
                        if item.widget():
                            item.widget().deleteLater()
                    
                    try:
                        assets = WorksheetAPI.get_asset_data()
                        
                        # Map friendly names to known handlers
                        handlers_map = {
                            # ===== VEDANT CHANGE plantation_button_dialog START | 18-09-2026 =====
                            # Open the plantation configuration from the existing Plantation asset button.
                            "plantation": "open_plantation_dialog",
                            # ===== VEDANT CHANGE plantation_button_dialog END | 18-09-2026 =====
                            # ===== VEDANT CHANGE drainage_culvert_asset START | 30-09-2026 =====
                            # Map drainage culvert asset button to open_drainage_culvert_dialog
                            "drainage culverts": "open_drainage_culvert_dialog",
                            "drainage culvert": "open_drainage_culvert_dialog",
                            "drainage": "open_drainage_culvert_dialog",
                            # ===== VEDANT CHANGE drainage_culvert_asset END | 30-09-2026 =====
                            "street light": "open_street_light_dialog",
                            "street lights": "open_street_light_dialog",
                            "one directional street light": "open_one_direction_street_light_dialog",
                            "two directional street light": "open_two_direction_street_light_dialog",
                            "four directional street light": "open_four_direction_street_light_dialog",
                            "signal": "open_signal_pole_dialog",
                            "signal pole": "open_signal_pole_dialog",
                            "signals": "open_signal_pole_dialog",
                            "one directional signal pole": "open_one_direction_signal_pole_dialog",
                            "two directional signal pole": "open_two_direction_signal_pole_dialog",
                            "four directional signal pole": "open_four_direction_signal_pole_dialog",
                            "side wall": "open_side_wall_dialog",
                            "side walls": "open_side_wall_dialog",
                            "side wall / anticrash barrier": "open_side_wall_dialog",
                            "side wall/ anticrash barrier": "open_side_wall_dialog",
                            "side wall /anticrash barrier": "open_side_wall_dialog",
                            "anti crash barrier or side edge": "open_side_wall_dialog",
                            "anti crash barrier": "open_side_wall_dialog",
                            "anticrash barrier": "open_side_wall_dialog",
                            "foothpath": "open_footpath_dialog",
                            "foothpaths": "open_footpath_dialog",
                            "footpath": "open_footpath_dialog",
                            "footpaths": "open_footpath_dialog",
                            "divider": "open_divider_dialog",
                            "dividers": "open_divider_dialog",
                            "road marker": "open_road_marking_dialog",
                            "road markers": "open_road_marking_dialog"
                        }

                        # Filter and add asset buttons
                        has_assets = False
                        for asset in assets:
                            a_name = asset.get("asset_name", "Unknown")
                            a_belongs_to = asset.get("asset_belongs_to") # 1=Road, 2=Bridge, 3=Building
                            
                            # Filter: Must match category ID AND NOT be "Lane Marking" or "Lane"
                            lower_name = a_name.lower().strip()
                            if a_belongs_to == c_id and "lane" not in lower_name:
                                has_assets = True
                                asset_btn = QPushButton(f"➔ {a_name}")
                                asset_btn.setStyleSheet("""
                                    QPushButton {
                                        text-align: left;
                                        padding: 8px;
                                        font-size: 14px;
                                        background: transparent;
                                        border: none;
                                        color: #6c757d;
                                    }
                                    QPushButton:hover {
                                        color: #28a745;
                                        font-weight: bold;
                                        background-color: #f8fff9;
                                        border-radius: 4px;
                                    }
                                """)
                                asset_btn.setCursor(Qt.PointingHandCursor)
                                asset_btn.setObjectName(f"btn_asset_{lower_name.replace(' ', '_')}")
                                
                                handler_name = handlers_map.get(lower_name)
                                if hasattr(self, 'handle_asset_selection') and handler_name:
                                    a_id = asset.get('aha_id') or asset.get('asset_id')
                                    asset_btn.clicked.connect(lambda ch, x_id=a_id, x_h=handler_name: self.handle_asset_selection(x_id, x_h))
                                elif handler_name and hasattr(self, handler_name):
                                    asset_btn.clicked.connect(getattr(self, handler_name))
                                
                                # Compatibility references
                                if lower_name in ["street lights", "street light"]:
                                    self.street_light_btn = asset_btn
                                elif lower_name in ["signal", "signal pole", "signals"]:
                                    self.signal_btn = asset_btn

                                c_layout.insertWidget(c_layout.count() - 1, asset_btn)
                        
                        if not has_assets:
                            no_msg = QLabel("No assets found")
                            no_msg.setStyleSheet("color: gray; font-style: italic; padding-left: 10px;")
                            c_layout.insertWidget(0, no_msg)

                    except Exception as e:
                        print(f"Error fetching assets for category {c_id}: {e}")

            btn.toggled.connect(on_category_toggled)

            scroll_layout.addWidget(btn)
            scroll_layout.addWidget(container)
            
            self.asset_categories[cat_id]["layout"] = container_layout
            self.asset_categories[cat_id]["container"] = container
            self.asset_categories[cat_id]["button"] = btn

        # ===== VEDANT CHANGE plantation_menu START | 18-09-2026 =====
        # Keep plantation available locally without depending on the remote asset catalogue.
        self.plantation_btn = QPushButton('3D Plantation')
        self.plantation_btn.setCursor(Qt.PointingHandCursor)
        self.plantation_btn.setToolTip('Add or edit palms, flower bushes and mixed plantation on saved road lanes')
        self.plantation_btn.clicked.connect(lambda: self.open_plantation_dialog())
        scroll_layout.addWidget(self.plantation_btn)
        # ===== VEDANT CHANGE plantation_menu END | 18-09-2026 =====
        # Add stretch to push everything up
        scroll_layout.addStretch()

        
        menu_layout.addWidget(content_widget)
        self.menu_panel_initial_pos = QPoint(0, 0)
        
        # Connect the menu button (green arrow) to toggle the menu
        if hasattr(self, 'menu_button'):
            try:
                self.menu_button.clicked.disconnect()
            except:
                pass
            # Try to connect to toggle_menu_panel first (new name), then toggle_menu (old name)
            if hasattr(self, 'toggle_menu_panel'):
                self.menu_button.clicked.connect(self.toggle_menu_panel)
            elif hasattr(self, 'toggle_menu'):
                self.menu_button.clicked.connect(self.toggle_menu)

    def handle_asset_selection(self, asset_id, handler_name):
        """Stores the selected asset ID and calls the specific dialog handler."""
        self.current_asset_id = asset_id
        # print(f"Asset selected: {asset_id}, calling handler: {handler_name}")
        if hasattr(self, handler_name):
            getattr(self, handler_name)()
        else:
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.warning(self, "Not Implemented", f"Handler '{handler_name}' is not yet implemented.")

    def create_simulation_panel(self):
        """Create an empty simulation panel that opens from the right side."""
        central_widget = self.centralWidget()
        self.simulation_panel = QFrame(central_widget)
        # 250 is a much more realistic narrow width that fits the text
        self.simulation_panel.setFixedWidth(250)
        
        # Set NoFrame to remove any default borders
        self.simulation_panel.setFrameShape(QFrame.NoFrame)
        self.simulation_panel.setFrameShadow(QFrame.Plain)
        
        # Styling for simulation panel
        self.simulation_panel.setStyleSheet("""
            QFrame {
                background-color: #f5f5f5;
                border: 3px solid #2196F3;
                border-radius: 5px;
                margin: 0px;
                padding: 0px;
            }
        """)
        
        # Force background color
        self.simulation_panel.setAutoFillBackground(True)
        palette = self.simulation_panel.palette()
        palette.setColor(self.simulation_panel.backgroundRole(), QColor(245, 245, 245))
        self.simulation_panel.setPalette(palette)
        
        # Store animation reference
        self.simulation_animation = None
        self.simulation_panel.hide()
        
        # Set up panel layout
        simulation_layout = QVBoxLayout(self.simulation_panel)
        simulation_layout.setContentsMargins(0, 0, 0, 0)
        simulation_layout.setSpacing(0)
        
        # Create content widget
        content_widget = QWidget()
        content_widget.setStyleSheet("""
            QWidget {
                background: transparent;
                border: none;
                margin: 0px;
                padding: 15px;
            }
        """)
        
        content_layout = QVBoxLayout(content_widget)
        content_layout.setContentsMargins(15, 15, 15, 20)
        content_layout.setSpacing(10)
        
        # Title
        title_label = QLabel("SIMULATION")
        title_label.setMinimumWidth(100) # Allow label to be compressed
        title_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 18px;
                color: white;
                padding: 15px;
                background-color: #2196F3;
                border: none;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                margin: 0px;
            }
        """)
        title_label.setAlignment(Qt.AlignCenter)
        content_layout.addWidget(title_label)
        
        # Worksheet Name Label
        self.simulation_worksheet_label = QLabel("No active worksheet")
        self.simulation_worksheet_label.setAlignment(Qt.AlignCenter)
        self.simulation_worksheet_label.setWordWrap(True)
        self.simulation_worksheet_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 14px;
                color: #333;
                padding: 10px;
                background-color: #e3f2fd;
                border-radius: 4px;
                margin-bottom: 10px;
            }
        """)
        content_layout.addWidget(self.simulation_worksheet_label)
        
        # --- NEW: Simulation Stages Section ---
        self.stages_group = QGroupBox("Simulation Stages")
        self.stages_group.setStyleSheet("""
            QGroupBox {
                font-weight: bold;
                border: 1px solid #2196F3;
                border-radius: 5px;
                margin-top: 10px;
                padding-top: 15px;
                color: #0D47A1;
                background-color: #E3F2FD;
            }
            QGroupBox::title {
                subcontrol-origin: margin;
                subcontrol-position: top left;
                padding: 0 8px;
                background-color: #2196F3;
                color: white;
                border-radius: 3px;
            }
            QCheckBox {
                font-size: 13px;
                color: #333;
                padding: 5px;
            }
            QCheckBox:disabled {
                color: #9E9E9E;
            }
        """)
        self.stages_vbox = QVBoxLayout(self.stages_group)
        self.stage_checkboxes = []
        content_layout.addWidget(self.stages_group)
        # --------------------------------------
        
        # Create Scroll Area for the report content
        from PyQt5.QtWidgets import QScrollArea
        scroll_area = QScrollArea()
        scroll_area.setWidgetResizable(True)
        scroll_area.setFrameShape(QFrame.NoFrame)
        scroll_area.setStyleSheet("background: transparent; border: none;")
        
        # Create a container for the report
        report_container = QWidget()
        report_container.setStyleSheet("background: transparent; border: none;")
        self.simulation_report_layout = QVBoxLayout(report_container)
        self.simulation_report_layout.setContentsMargins(10, 5, 10, 5)
        self.simulation_report_layout.setSpacing(8)
        
        scroll_area.setWidget(report_container)
        content_layout.addWidget(scroll_area, 1) # Add stretch factor to push button down
        
    # === Anket made changes for the simulation button and panel === on 04-05-2026
        # --- Floating Play Simulation Button ---
        self.play_simulation_btn = QPushButton("▶")
        # Ensure it's parented to the main application window or central widget
        # so it floats above the rest of the UI.
        self.play_simulation_btn.setParent(central_widget)
        self.play_simulation_btn.setToolTip("Play/Pause Simulation")
        # Fixed size for a round floating button
        self.play_simulation_btn.setFixedSize(60, 60)
        self.play_simulation_btn.setCursor(Qt.PointingHandCursor)
        # Style as a floating, round video play button
        self.play_simulation_btn.setStyleSheet("""
            QPushButton {
                background-color: #4CAF50;
                color: white;
                font-weight: bold;
                font-size: 28px;
                border: none;
                border-radius: 30px; /* half of 60 to make it circular */
                padding-left: 4px; /* offset slightly for visual centering of inner triangle */
            }
            QPushButton:hover {
                background-color: #45a049;
            }
            QPushButton:pressed {
                background-color: #388E3C;
            }
        """)
        self.play_simulation_btn.hide() # Hidden until a worksheet is active
        # We don't add it to any layout so it stays floating
        
        simulation_layout.addWidget(content_widget)
        self.simulation_panel_initial_pos = QPoint(0, 0)
        
        # Connect simulation button to toggle panel
        if hasattr(self, 'simulation_button'):
            self.simulation_button.clicked.connect(self.toggle_simulation_panel)

    def _update_worksheets_scroll_height(self):
        """
        Dynamically resize the worksheets scroll area to exactly fit its
        content — no fixed cap, no wasted empty space.
        Scrollbar only appears when entries overflow the maximum allowed height.
        """
        if not hasattr(self, 'worksheets_content') or not hasattr(self, 'worksheets_scroll'):
            return

        # Let Qt calculate the natural content height
        self.worksheets_content.adjustSize()
        needed_height = self.worksheets_content.sizeHint().height()

        # Optional: cap height so it doesn't eat the whole left panel
        MAX_HEIGHT = 250
        capped_height = min(needed_height, MAX_HEIGHT)

        # Show scrollbar only when content exceeds the cap
        if needed_height > MAX_HEIGHT:
            self.worksheets_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        else:
            self.worksheets_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        self.worksheets_scroll.setMinimumHeight(capped_height)
        self.worksheets_scroll.setMaximumHeight(capped_height)

        # Shrink/grow the frame itself to match
        if hasattr(self, 'worksheets_frame'):
            self.worksheets_frame.adjustSize()

    def _update_two_D_scroll_height(self):
        """
        Dynamically resize the 2D layers scroll area to exactly fit its
        content. Scrollbar only appears when entries overflow the maximum allowed height.
        """
        if not hasattr(self, 'two_D_content') or not hasattr(self, 'two_D_scroll'):
            return

        # Calculate height based on number of items to ensure it doesn't get squished
        # Subtract 1 for the stretch at the bottom
        row_count = max(1, self.two_D_layers_layout.count() - 1)
        needed_height = row_count * 60 + 20  # ~60px per row + padding

        # Optional: cap height so it doesn't eat the whole left panel
        MAX_HEIGHT = 450
        capped_height = min(needed_height, MAX_HEIGHT)

        # Show scrollbar only when content exceeds the cap
        if needed_height > MAX_HEIGHT:
            self.two_D_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        else:
            self.two_D_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        # Give it a safe absolute minimum so it never looks completely broken
        final_height = max(60, capped_height)
        self.two_D_scroll.setMinimumHeight(final_height)
        self.two_D_scroll.setMaximumHeight(final_height)

        # Shrink/grow the frame itself to match
        if hasattr(self, 'two_D_frame'):
            self.two_D_frame.adjustSize()

    # ===== VEDANT CHANGE stable_ui_preserve_panels START | 18-11-2026 10:53 dynamic content-driven height update for 3D Layers frame =====
    def _update_three_D_scroll_height(self):
        """
        Dynamically resize the 3D layers scroll area to exactly fit its
        content. Scrollbar only appears when entries overflow the maximum allowed height.
        """
        if not hasattr(self, 'three_D_content') or not hasattr(self, 'three_D_scroll') or not hasattr(self, 'three_D_layers_layout'):
            return

        row_count = max(1, self.three_D_layers_layout.count() - 1)
        needed_height = row_count * 50 + 20
        MAX_HEIGHT = 350
        capped_height = min(needed_height, MAX_HEIGHT)

        if needed_height > MAX_HEIGHT:
            self.three_D_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAsNeeded)
        else:
            self.three_D_scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOff)

        final_height = max(50, capped_height)
        self.three_D_scroll.setMinimumHeight(final_height)
        self.three_D_scroll.setMaximumHeight(final_height)

        if hasattr(self, 'three_D_frame'):
            self.three_D_frame.adjustSize()
    # // VEDANT CHANGE stable_ui_preserve_panels END | 18-11-2026 10:53


class WorksheetExistsDialog(QDialog):
    def __init__(self, worksheet_name, parent=None):
        super().__init__(parent)
        self.setWindowTitle("Worksheet already exists")
        self.setFixedSize(450, 220)
        self.setModal(True)
        self.selected_option = "replace"  # Default selection

        layout = QVBoxLayout()
        layout.setSpacing(15)
        layout.setContentsMargins(25, 25, 25, 25)

        # Title label with bold font
        title_label = QLabel(f"Worksheet '{worksheet_name}' already exists")
        title_font = title_label.font()
        title_font.setPointSize(12)
        title_font.setBold(True)
        title_label.setFont(title_font)
        layout.addWidget(title_label)

        # Subtitle
        subtitle_label = QLabel("Choose what you want to do:")
        layout.addWidget(subtitle_label)

        # Create a group for radio buttons
        radio_group_layout = QVBoxLayout()
        radio_group_layout.setSpacing(10)
        
        # Radio buttons with better spacing
        self.replace_radio = QRadioButton("Replace existing worksheet (overwrite the file)")
        self.new_name_radio = QRadioButton("Save changes with a different name")

        self.replace_radio.setChecked(True)
        self.replace_radio.setMinimumHeight(25)
        self.new_name_radio.setMinimumHeight(25)

        radio_group_layout.addWidget(self.replace_radio)
        radio_group_layout.addWidget(self.new_name_radio)
        layout.addLayout(radio_group_layout)

        layout.addSpacing(15)

        # Buttons with proper size and connection
        button_layout = QHBoxLayout()
        button_layout.addStretch()
        
        self.ok_btn = QPushButton("OK")
        self.cancel_btn = QPushButton("Cancel")
        
        self.ok_btn.setMinimumWidth(100)
        self.cancel_btn.setMinimumWidth(100)
        self.ok_btn.setMinimumHeight(35)
        self.cancel_btn.setMinimumHeight(35)
        
        # Set default button
        self.ok_btn.setDefault(True)

        button_layout.addWidget(self.ok_btn)
        button_layout.addWidget(self.cancel_btn)
        button_layout.addStretch()
        layout.addLayout(button_layout)

        self.setLayout(layout)

        # Connect buttons - using explicit method references
        self.ok_btn.clicked.connect(self.on_ok_clicked)
        self.cancel_btn.clicked.connect(self.on_cancel_clicked)

    def on_ok_clicked(self):
        """Handle OK button click"""
        print(f"DEBUG: OK button clicked. Replace radio: {self.replace_radio.isChecked()}, New name radio: {self.new_name_radio.isChecked()}")
        self.selected_option = "replace" if self.replace_radio.isChecked() else "new_name"
        print(f"DEBUG: Setting selected_option to: {self.selected_option}")
        self.accept()
    
    def on_cancel_clicked(self):
        """Handle Cancel button click"""
        print("DEBUG: Cancel button clicked")
        self.reject()

    def get_selection(self):
        print(f"DEBUG: get_selection() called. Returning: {self.selected_option}")
        return self.selected_option

class RectangularProgressWindow(QWidget):
    def __init__(self, logo_path, parent=None):
        # Aniket change the code 16-06-2026
        from PyQt5.QtCore import Qt
        super().__init__(parent)
        self.setWindowFlags(Qt.Window | Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setFixedSize(800, 600)
        
        self.progress = 0
        self.displayed_progress = 0.0
        self.loading_message = "Loading !"
        self.file_name = ""
        self.file_size = ""

        from PyQt5.QtGui import QPixmap
        self.logo_pixmap = QPixmap(logo_path)
        
        # Aniket change the code 16-06-2026
        self.cached_shadow = None
        
        # ===== VEDANT CHANGE fast_responsive_startup START | 06-10-2026 =====
        # Defer slide images and background timers until progress window is actually shown
        import os
        from utils import resource_path
        self.images_dir = resource_path("slide_images")
        self.image_files = []
        self._images_loaded = False
        self.current_img_idx = 0
        self.next_img_idx = 0
        
        self.slide_offset = 0.0
        self.is_sliding = False
        self.wave_offset = 0.0
        
        from PyQt5.QtCore import QTimer
        
        # Timer for animating progress bar smoothly
        self.progress_timer = QTimer(self)
        self.progress_timer.timeout.connect(self.animate_progress)
        
        # Timer for triggering slide
        self.slide_timer = QTimer(self)
        self.slide_timer.timeout.connect(self.start_slide)
        
        # Timer for sliding animation
        self.anim_timer = QTimer(self)
        self.anim_timer.timeout.connect(self.update_slide)

    def _ensure_images_loaded(self):
        if self._images_loaded:
            return
        self._images_loaded = True
        import os
        from PyQt5.QtGui import QPixmap
        from PyQt5.QtCore import Qt
        for i in range(1, 5):
            path = os.path.join(self.images_dir, f"image_{i}.png")
            if os.path.exists(path):
                pixmap = QPixmap(path)
                scaled = pixmap.scaled(730, 390, Qt.KeepAspectRatioByExpanding, Qt.SmoothTransformation)
                self.image_files.append(scaled)
        if len(self.image_files) > 1:
            self.next_img_idx = 1

    def showEvent(self, event):
        super().showEvent(event)
        self._ensure_images_loaded()
        if hasattr(self, 'progress_timer') and not self.progress_timer.isActive():
            self.progress_timer.start(50)
        if hasattr(self, 'slide_timer') and not self.slide_timer.isActive():
            self.slide_timer.start(4000)

    def hideEvent(self, event):
        super().hideEvent(event)
        if hasattr(self, 'progress_timer') and self.progress_timer.isActive():
            self.progress_timer.stop()
        if hasattr(self, 'slide_timer') and self.slide_timer.isActive():
            self.slide_timer.stop()
        if hasattr(self, 'anim_timer') and self.anim_timer.isActive():
            self.anim_timer.stop()
        # ===== VEDANT CHANGE fast_responsive_startup END | 06-10-2026 =====

    def start_slide(self):
        if len(self.image_files) > 1 and not self.is_sliding:
            self.is_sliding = True
            self.slide_offset = 0.0
            self.anim_timer.start(16) # ~60 fps
            
    def update_slide(self):
        self.slide_offset += 25.0 # pixels per frame (controls sliding speed)
        slide_distance = self.width() - 70 # 2 * margin
        if self.slide_offset >= slide_distance:
            self.slide_offset = 0.0
            self.is_sliding = False
            self.anim_timer.stop()
            self.current_img_idx = self.next_img_idx
            self.next_img_idx = (self.next_img_idx + 1) % len(self.image_files)
        self.update()

    def animate_progress(self):
        diff = self.progress - self.displayed_progress
        if abs(diff) > 0.1:
            self.displayed_progress += diff * 0.02  # Slower easing
        else:
            self.displayed_progress = float(self.progress)
            
        self.wave_offset += 0.5
        if self.wave_offset > 1000:
            self.wave_offset -= 1000
            
        self.update()

    def set_progress(self, val):
        self.progress = val
        self.update()

    def set_loading_message(self, message):
        msg_lower = message.lower()
        if "finalizing" in msg_lower:
            self.loading_message = "Finalize !"
        elif "ready" in msg_lower or "complete" in msg_lower:
            self.loading_message = "Ready !"
        else:
            self.loading_message = "Loading !"
        self.update()

    def set_file_info(self, name, size):
        self.file_name = name
        self.file_size = size
        self.update()

    def paintEvent(self, event):
        from PyQt5.QtGui import QPainter, QColor, QPen, QFont, QLinearGradient, QBrush, QPainterPath
        from PyQt5.QtCore import Qt, QRect, QRectF
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        painter.setRenderHint(QPainter.SmoothPixmapTransform)

        rect = self.rect()
        margin = 35 # Margin for shadow
        draw_rect = rect.adjusted(margin, margin, -margin, -margin)

        # Aniket change the code 16-06-2026
        # 1. Draw glowing shadow
        if self.cached_shadow is None:
            from PyQt5.QtGui import QPixmap
            self.cached_shadow = QPixmap(rect.size())
            self.cached_shadow.fill(Qt.transparent)
            shadow_painter = QPainter(self.cached_shadow)
            shadow_painter.setRenderHint(QPainter.Antialiasing)
            for i in range(1, 20):
                opacity = int((20 - i) * 2.5) # Fading out opacity
                shadow_painter.setPen(QPen(QColor(0, 0, 0, opacity), 1))
                shadow_painter.setBrush(Qt.NoBrush)
                shadow_painter.drawRoundedRect(draw_rect.adjusted(-i, -i, i, i), 15, 15)
            shadow_painter.end()

        painter.drawPixmap(0, 0, self.cached_shadow)

        # Define areas
        black_section_height = 140
        image_rect = QRectF(draw_rect.left(), draw_rect.top(), draw_rect.width(), draw_rect.height() - black_section_height)
        black_rect = QRectF(draw_rect.left(), draw_rect.bottom() - black_section_height, draw_rect.width(), black_section_height)

        # 2. Draw Background Image with Clip Path (Top part)
        painter.setClipping(True)
        clip_path = QPainterPath()
        clip_path.addRoundedRect(QRectF(draw_rect), 15, 15)
        painter.setClipPath(clip_path)

        # Base background color
        painter.fillRect(draw_rect, QColor(25, 25, 30))

        # Aniket change the code 16-06-2026
        if self.image_files:
            if self.is_sliding:
                curr_scaled = self.image_files[self.current_img_idx]
                next_scaled = self.image_files[self.next_img_idx]
                
                cx_curr = image_rect.x() + (image_rect.width() - curr_scaled.width()) // 2
                cy_curr = image_rect.y() + (image_rect.height() - curr_scaled.height()) // 2
                
                cx_next = image_rect.x() + (image_rect.width() - next_scaled.width()) // 2
                cy_next = image_rect.y() + (image_rect.height() - next_scaled.height()) // 2
                
                # Draw current image
                painter.save()
                curr_frame = QRectF(image_rect.x() - self.slide_offset, image_rect.y(), image_rect.width(), image_rect.height())
                painter.setClipRect(curr_frame, Qt.IntersectClip)
                painter.drawPixmap(int(cx_curr - self.slide_offset), int(cy_curr), curr_scaled)
                painter.restore()

                # Draw next image
                painter.save()
                next_frame = QRectF(image_rect.x() + image_rect.width() - self.slide_offset, image_rect.y(), image_rect.width(), image_rect.height())
                painter.setClipRect(next_frame, Qt.IntersectClip)
                painter.drawPixmap(int(cx_next + image_rect.width() - self.slide_offset), int(cy_next), next_scaled)
                painter.restore()
            else:
                # Aniket change the code 16-06-2026
                curr_scaled = self.image_files[self.current_img_idx]
                cx_curr = image_rect.x() + (image_rect.width() - curr_scaled.width()) // 2
                cy_curr = image_rect.y() + (image_rect.height() - curr_scaled.height()) // 2
                painter.drawPixmap(int(cx_curr), int(cy_curr), curr_scaled)
        
        # 3. Draw black section at the bottom
        painter.fillRect(black_rect, QColor(15, 15, 18))
        
        painter.setClipping(False)

        # Content in the black section
        y_start = black_rect.top()

        # 4. Logo and BHARAT Text (Top Left of black section)
        logo_size = 65
        logo_x = draw_rect.left() + 25
        logo_y = y_start + 12
        if not self.logo_pixmap.isNull():
            scaled_logo = self.logo_pixmap.scaled(logo_size, logo_size, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            painter.drawPixmap(int(logo_x), int(logo_y), scaled_logo)

        bharat_font = QFont('Segoe UI', 22, QFont.Black)
        painter.setFont(bharat_font)
        bharat_text = "BHARAT"
        bharat_width = painter.fontMetrics().boundingRect(bharat_text).width()
        b_x = logo_x + logo_size + 15
        b_y = logo_y + 45

        gradient = QLinearGradient(b_x, 0, b_x + bharat_width, 0)
        gradient.setColorAt(0.0, QColor(255, 153, 51))   # Orange/Saffron
        gradient.setColorAt(0.45, QColor(255, 255, 255)) # White
        gradient.setColorAt(0.55, QColor(255, 255, 255)) # White
        gradient.setColorAt(1.0, QColor(19, 136, 8))     # Green
        
        painter.setPen(QPen(QBrush(gradient), 1))
        painter.drawText(int(b_x), int(b_y), bharat_text)

        # 5. File Info (Top Right of black section)
        fname_font = QFont('Segoe UI', 13)
        painter.setFont(fname_font)
        painter.setPen(QColor(220, 220, 220))
        fm = painter.fontMetrics()
        elided_fname = fm.elidedText(self.file_name, Qt.ElideRight, 350)
        fname_width = fm.boundingRect(elided_fname).width()
        painter.drawText(int(draw_rect.right() - 25 - fname_width), int(y_start + 38), elided_fname)
        
        fsize_font = QFont('Segoe UI', 13, QFont.Bold)
        painter.setFont(fsize_font)
        painter.setPen(QColor(146, 254, 157)) # Light Green
        fsize_width = painter.fontMetrics().boundingRect(self.file_size).width()
        painter.drawText(int(draw_rect.right() - 25 - fsize_width), int(y_start + 63), self.file_size)

        # 6. Loading Message (Bottom Left of black section)
        if self.displayed_progress < 30:
            display_msg = "Loading !"
        elif self.displayed_progress < 70:
            display_msg = "Processing !"
        elif self.displayed_progress < 95:
            display_msg = "Finalizing !"
        else:
            display_msg = "Ready !"
            
        msg_font = QFont('Segoe UI', 14, QFont.Bold)
        painter.setFont(msg_font)
        painter.setPen(QColor(255, 255, 255))
        painter.drawText(int(draw_rect.left() + 25), int(draw_rect.bottom() - 42), display_msg)

        # 7. Percentage (Bottom Right of black section)
        pct_font = QFont('Segoe UI', 16, QFont.Black)
        painter.setFont(pct_font)
        painter.setPen(QColor(0, 201, 255))
        pct_text = f"{int(self.displayed_progress)}%"
        pct_width = painter.fontMetrics().boundingRect(pct_text).width()
        painter.drawText(int(draw_rect.right() - 25 - pct_width), int(draw_rect.bottom() - 42), pct_text)

        # 8. Linear Progress Bar Track
        bar_height = 14
        bar_rect = QRectF(draw_rect.left() + 25, draw_rect.bottom() - 32, draw_rect.width() - 50, bar_height)
        painter.setBrush(QColor(255, 255, 255, 40))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(bar_rect, bar_height/2, bar_height/2)

        # 9. Linear Progress Bar Fill with Continuous Processing
        if self.displayed_progress > 0:
            fill_width = (self.displayed_progress / 100.0) * bar_rect.width()
            fill_rect = QRectF(bar_rect.x(), bar_rect.y(), fill_width, bar_height)
            
            fill_gradient = QLinearGradient(fill_rect.topLeft(), fill_rect.bottomRight())
            fill_gradient.setColorAt(0, QColor(0, 201, 255))
            fill_gradient.setColorAt(1, QColor(0, 150, 255))
            
            painter.save()
            clip_fill = QPainterPath()
            clip_fill.addRoundedRect(fill_rect, bar_height/2, bar_height/2)
            painter.setClipPath(clip_fill)
            
            # Base Fill
            painter.setBrush(QBrush(fill_gradient))
            painter.drawRect(fill_rect)
            
            # Continuous processing animation (sliding angled stripes)
            from PyQt5.QtGui import QPolygonF
            from PyQt5.QtCore import QPointF
            
            stripe_width = 25
            stripe_spacing = 25
            
            # self.wave_offset increments by 0.5 every 50ms. Multiplying by 3 gives a nice, smooth speed.
            offset = (self.wave_offset * 3) % (stripe_width + stripe_spacing)
            
            painter.setPen(Qt.NoPen)
            painter.setBrush(QColor(255, 255, 255, 75)) # Increased opacity for much better visibility
            
            # Save state before translating for stripes
            painter.save()
            # Shift the painter starting origin to handle the animation offset and over-draw to the left
            painter.translate(fill_rect.x() + offset - (stripe_width + stripe_spacing), fill_rect.y())
            
            x = 0
            while x < fill_rect.width() + (stripe_width + stripe_spacing) * 2:
                poly = QPolygonF([
                    QPointF(x, bar_height),
                    QPointF(x + stripe_width, bar_height),
                    QPointF(x + stripe_width + bar_height, 0),
                    QPointF(x + bar_height, 0)
                ])
                painter.drawPolygon(poly)
                x += stripe_width + stripe_spacing
            
            painter.restore() # Restore translation
            
            # Sweeping Glow Animation (moves independently faster across the bar)
            glow_width = 80
            glow_x = fill_rect.x() + (self.wave_offset * 8) % (fill_width + glow_width * 2) - glow_width
            glow_rect = QRectF(glow_x, fill_rect.y(), glow_width, bar_height)
            
            glow_gradient = QLinearGradient(glow_rect.topLeft(), glow_rect.topRight())
            glow_gradient.setColorAt(0.0, QColor(255, 255, 255, 0))
            glow_gradient.setColorAt(0.5, QColor(255, 255, 255, 220)) # Very bright center
            glow_gradient.setColorAt(1.0, QColor(255, 255, 255, 0))
            
            painter.setBrush(QBrush(glow_gradient))
            painter.drawRect(glow_rect)
            
            painter.restore()
