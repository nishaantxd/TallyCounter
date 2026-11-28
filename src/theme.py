"""
Theme management for TallyCounter.
Provides light and dark mode stylesheets and theme switching utilities.
"""

# ─────────────────────────────────────────────────────────────────────────────
# LIGHT THEME (Default)
# ─────────────────────────────────────────────────────────────────────────────

LIGHT_APP_STYLE = """
    QMainWindow, QWidget {
        background-color: #f8f8f8;
        color: #2d2d2d;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QPushButton {
        background-color: #fff;
        color: #2d2d2d;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        padding: 6px 18px;
        font-size: 12px;
    }
    QPushButton:hover {
        background-color: #f5f5f5;
        border: 1px solid #d0d0d0;
    }
    QPushButton:pressed {
        background-color: #eee;
    }
"""

LIGHT_STAT_CARD_STYLE = """
    QFrame {
        background-color: #fff;
        border-radius: 10px;
        border: 1px solid #e0e0e0;
    }
"""

LIGHT_STAT_VALUE_STYLE = "color: #ff9500; font-size: 22px; font-weight: bold;"
LIGHT_STAT_LABEL_STYLE = "color: #666; font-size: 11px; font-weight: 500; letter-spacing: 1px;"
LIGHT_MONTH_LABEL_STYLE = "color: #2d2d2d; font-size: 16px; font-weight: bold;"

LIGHT_CONFIG_WINDOW_STYLE = """
    QWidget {
        background-color: #f8f8f8;
        color: #2d2d2d;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QLineEdit {
        background-color: #fff;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        padding: 6px 10px;
        color: #2d2d2d;
        font-size: 13px;
    }
    QLineEdit:focus { border: 1px solid #ff9500; }
    QLineEdit:disabled { color: #999; background-color: #f5f5f5; }
    QListWidget {
        background-color: #fff;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        outline: none;
    }
    QListWidget::item {
        padding: 8px 12px;
        border-bottom: 1px solid #f5f5f5;
    }
    QListWidget::item:selected {
        background-color: #fff3e0;
        color: #ff9500;
    }
    QListWidget::item:hover:!selected { background-color: #f9f9f9; }
    QListWidget:disabled { background-color: #f5f5f5; border-color: #e0e0e0; }
    QPushButton {
        background-color: #fff;
        color: #2d2d2d;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        padding: 7px 18px;
        font-size: 12px;
    }
    QPushButton:hover { background-color: #f5f5f5; border: 1px solid #d0d0d0; }
    QPushButton#saveBtn {
        background-color: #fff3e0;
        border: 1px solid #ff9500;
        color: #ff9500;
        font-weight: bold;
    }
    QPushButton#saveBtn:hover { background-color: #ffe0b2; }
    QPushButton:disabled { color: #999; border-color: #e0e0e0; background-color: #fafafa; }
    QLabel#sectionLabel { color: #666; font-size: 11px; font-weight: 600; letter-spacing: 1px; }
    QLabel#statusLabel { color: #999; font-size: 12px; padding: 4px 0; }
"""

