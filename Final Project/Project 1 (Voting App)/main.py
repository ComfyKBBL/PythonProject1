import sys
from PyQt6.QtWidgets import QApplication
from gui import VotingWindow


def main():
    app = QApplication(sys.argv)

    window = VotingWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()

