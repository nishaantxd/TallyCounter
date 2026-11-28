from PyQt6.QtWidgets import QWidget, QGridLayout, QLabel, QMessageBox, QVBoxLayout, QFrame, QGraphicsDropShadowEffect
from PyQt6.QtCore import Qt, QDate, QPropertyAnimation, QEasingCurve, QRect, QPropertyAnimation as CorePropertyAnimation
from PyQt6.QtGui import QColor, QFont
from datetime import datetime
from database import get_business_day_str

CELL_SIZE = 48
CELL_HEIGHT = 70   # 48 date box + 4 gap + 18 count pill
CELL_RADIUS = 8
PILL_RADIUS = 5

DAY_LABEL_STYLE_LIGHT = """
    QLabel {
        color: #5a5a5a;
        font-size: 11px;
        font-weight: 600;
        padding: 4px 0;
    }
"""


class ClickableCell(QWidget):
    """Two-piece cell: thick square box for the date, thin pill for the count."""
    def __init__(self, date, parent=None, heatmap=None):
        super().__init__(parent)
        self.date = date
        self.click_callback = None
        self.heatmap = heatmap
        self.setCursor(Qt.CursorShape.PointingHandCursor)
        self._is_hovered = False
        self._shadow = None
        self._glow_shadow = None
        self._base_geometry = None
        self._scale_animation = None
        self._glow_animation = None
        self._press_animation = None
        self.setMouseTracking(True)
        self.setAttribute(Qt.WidgetAttribute.WA_Hover, True)

        lay = QVBoxLayout(self)
        lay.setContentsMargins(0, 0, 0, 0)
        lay.setSpacing(4)

        # ── Thick box: date number ──────────────────────────────────────────
        self.date_box = QFrame()
        self.date_box.setObjectName("dateBox")
        self.date_box.setFixedSize(CELL_SIZE, CELL_SIZE)
        db_lay = QVBoxLayout(self.date_box)
        db_lay.setContentsMargins(0, 0, 0, 0)
        self.day_lbl = QLabel(str(date.day()))
        self.day_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        day_font = QFont()
        day_font.setPointSize(11)
        day_font.setBold(True)
        self.day_lbl.setFont(day_font)
        self.day_lbl.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        db_lay.addWidget(self.day_lbl)

        # ── Thin pill: count ────────────────────────────────────────────────
        self.count_box = QFrame()
        self.count_box.setObjectName("countBox")
        self.count_box.setFixedSize(CELL_SIZE, 18)
        cb_lay = QVBoxLayout(self.count_box)
        cb_lay.setContentsMargins(0, 0, 0, 0)
        self.count_lbl = QLabel("")
        self.count_lbl.setAlignment(Qt.AlignmentFlag.AlignCenter)
        count_font = QFont()
        count_font.setPointSize(7)
        count_font.setBold(True)
        self.count_lbl.setFont(count_font)
        self.count_lbl.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents)
        cb_lay.addWidget(self.count_lbl)

        lay.addWidget(self.date_box)
        lay.addWidget(self.count_box)

    def _apply_premium_shadow(self):
        """Apply layered premium shadow for Apple liquid-glass aesthetic."""
        # Primary soft shadow (main elevation)
        shadow = QGraphicsDropShadowEffect(self)
        shadow.setColor(QColor(0, 0, 0, 45))
        shadow.setBlurRadius(16)
        shadow.setOffset(0, 8)
        self.setGraphicsEffect(shadow)
        self._shadow = shadow

    def _remove_shadow(self):
        """Remove shadow effect."""
        if self._shadow:
            self.setGraphicsEffect(None)
            self._shadow = None

    def enterEvent(self, event):
        """Hover enter - premium Apple-style animation."""
        self._is_hovered = True
        self._apply_premium_shadow()
        
        # Notify heatmap to blur background
        if self.heatmap:
            self.heatmap.set_blur_effect(True)
        
        # Store base geometry on first hover
        if self._base_geometry is None:
            self._base_geometry = self.geometry()
        
        # Ultra-smooth scale animation with OutExpo easing
        if self._scale_animation:
            self._scale_animation.stop()
        
        self._scale_animation = QPropertyAnimation(self, b"geometry")
        self._scale_animation.setDuration(400)
        self._scale_animation.setEasingCurve(QEasingCurve.Type.OutExpo)
        
        current_geom = self.geometry()
        scale_amount = 16
        scaled_geom = QRect(
            current_geom.x(),
            current_geom.y(),
            current_geom.width() + scale_amount,
            current_geom.height() + scale_amount
        )
        
        self._scale_animation.setStartValue(current_geom)
        self._scale_animation.setEndValue(scaled_geom)
        self._scale_animation.start()
        
        super().enterEvent(event)

    def leaveEvent(self, event):
        """Hover leave - smooth return to normal state."""
        self._is_hovered = False
        self._remove_shadow()
        
        # Notify heatmap to remove blur
        if self.heatmap:
            self.heatmap.set_blur_effect(False)
        
        # Smooth scale animation back to normal
        if self._scale_animation:
            self._scale_animation.stop()
        
        self._scale_animation = QPropertyAnimation(self, b"geometry")
        self._scale_animation.setDuration(400)
        self._scale_animation.setEasingCurve(QEasingCurve.Type.InOutQuad)
        
        current_geom = self.geometry()
        if self._base_geometry:
            self._scale_animation.setStartValue(current_geom)
            self._scale_animation.setEndValue(self._base_geometry)
            self._scale_animation.start()
        
        super().leaveEvent(event)

    def mousePressEvent(self, event):
        """Press animation - gentle tactile feedback."""
        if self._is_hovered:
            # Subtle scale-down on press
            if self._press_animation:
                self._press_animation.stop()
            
            self._press_animation = QPropertyAnimation(self, b"geometry")
            self._press_animation.setDuration(120)
            self._press_animation.setEasingCurve(QEasingCurve.Type.InQuad)
            
            current_geom = self.geometry()
            press_geom = QRect(
                current_geom.x() + 2,
                current_geom.y() + 2,
                current_geom.width() - 4,
                current_geom.height() - 4
            )
            
            self._press_animation.setStartValue(current_geom)
            self._press_animation.setEndValue(press_geom)
            self._press_animation.start()
        
        # Trigger callback
        if self.click_callback:
            self.click_callback(self.date)
        
        super().mousePressEvent(event)