LIGHT_EXPORT_DIALOG_STYLE = """
    QDialog, QWidget {
        background-color: #f8f8f8;
        color: #2d2d2d;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QLabel { background: transparent; }
    QCalendarWidget QAbstractItemView {
        background-color: #fff;
        color: #2d2d2d;
        selection-background-color: #fff3e0;
        selection-color: #ff9500;
        border: none;
    }
    QCalendarWidget QWidget#qt_calendar_navigationbar {
        background-color: #f9f9f9;
        padding: 4px;
    }
    QCalendarWidget QToolButton {
        color: #2d2d2d;
        background-color: transparent;
        font-size: 13px;
        font-weight: bold;
        padding: 4px 8px;
    }
    QCalendarWidget QToolButton:hover {
        background-color: #f0f0f0;
        border-radius: 4px;
    }
    QCalendarWidget QSpinBox {
        background-color: #fff;
        color: #2d2d2d;
        border: 1px solid #e0e0e0;
    }
    QCalendarWidget QAbstractItemView:disabled { color: #999; }
    QTableWidget {
        background-color: #f9f9f9;
        gridline-color: #e0e0e0;
        border: none;
        border-radius: 6px;
        outline: none;
    }
    QTableWidget::item {
        padding: 4px 8px;
        border: none;
    }
    QTableWidget::item:selected {
        background-color: #f9f9f9;
        color: #2d2d2d;
    }
    QHeaderView::section {
        background-color: #f0f0f0;
        color: #666;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 1px;
        padding: 5px 8px;
        border: none;
        border-bottom: 1px solid #e0e0e0;
    }
    QPushButton {
        background-color: #fff;
        color: #2d2d2d;
        border: 1px solid #e0e0e0;
        border-radius: 6px;
        padding: 6px 16px;
        font-size: 12px;
    }
    QPushButton:hover { background-color: #f5f5f5; border: 1px solid #d0d0d0; }
    QPushButton:pressed { background-color: #eee; }
    QPushButton#quickBtn {
        padding: 4px 12px;
        font-size: 11px;
    }
    QPushButton#exportBtn {
        background-color: #fff3e0;
        border: 1px solid #ff9500;
        color: #ff9500;
        font-weight: bold;
        padding: 7px 22px;
    }
    QPushButton#exportBtn:hover { background-color: #ffe0b2; }
    QPushButton#exportBtn:disabled {
        background-color: #f5f5f5;
        border-color: #e0e0e0;
        color: #999;
    }
    QFrame#sep { color: #e0e0e0; }
    QLabel#section { color: #666; font-size: 11px; font-weight: 600; letter-spacing: 1px; }
    QLabel#info { color: #555; font-size: 12px; }
    QScrollBar:vertical {
        background: #f8f8f8;
        width: 8px;
        border-radius: 4px;
    }
    QScrollBar::handle:vertical {
        background: #d0d0d0;
        border-radius: 4px;
        min-height: 20px;
    }
"""

# ─────────────────────────────────────────────────────────────────────────────
# DARK THEME
# ─────────────────────────────────────────────────────────────────────────────

DARK_APP_STYLE = """
    QMainWindow, QWidget {
        background-color: #1a1a1a;
        color: #e0e0e0;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QPushButton {
        background-color: #2d2d2d;
        color: #e0e0e0;
        border: 1px solid #444;
        border-radius: 6px;
        padding: 6px 18px;
        font-size: 12px;
    }
    QPushButton:hover {
        background-color: #3a3a3a;
        border: 1px solid #666;
    }
    QPushButton:pressed {
        background-color: #222;
    }
"""

DARK_STAT_CARD_STYLE = """
    QFrame {
        background-color: #252525;
        border-radius: 10px;
        border: 1px solid #333;
    }
"""

DARK_STAT_VALUE_STYLE = "color: #4ade80; font-size: 22px; font-weight: bold;"
DARK_STAT_LABEL_STYLE = "color: #888; font-size: 11px; font-weight: 500; letter-spacing: 1px;"
DARK_MONTH_LABEL_STYLE = "color: #e0e0e0; font-size: 16px; font-weight: bold;"

DARK_CONFIG_WINDOW_STYLE = """
    QWidget {
        background-color: #1a1a1a;
        color: #e0e0e0;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QLineEdit {
        background-color: #252525;
        border: 1px solid #444;
        border-radius: 6px;
        padding: 6px 10px;
        color: #e0e0e0;
        font-size: 13px;
    }
    QLineEdit:focus { border: 1px solid #4ade80; }
    QLineEdit:disabled { color: #555; background-color: #1e1e1e; }
    QListWidget {
        background-color: #252525;
        border: 1px solid #333;
        border-radius: 6px;
        outline: none;
    }
    QListWidget::item {
        padding: 8px 12px;
        border-bottom: 1px solid #2a2a2a;
    }
    QListWidget::item:selected {
        background-color: #2d4a35;
        color: #4ade80;
    }
    QListWidget::item:hover:!selected { background-color: #2a2a2a; }
    QListWidget:disabled { background-color: #1e1e1e; border-color: #2a2a2a; }
    QPushButton {
        background-color: #2d2d2d;
        color: #e0e0e0;
        border: 1px solid #444;
        border-radius: 6px;
        padding: 7px 18px;
        font-size: 12px;
    }
    QPushButton:hover { background-color: #3a3a3a; border: 1px solid #666; }
    QPushButton#saveBtn {
        background-color: #1a3a24;
        border: 1px solid #4ade80;
        color: #4ade80;
        font-weight: bold;
    }
    QPushButton#saveBtn:hover { background-color: #22502e; }
    QPushButton:disabled { color: #555; border-color: #333; background-color: #222; }
    QLabel#sectionLabel { color: #888; font-size: 11px; font-weight: 600; letter-spacing: 1px; }
    QLabel#statusLabel { color: #666; font-size: 12px; padding: 4px 0; }
"""

