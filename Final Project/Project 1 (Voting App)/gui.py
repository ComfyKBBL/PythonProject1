

from PyQt6.QtWidgets import (
    QWidget,
    QLabel,
    QLineEdit,
    QPushButton,
    QRadioButton,
    QButtonGroup,
    QTextEdit,
    QVBoxLayout,
    QHBoxLayout,
    QGroupBox
)

from PyQt6.QtCore import Qt
import logic

class VotingWindow(QWidget):
    """
    A GUI application that allows users to vote for video games
    and view the voting results.
    """
    def __init__(self) -> None:
        """Initializes the voting window."""
        super().__init__()

        self.setWindowTitle("Video Game Voting Application")
        self.setFixedSize(600, 600)

        self.create_gui()

    def create_gui(self) -> None:
        """
        Creates and organizes all GUI widgets and layouts.
        """
        main_layout = QVBoxLayout()

        title_label = QLabel("Video Game Voting Application")
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("font-size: 24px; font-weight: bold; padding: 10px;")

        main_layout.addWidget(title_label)
        id_layout = QHBoxLayout()

        id_label = QLabel("Voter ID:")
        id_label.setStyleSheet("font-size: 16px;")

        self.id_input = QLineEdit()
        self.id_input.setPlaceholderText("Enter voter ID")
        self.id_input.setMaxLength(20)

        id_layout.addWidget(id_label)
        id_layout.addWidget(self.id_input)

        main_layout.addLayout(id_layout)

        video_game_group = QGroupBox("Video Games")
        video_game_layout = QVBoxLayout()

        self.video_game_buttons = QButtonGroup(self)

        self.Apex = QRadioButton("1: Apex")
        self.COD_Votes = QRadioButton("2: Call of Duty")
        self.MineCraft = QRadioButton("3: MineCraft")

        self.video_game_buttons.addButton(self.Apex, 1)
        self.video_game_buttons.addButton(self.COD_Votes, 2)
        self.video_game_buttons.addButton(self.MineCraft, 3)

        video_game_layout.addWidget(self.Apex)
        video_game_layout.addWidget(self.COD_Votes)
        video_game_layout.addWidget(self.MineCraft)

        video_game_group.setLayout(video_game_layout)

        main_layout.addWidget(video_game_group)

        self.submit_button = QPushButton("SUBMIT VOTE")
        self.submit_button.setStyleSheet("font-size: 18px; padding: 8px;")

        self.submit_button.clicked.connect(self.submit_vote)
        main_layout.addWidget(self.submit_button)

        self.message_label = QLabel("")
        self.message_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.message_label.setStyleSheet("font-size: 18px;")

        main_layout.addWidget(self.message_label)

        results_label = QLabel("VOTING RESULTS")
        results_label.setStyleSheet("font-size: 16px; font-weight: bold;")

        main_layout.addWidget(results_label)

        self.results_display = QTextEdit()
        self.results_display.setReadOnly(True)
        self.results_display.setMinimumHeight(150)

        main_layout.addWidget(self.results_display)

        self.setLayout(main_layout)

        self.update_results()

    def submit_vote(self) -> None:
        """
        Validates the voter ID and selected game, records the vote,
        clears the input fields, and updates the voting results.
        """
        voter_id = self.id_input.text().strip()
        valid, message = logic.validate_voter_id(voter_id)

        if not valid:
            self.show_message(message, "red")
            return

        if logic.has_voted(voter_id):
            self.show_message("Already Voted", "red")
            return

        selected_button = self.video_game_buttons.checkedButton()

        if selected_button is None:
            self.show_message("Please select a Game.", "red")
            return

        video_game = selected_button.text().split(": ")[1]
        logic.record_vote(voter_id, video_game)

        self.show_message(f"Vote submitted for {video_game}!","green")
        self.id_input.clear()
        self.video_game_buttons.setExclusive(False)

        for button in self.video_game_buttons.buttons():
            button.setChecked(False)

        self.video_game_buttons.setExclusive(True)
        self.update_results()

    def show_message(self, message: str, color: str) -> None:
        """
        Displays a message to the user using the specified color.
        Args:
            message: The message to display.
            color: The color of the message text.
        """
        self.message_label.setText(message)
        self.message_label.setStyleSheet(f"font-size: 18px; color: {color};")

    def update_results(self) -> None:
        """
        Retrieves the voting results and displays the vote counts
        for each game and the total number of votes.
        """
        results = logic.get_results()
        apex_votes = results[0]
        cod_votes = results[1]
        mine_craft_votes = results[2]
        total_votes = results[3]

        text = (
            f"Apex: {apex_votes}\n"
            f"Call of Duty: {cod_votes}\n"
            f"MineCraft: {mine_craft_votes}\n"
            f"\nTotal Votes: {total_votes}"
        )
        self.results_display.setText(text)

