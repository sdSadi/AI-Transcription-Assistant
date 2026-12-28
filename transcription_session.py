from PySide6.QtCore import QObject
from PySide6.QtWidgets import QMenu
from PySide6.QtMultimedia import QMediaPlayer
from ui_userInterface import Ui_MainWindow
from audio_handler import format_duration


class TranscriptionSession(QObject):
    def __init__(self, ui: Ui_MainWindow, main_window):
        super().__init__()
        self.ui = ui
        self.main_window = main_window
        self.audio_workspace = self.main_window.audio_workspace

        self.ui.btn_transcibe.clicked.connect(self.open_transcriptionPage)
        self.ui.btn_backTranscription.clicked.connect(self.open_audioWorkspace)

        self.player = self.main_window.audio_workspace.preview_player
        self.output = self.main_window.audio_workspace.preview_output

        self.ui.btn_playback.clicked.connect(self.toggle_playback)
        self.ui.slider_durationT.sliderReleased.connect(self.change_progress)

        self.player.positionChanged.connect(self.update_progress)
        self.player.durationChanged.connect(self.update_duration)

        self.ui.btn_volume.clicked.connect(self.toggle_mute)
        self.output.mutedChanged.connect(self.update_mute_icon)

        self.ui.combo_speed.currentTextChanged.connect(self.change_speed)
        self.ui.combo_speed.setCurrentText("1x")
        self.change_speed(self.ui.combo_speed.currentText())

        self.profile_menu = QMenu(self.main_window)

        self.profile_menu.addAction("Account Details")
        self.profile_menu.addAction("Preferences")
        self.profile_menu.addAction("My Transcriptions")

        self.profile_menu.addSeparator()

        self.profile_menu.addAction("Sign out")

        self.ui.btn_profile.clicked.connect(self.show_profileMenu)

        self.ui.btn_uploadAudioT.clicked.connect(
            self.main_window.audio_workspace.upload_audio
        )

        self.ui.btn_settingsT.clicked.connect(self.main_window.open_settings)

    def show_profileMenu(self):
        position = self.ui.btn_profile.mapToGlobal(
            self.ui.btn_profile.rect().bottomLeft()
        )

        self.profile_menu.popup(position)

    def change_speed(self, speed):
        play_speed = float(speed.replace("x", "").strip())

        self.player.setPlaybackRate(play_speed)
        self.ui.label_speed.setText(speed)

    def update_mute_icon(self, muted):
        if muted:
            self.ui.btn_volume.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/mute.png);"
            )
        else:
            self.ui.btn_volume.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/volume.png);"
            )

    def toggle_mute(self):
        self.audio_workspace.toggle_mute()

    def toggle_playback(self):
        if self.player.playbackState() == QMediaPlayer.PlaybackState.PlayingState:
            self.player.pause()
            self.ui.btn_playback.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
            )
        else:
            self.player.play()
            self.ui.btn_playback.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/pause.png);"
            )

    def change_progress(self):
        position = self.ui.slider_durationT.sliderPosition()
        self.player.setPosition(position)

    def update_progress(self, position):
        if not self.ui.slider_durationT.isSliderDown():
            self.ui.slider_durationT.setValue(position)

            current = format_duration(position // 1000)
            total = format_duration(self.player.duration() // 1000)

            self.ui.label_timePassed.setText(f"{current} / {total}")

    def update_duration(self, duration):
        self.ui.slider_durationT.setRange(0, duration)

        current = format_duration(self.player.position() // 1000)
        total = format_duration(self.player.duration() // 1000)

        self.ui.label_timePassed.setText(f"{current} / {total}")

    def open_transcriptionPage(self):
        self.main_window.audio_workspace.preview_player.stop()
        self.ui.label_audioTitleT.setText(
            self.main_window.audio_workspace.ui.label_audioFilename.text()
        )
        self.ui.stacked_main.setCurrentWidget(self.ui.page_transcriptionSession)

    def open_audioWorkspace(self):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_auidoWorkSpace)
        self.player.stop()
        self.ui.btn_playback.setStyleSheet(
            "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
        )
        if self.output.isMuted():
            self.main_window.audio_workspace.toggle_mute()