DARK_EXPORT_DIALOG_STYLE = """
    QDialog, QWidget {
        background-color: #1a1a1a;
        color: #e0e0e0;
        font-family: 'Segoe UI', Arial, sans-serif;
    }
    QLabel { background: transparent; }
    QCalendarWidget QAbstractItemView {
        background-color: #252525;
        color: #e0e0e0;
        selection-background-color: #2d4a35;
        selection-color: #4ade80;
        border: none;
    }
    QCalendarWidget QWidget#qt_calendar_navigationbar {
        background-color: #1e1e1e;
        padding: 4px;
    }
    QCalendarWidget QToolButton {
        color: #e0e0e0;
        background-color: transparent;
        font-size: 13px;
        font-weight: bold;
        padding: 4px 8px;
    }
    QCalendarWidget QToolButton:hover {
        background-color: #2a2a2a;
        border-radius: 4px;
    }
    QCalendarWidget QSpinBox {
        background-color: #252525;
        color: #e0e0e0;
        border: 1px solid #444;
    }
    QCalendarWidget QAbstractItemView:disabled { color: #555; }
    QTableWidget {
        background-color: #1e1e1e;
        gridline-color: #2a2a2a;
        border: none;
        border-radius: 6px;
        outline: none;
    }
    QTableWidget::item {
        padding: 4px 8px;
        border: none;
    }
    QTableWidget::item:selected {
        background-color: #1e1e1e;
        color: #e0e0e0;
    }
    QHeaderView::section {
        background-color: #252525;
        color: #888;
        font-size: 11px;
        font-weight: 600;
        letter-spacing: 1px;
        padding: 5px 8px;
        border: none;
        border-bottom: 1px solid #333;
    }
    QPushButton {
        background-color: #2d2d2d;
        color: #e0e0e0;
        border: 1px solid #444;
        border-radius: 6px;
        padding: 6px 16px;
        font-size: 12px;
    }
    QPushButton:hover { background-color: #3a3a3a; border: 1px solid #666; }
    QPushButton:pressed { background-color: #222; }
    QPushButton#quickBtn {
        padding: 4px 12px;
        font-size: 11px;
    }
    QPushButton#exportBtn {
        background-color: #1a3a24;
        border: 1px solid #4ade80;
        color: #4ade80;
        font-weight: bold;
        padding: 7px 22px;
    }
    QPushButton#exportBtn:hover { background-color: #22502e; }
    QPushButton#exportBtn:disabled {
        background-color: #1a1a1a;
        border-color: #333;
        color: #555;
    }
    QFrame#sep { color: #333; }
    QLabel#section { color: #888; font-size: 11px; font-weight: 600; letter-spacing: 1px; }
    QLabel#info { color: #aaa; font-size: 12px; }
    QScrollBar:vertical {
        background: #1a1a1a;
        width: 8px;
        border-radius: 4px;
    }
    QScrollBar::handle:vertical {
        background: #444;
        border-radius: 4px;
        min-height: 20px;
    }
"""


def get_theme_styles(theme_name: str) -> dict:
    """Return a dict of stylesheet components for the light theme."""
    return {
        "app": LIGHT_APP_STYLE,
        "stat_card": LIGHT_STAT_CARD_STYLE,
        "stat_value": LIGHT_STAT_VALUE_STYLE,
        "stat_label": LIGHT_STAT_LABEL_STYLE,
        "month_label": LIGHT_MONTH_LABEL_STYLE,
        "config_window": LIGHT_CONFIG_WINDOW_STYLE,
        "export_dialog": LIGHT_EXPORT_DIALOG_STYLE,
    }
