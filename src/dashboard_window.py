import os
import psutil
from datetime import datetime
from PyQt6.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
                              QLabel, QPushButton, QFrame)
from PyQt6.QtCore import QTimer, QDate, Qt, pyqtSignal
from PyQt6.QtGui import QFont, QIcon
from heatmap_widget import CalendarHeatmap
from database import Database, get_business_day_str
from export_dialog import ExportDialog
from theme import get_theme_styles


def make_stat_card(title, initial_value, styles):
    """Create a stat card with the given styles."""
    frame = QFrame()
    frame.setStyleSheet(styles["stat_card"])
    frame.setFixedHeight(80)
    layout = QVBoxLayout(frame)
    layout.setContentsMargins(16, 10, 16, 10)
    layout.setSpacing(2)
    title_lbl = QLabel(title.upper())
    title_lbl.setStyleSheet(styles["stat_label"])
    value_lbl = QLabel(initial_value)
    value_lbl.setStyleSheet(styles["stat_value"])
    layout.addWidget(title_lbl)
    layout.addWidget(value_lbl)
    return frame, value_lbl


class DashboardWindow(QMainWindow):
    refresh_requested = pyqtSignal()
    theme_changed = pyqtSignal(str)  # Signal to notify when theme changes

    def __init__(self, theme="light"):
        super().__init__()
        self.db = Database()
        self.current_theme = theme
        self.styles = get_theme_styles(theme)
        
        # Prime CPU percent so first read is non-zero
        psutil.cpu_percent(interval=None)
        self.init_ui()
        self.load_heatmap_data()

        self.time_timer = QTimer(self)
        self.time_timer.timeout.connect(self.update_current_time)
        self.time_timer.start(1000)

        # Update CPU/RAM every 2 seconds (efficient, non-blocking)
        self.sys_timer = QTimer(self)
        self.sys_timer.timeout.connect(self.update_system_stats)
        self.sys_timer.start(2000)

    def init_ui(self):
        self.setWindowTitle('Tally Counter')
        self.setMinimumSize(900, 700)
        self.setStyleSheet(self.styles["app"])

        icon_path = os.path.join(os.path.dirname(__file__), "icon.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))

        central = QWidget()
        self.setCentralWidget(central)
        root = QVBoxLayout(central)
        root.setContentsMargins(24, 20, 24, 20)
        root.setSpacing(16)

        # --- Stat Cards Row ---
        cards_layout = QHBoxLayout()
        cards_layout.setSpacing(12)

        time_card, self.current_time_label = make_stat_card("System Time", datetime.now().strftime('%H:%M:%S'), self.styles)
        count_card, self.current_count_label = make_stat_card("Running Now", "N/A", self.styles)
        max_card, self.today_max_label = make_stat_card("Today's Max", "N/A", self.styles)
        cpu_card, self.cpu_label = make_stat_card("CPU Usage", "...", self.styles)
        ram_card, self.ram_label = make_stat_card("RAM Usage", "...", self.styles)

        cards_layout.addWidget(time_card)
        cards_layout.addWidget(count_card)
        cards_layout.addWidget(max_card)
        cards_layout.addWidget(cpu_card)
        cards_layout.addWidget(ram_card)
        root.addLayout(cards_layout)

        # --- Separator ---
        sep = QFrame()
        sep.setFrameShape(QFrame.Shape.HLine)
        sep.setStyleSheet("color: #333;" if self.current_theme == "dark" else "color: #ddd;")
        root.addWidget(sep)

        # --- Month Navigation ---
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(0, 0, 0, 0)

        left_widget = QWidget()
        left_widget.setFixedWidth(220)
        left_layout = QHBoxLayout(left_widget)
        left_layout.setContentsMargins(0, 0, 0, 0)
        left_layout.setSpacing(6)
        prev_btn = QPushButton("\u2039 Prev")
        prev_btn.setFixedWidth(80)
        prev_btn.clicked.connect(self.prev_month_action)
        left_layout.addWidget(prev_btn)
        left_layout.addStretch()

        self.month_label = QLabel()
        self.month_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.month_label.setStyleSheet(self.styles["month_label"])

        right_widget = QWidget()
        right_widget.setFixedWidth(220)
        right_layout = QHBoxLayout(right_widget)
        right_layout.setContentsMargins(0, 0, 0, 0)
        right_layout.setSpacing(6)
        _icon_btn_style = (
            "font-size: 16px; padding: 0; "
            "font-family: 'Segoe UI Symbol', 'Segoe UI';"
        )
        
        refresh_btn = QPushButton("\u21ba")   # ↺ anticlockwise circle
        refresh_btn.setFixedSize(32, 32)
        refresh_btn.setStyleSheet(_icon_btn_style)
        refresh_btn.setToolTip("Re-count instances now")
        refresh_btn.clicked.connect(self.refresh_requested)
        export_btn = QPushButton("\u2b07")    # ⬇ downwards arrow
        export_btn.setFixedSize(32, 32)
        export_btn.setStyleSheet(_icon_btn_style)
        export_btn.setToolTip("Export data to CSV")
        export_btn.clicked.connect(self.open_export_dialog)
        next_btn = QPushButton("Next \u203a")
        next_btn.setFixedWidth(80)
        next_btn.clicked.connect(self.next_month_action)
        right_layout.addStretch()
        right_layout.addWidget(refresh_btn)
        right_layout.addWidget(export_btn)
        right_layout.addWidget(next_btn)

        nav_layout.addWidget(left_widget)
        nav_layout.addWidget(self.month_label, 1)
        nav_layout.addWidget(right_widget)
        root.addLayout(nav_layout)

        # --- Heatmap (centered) ---
        self.heatmap = CalendarHeatmap(theme=self.current_theme)
        root.addWidget(self.heatmap, alignment=Qt.AlignmentFlag.AlignHCenter)
        root.addStretch()

        self.update_current_time()
        self.update_month_label()

    def update_current_time(self):
        self.current_time_label.setText(datetime.now().strftime('%H:%M:%S'))

    def update_system_stats(self):
        cpu = psutil.cpu_percent(interval=None)
        ram = psutil.virtual_memory()
        self.cpu_label.setText(f"{cpu:.1f}%")
        used_gb = ram.used / (1024 ** 3)
        total_gb = ram.total / (1024 ** 3)
        self.ram_label.setText(f"{used_gb:.1f} / {total_gb:.1f} GB")

    def update_live_counts(self, current_count):
        self.current_count_label.setText(str(current_count))
        today_str = get_business_day_str()
        max_count_today = self.db.get_counts_for_month(datetime.now().year, datetime.now().month)
        today_data = [item for item in max_count_today if item[0] == today_str]
        self.today_max_label.setText(str(today_data[0][1]) if today_data else "0")
        self.heatmap.set_data(self.heatmap.data, db=self.db, live_count=current_count)

    def load_heatmap_data(self):
        year = self.heatmap.current_date.year()
        month = self.heatmap.current_date.month()
        counts = self.db.get_counts_for_month(year, month)
        data_for_heatmap = {}
        for date_str, count in counts:
            q_date = QDate.fromString(date_str, 'yyyy-MM-dd')
            data_for_heatmap[q_date] = count
        self.heatmap.set_data(data_for_heatmap, db=self.db, live_count=self.get_live_count())
        self.update_month_label()

    def get_live_count(self):
        try:
            return int(self.current_count_label.text())
        except Exception:
            return None

    def open_export_dialog(self):
        dlg = ExportDialog(self.db, self, theme=self.current_theme)
        dlg.exec()

    def prev_month_action(self):
        self.heatmap.prev_month()
        self.load_heatmap_data()

    def next_month_action(self):
        self.heatmap.next_month()
        self.load_heatmap_data()
        
    def update_month_label(self):
        self.month_label.setText(self.heatmap.current_date.toString("MMMM yyyy"))

    def toggle_theme(self):
        """Toggle between light and dark themes."""
        self.current_theme = "dark" if self.current_theme == "light" else "light"
        self.styles = get_theme_styles(self.current_theme)
        self.db.set_config("theme", self.current_theme)
        self.theme_changed.emit(self.current_theme)
        # Refresh UI
        self.setStyleSheet(self.styles["app"])
        # Update separator color
        if self.findChild(QFrame, "separator"):
            sep = self.findChild(QFrame, "separator")
            sep.setStyleSheet("color: #333;" if self.current_theme == "dark" else "color: #ddd;")

    def closeEvent(self, event):
        # Hide the window instead of closing it (tray app stays alive)
        event.ignore()
        self.hide()

