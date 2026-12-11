import os
import json
from datetime import datetime
from PyQt5.QtCore import QObject, QEvent
from PyQt5.QtWidgets import (QPushButton, QDialog, QAbstractItemView, QWidget, 
                             QTabBar, QCheckBox, QRadioButton, QComboBox)

_log_file_path = None
_current_username = "Guest"

def setup_session_logger(user_id, username):
    """
    Initializes the session logger by creating the log directory and file.
    Logs the SESSION_START event.
    """
    global _log_file_path, _current_username
    _current_username = username
    
    # Ensure the user's directory exists
    log_dir = os.path.join(r"C:\3D_Tool\user", str(user_id))
    os.makedirs(log_dir, exist_ok=True)
    
    # Set the log file path to session_logs.json in the user's folder
    _log_file_path = os.path.join(log_dir, "session_logs.json")
    
    # Clear old session data
    try:
        with open(_log_file_path, "w", encoding="utf-8") as f:
            pass # Truncate file
    except Exception as e:
        print(f"Error clearing session log: {e}")
    
    # Log the session start
    log_user_action("SESSION_START", "User logged in")

def log_user_action(action_type, details):
    """
    Appends a new JSON object representing a user action to the log file.
    """
    if not _log_file_path:
        return # Logger not setup yet
        
    try:
        log_entry = {
            "timestamp": datetime.now().isoformat(),
            "user": _current_username,
            "action_type": action_type,
            "details": details
        }
        
        # Append as a single JSON line
        with open(_log_file_path, "a", encoding="utf-8") as f:
            f.write(json.dumps(log_entry) + "\n")
    except Exception as e:
        print(f"Error writing to session log: {e}")

class UserActionTracker(QObject):
    """
    A Global Event Filter that intercepts all Qt events to track user actions
    like button clicks and opening dialogs.
    """
    def eventFilter(self, obj, event):
        try:
            # Catch mouse clicks
            if event.type() == QEvent.MouseButtonRelease:
                if isinstance(obj, QPushButton):
                    btn_text = obj.text().replace('&', '').strip()
                    
                    # Special handling for Eye (Layer Toggle) buttons
                    if btn_text in ["\U0001F441", "\U0001F441\uFE0F\u200D\U0001F5E8\uFE0F"]:
                        layer_name = "Unknown Layer"
                        if hasattr(obj, 'parent') and obj.parent():
                            from PyQt5.QtWidgets import QLabel
                            for child in obj.parent().children():
                                if isinstance(child, QLabel):
                                    layer_name = child.text().strip()
                                    break
                        action = "Show Layer" if btn_text == "\U0001F441\uFE0F\u200D\U0001F5E8\uFE0F" else "Hide Layer"
                        log_user_action("LAYER_TOGGLE", f"{action}: '{layer_name}'")
                    else:
                        if not btn_text:
                            btn_text = obj.objectName() or "Unknown Button"
                        log_user_action("BUTTON_CLICK", f"Clicked '{btn_text}'")
                    
                elif isinstance(obj, (QCheckBox, QRadioButton)):
                    btn_text = obj.text().replace('&', '').strip()
                    
                    # If checkbox has no text, try to find a sibling QLabel (used in worksheet lists)
                    if not btn_text and hasattr(obj, 'parent') and obj.parent():
                        from PyQt5.QtWidgets import QLabel
                        import re
                        for child in obj.parent().children():
                            if isinstance(child, QLabel):
                                text = child.text()
                                text = re.sub(r'<[^>]+>', ' ', text)
                                btn_text = ' '.join(text.split()).strip()
                                break
                                
                    if not btn_text:
                        btn_text = obj.objectName() or "Unknown Toggle"
                    log_user_action("TOGGLE", f"Toggled '{btn_text}'")
                    
                elif isinstance(obj, QTabBar):
                    tab_index = obj.tabAt(event.pos())
                    if tab_index >= 0:
                        tab_text = obj.tabText(tab_index)
                        log_user_action("TAB_CLICK", f"Selected tab '{tab_text}'")
                        
                elif isinstance(obj, QComboBox):
                    list_name = obj.objectName() or obj.__class__.__name__
                    log_user_action("COMBOBOX_CLICK", f"Clicked combobox {list_name}")
                    
                elif isinstance(obj, QWidget) and hasattr(obj, 'parent') and obj.parent() is not None:
                    parent = obj.parent()
                    if isinstance(parent, QAbstractItemView):
                        index = parent.indexAt(event.pos())
                        if index.isValid():
                            item_text = index.data()
                            if item_text is not None:
                                list_name = parent.objectName() or parent.__class__.__name__
                                log_user_action("ITEM_SELECT", f"Selected '{str(item_text)}' in {list_name}")
                
            # Catch dialog openings
            elif event.type() == QEvent.Show and isinstance(obj, QDialog):
                title = obj.windowTitle().strip()
                if not title:
                    title = obj.objectName() or "Unknown Dialog"
                log_user_action("DIALOG_OPEN", f"Opened '{title}'")
                
        except Exception as e:
            # Don't let tracking errors crash the application
            print(f"Error in UserActionTracker: {e}")
            
        # ALWAYS return False so the event continues to be processed by the actual widget
        return False
