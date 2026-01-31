import sys
try:
    from PySide6.QtWidgets import QApplication, QLabel
    print("PySide6 imported successfully.")
    app = QApplication(sys.argv)
    label = QLabel("Hello World")
    print("App created successfully.")
except Exception as e:
    import traceback
    traceback.print_exc()
