from PySide6.QtCore import QObject
from ui_userInterface import Ui_MainWindow


class TranscriptionSession(QObject):
    def __init__(self, ui: Ui_MainWindow, main_window):
        super().__init__()
        self.ui = ui
        self.main_window = main_window

        self.ui.btn_transcibe.clicked.connect(self.open_transcriptionPage)
        self.ui.btn_backTranscription.clicked.connect(self.open_audioWorkspace)

    def open_transcriptionPage(self):
        self.main_window.audio_workspace.preview_player.stop()
        self.ui.stacked_main.setCurrentWidget(self.ui.page_transcriptionSession)

    def open_audioWorkspace(self):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_auidoWorkSpace)
