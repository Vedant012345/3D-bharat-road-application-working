import sys
import os

project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if project_root not in sys.path:
    sys.path.insert(0, project_root)

from PyQt5.QtWidgets import QApplication
from dialogs import DrainageAssetsLibraryDialog, DRAINAGE_ASSETS_DATA

app = QApplication(sys.argv)

print(f"Total assets: {len(DRAINAGE_ASSETS_DATA)}")
ids = [a['id'] for a in DRAINAGE_ASSETS_DATA]
print("IDs:", ids)
assert "DR-MNH-006" in ids, "DR-MNH-006 missing!"
assert "DR-MNH-007" in ids, "DR-MNH-007 missing!"
assert "DR-MNH-008" in ids, "DR-MNH-008 missing!"

a6 = next(a for a in DRAINAGE_ASSETS_DATA if a['id'] == 'DR-MNH-006')
a7 = next(a for a in DRAINAGE_ASSETS_DATA if a['id'] == 'DR-MNH-007')
a8 = next(a for a in DRAINAGE_ASSETS_DATA if a['id'] == 'DR-MNH-008')

print("DR-MNH-006 icon_type:", a6['icon_type'])
print("DR-MNH-007 icon_type:", a7['icon_type'])
print("DR-MNH-008 icon_type:", a8['icon_type'])

assert a6['icon_type'] == 'manhole_cylindrical'
assert a7['icon_type'] == 'manhole_cylindrical_3way'
assert a8['icon_type'] == 'manhole_cylindrical_4way'

# Instantiate the dialog
dlg = DrainageAssetsLibraryDialog(parent=None)
print("Dialog instantiated successfully!")

# Select Manholes & Chambers category to view all manholes
dlg._on_category_selected('Manholes & Chambers')
print(f"Manhole cards showing: {len(dlg.card_widgets)}")

# Select DR-MNH-007
dlg.selected_asset = a7
dlg._update_inspector()
print("DR-MNH-007 Inspector text:")
for k, w in dlg.insp_field_widgets.items():
    print(f"  {k}: {w.text()}")

# Select DR-MNH-008
dlg.selected_asset = a8
dlg._update_inspector()
print("DR-MNH-008 Inspector text:")
for k, w in dlg.insp_field_widgets.items():
    print(f"  {k}: {w.text()}")

# Render dialog to screenshot
dlg.show()
app.processEvents()

pix = dlg.grab()
out_img = os.path.join(os.path.dirname(__file__), "live_dialog_cylindrical_fixed.png")
pix.save(out_img)
print(f"Saved dialog screenshot to {out_img}")
dlg.close()
print("All verifications passed!")