class CalendarHeatmap(QWidget):
    def __init__(self, parent=None, theme="light"):
        super().__init__(parent)
        self.current_date = QDate.currentDate()
        self.theme = theme
        self.data = {}
        self.db = None
        self.live_count = None
        self._blur_opacity_anim = None  # Animation for blur effect
        self.init_ui()

    def init_ui(self):
        outer = QVBoxLayout(self)
        outer.setContentsMargins(0, 0, 0, 0)
        outer.setAlignment(Qt.AlignmentFlag.AlignHCenter | Qt.AlignmentFlag.AlignTop)

        self.container = QWidget()
        # Use a flexible width that adapts but has a reasonable max
        self.container.setMaximumWidth(CELL_SIZE * 7 + 6 * 12)  # 7 cells + 6 gaps of 12px (increased for spacing)
        self.grid = QGridLayout(self.container)
        self.grid.setSpacing(12)  # Increased from 10px to prevent overflow on low-res
        self.grid.setContentsMargins(4, 4, 4, 4)  # Add small margin to prevent edge clipping

        outer.addWidget(self.container)
        self.update_calendar()

    def set_blur_effect(self, enabled):
        """Apply or remove blur effect to calendar grid with smooth animation."""
        if enabled:
            # Apply semi-transparent overlay effect
            self.container.setGraphicsEffect(None)  # Clear any existing effect
            # Use stylesheet to apply opacity reduction
            if self._blur_opacity_anim:
                self._blur_opacity_anim.stop()
            self._blur_opacity_anim = CorePropertyAnimation(self.container, b"windowOpacity")
            self._blur_opacity_anim.setDuration(150)
            self._blur_opacity_anim.setStartValue(1.0)
            self._blur_opacity_anim.setEndValue(0.6)
            self._blur_opacity_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
            self._blur_opacity_anim.start()
        else:
            # Remove blur effect
            if self._blur_opacity_anim:
                self._blur_opacity_anim.stop()
            self._blur_opacity_anim = CorePropertyAnimation(self.container, b"windowOpacity")
            self._blur_opacity_anim.setDuration(150)
            self._blur_opacity_anim.setStartValue(self.container.windowOpacity())
            self._blur_opacity_anim.setEndValue(1.0)
            self._blur_opacity_anim.setEasingCurve(QEasingCurve.Type.InOutQuad)
            self._blur_opacity_anim.start()

    def set_data(self, data, db=None, live_count=None):
        self.data = data
        self.db = db
        self.live_count = live_count
        self.update_calendar()

    def update_calendar(self):
        for i in reversed(range(self.grid.count())):
            w = self.grid.itemAt(i).widget()
            if w:
                w.setParent(None)

        days_in_month = self.current_date.daysInMonth()
        first_day = QDate(self.current_date.year(), self.current_date.month(), 1)
        first_day_of_week = first_day.dayOfWeek() - 1  # Monday=0

        days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
        day_style = DAY_LABEL_STYLE_LIGHT
        for i, day in enumerate(days):
            label = QLabel(day)
            label.setAlignment(Qt.AlignmentFlag.AlignCenter)
            label.setFixedHeight(28)
            label.setStyleSheet(day_style)
            self.grid.addWidget(label, 0, i)

        max_val = max(self.data.values()) if self.data else 1

        row = 1
        col = first_day_of_week
        for day in range(1, days_in_month + 1):
            date = QDate(self.current_date.year(), self.current_date.month(), day)
            count = self.data.get(date, 0)
            color = self.get_color_for_count(count, max_val)
            cell = self.create_cell(date, count, color)
            self.grid.addWidget(cell, row, col)
            col += 1
            if col > 6:
                col = 0
                row += 1

        for i in range(7):
            self.grid.setColumnStretch(i, 1)

    def get_color_for_count(self, count, max_val):
        if count == 0:
            return None
        ratio = count / max_val
        # Modern orange/gold gradient: low=light orange, high=deep orange
        r = int(255)  # Keep red channel high for orange tones
        g = int(140 + 30 * (1 - ratio))  # Reduce green for darker orange at high values
        b = int(0 + 50 * (1 - ratio))  # Add slight blue for depth
        return QColor(r, g, b)

    def create_cell(self, date, count, color):
        cell = ClickableCell(date, heatmap=self)
        cell.setFixedSize(CELL_SIZE, CELL_HEIGHT)

        # Check if this is today's business day
        today_business_day = get_business_day_str()
        today_date = QDate.fromString(today_business_day, 'yyyy-MM-dd')
        is_today = (date == today_date)

        if color is None:
            # No data — light, subtle cells
            if is_today:
                # Highlight today with soft peach
                bg_color = "#ffe8d4"
                border_color = "#ffc9a8"
                hover_bg = "#ffd9bd"
            else:
                # Muted light gray
                bg_color = "#f5f5f5"
                border_color = "#e8e8e8"
                hover_bg = "#eee"
            
            cell.setStyleSheet(f"""
                QWidget {{ background: transparent; }}
                QFrame#dateBox {{
                    background-color: {bg_color};
                    border: 2px solid {border_color};
                    border-radius: {CELL_RADIUS}px;
                }}
                QFrame#dateBox:hover {{
                    background-color: {hover_bg};
                    border: 2px solid {border_color};
                }}
                QFrame#countBox {{
                    background-color: #fafafa;
                    border: 1px solid {border_color};
                    border-radius: {PILL_RADIUS}px;
                }}
            """)
            text_color = "#9e9e9e"
            cell.day_lbl.setStyleSheet(f"color: {text_color}; background: transparent;")
            cell.count_lbl.setStyleSheet("color: transparent; background: transparent;")
        else:
            # Has data — orange/gold with modern light appearance
            base_color = color
            if is_today:
                # Brighten today's cells slightly
                base_color = color.lighter(110)
            
            # Use warm colors from palette - orange gradient
            cell.setStyleSheet(f"""
                QWidget {{ background: transparent; }}
                QFrame#dateBox {{
                    background-color: {base_color.name()};
                    border: 2px solid {base_color.darker(120).name()};
                    border-radius: {CELL_RADIUS}px;
                }}
                QFrame#dateBox:hover {{
                    background-color: {base_color.darker(110).name()};
                    border: 2px solid {base_color.darker(130).name()};
                }}
                QFrame#countBox {{
                    background-color: {base_color.darker(115).name()};
                    border: 1px solid {base_color.darker(140).name()};
                    border-radius: {PILL_RADIUS}px;
                }}
            """)
            cell.day_lbl.setStyleSheet("color: #2d2d2d; background: transparent;")
            cell.count_lbl.setStyleSheet("color: #2d2d2d; background: transparent;")
            cell.count_lbl.setText(str(count))

        # Enhanced tooltip with today indicator
        tooltip = f"Date: {date.toString('yyyy-MM-dd')}\nMax Count: {count}"
        if is_today:
            tooltip += " (Today)"
        cell.setToolTip(tooltip)
        cell.click_callback = self.show_day_info
        return cell

    def show_day_info(self, date):
        date_str = date.toString('yyyy-MM-dd')
        max_count = None
        if self.db:
            try:
                result = self.db.conn.execute(
                    "SELECT max_instances FROM daily_counts WHERE date = ?", (date_str,)
                ).fetchone()
                if result:
                    max_count = result[0]
            except Exception:
                pass
        today_str = QDate.currentDate().toString('yyyy-MM-dd')
        current_count = self.live_count if (date_str == today_str and self.live_count is not None) else 'N/A'
        max_display = max_count if max_count is not None else 'None'
        QMessageBox.information(
            self, "Day Info",
            f"Date:              {date_str}\nMax Instances:  {max_display}\nCurrent:           {current_count}"
        )

    def next_month(self):
        self.current_date = self.current_date.addMonths(1)
        self.update_calendar()

    def prev_month(self):
        self.current_date = self.current_date.addMonths(-1)
        self.update_calendar()

