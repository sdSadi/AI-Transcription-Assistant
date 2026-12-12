from PySide6.QtWidgets import QMainWindow, QFileDialog, QLineEdit, QMessageBox
from PySide6.QtCore import QUrl, QEvent
from PySide6.QtGui import QIcon
from PySide6.QtMultimedia import QAudioOutput, QMediaPlayer
from pathlib import Path
from ui_userInterface import (
    Ui_MainWindow,
)  # Import the UI class generated from Qt Designer
from animations import AnimationManager
from account_handler import (
    password_check,
    username_check,
    verify_password,
)  # Import validation functions
from database import (
    insert_login,
    find_account,
)  # Import the injection function to add login details to database
from audio_handler import validate_audio, extract_metadata, format_duration


# A custom main window that inherits from QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):  # Create main window objects

        super().__init__()  # Initialize the parent class QMainWindow

        # Create an instance of the generated UI class and set it up
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.animation_manager = AnimationManager(self.ui)

        self.ui.stacked_main.setCurrentWidget(self.ui.page_login)

        self.active_user_id = None

        self.ui.btn_collapse.clicked.connect(self.animation_manager.toggle_state)

        # Switch between pages
        self.ui.btn_settings.clicked.connect(self.open_settings)
        self.ui.btn_settings_icon.clicked.connect(self.open_settings)
        self.ui.btn_backSettings.clicked.connect(self.open_mainWindow)
        self.ui.btn_guest.clicked.connect(self.open_guestWindow)
        self.ui.btn_logout.clicked.connect(self.open_login)
        self.ui.btn_createAccount.clicked.connect(self.open_createAccount)
        self.ui.btn_backLogin.clicked.connect(self.open_login)
        self.ui.btn_backWorkspace.clicked.connect(self.close_workspace)

        # Account Handling
        self.ui.btn_submitResgistration.clicked.connect(self.register_account)
        self.ui.btn_signIn.clicked.connect(self.verify_account)

        # Interactive Input Buttons
        self.password_fields = {
            self.ui.btn_hidePassword: self.ui.line_password,
            self.ui.btn_hideNewPassword: self.ui.line_newPassword,
            self.ui.btn_hideConfirm: self.ui.line_confirmPassword,
        }
        for button in self.password_fields:
            button.clicked.connect(self.toggle_password)

        self.ui.btn_audioUpload.clicked.connect(self.upload_audio)

        # Create the media player and connect it to an audio output.
        self.preview_player = QMediaPlayer(self)
        self.preview_output = QAudioOutput(self)
        self.preview_player.setAudioOutput(self.preview_output)

        # Start playback when user clicks the Play button.
        self.ui.btn_playPause.clicked.connect(self.toggle_playback)
        self.preview_player.durationChanged.connect(self.seek_duration)
        self.preview_player.positionChanged.connect(self.update_slider_progress)
        self.ui.slider_audioProgress.sliderReleased.connect(self.change_progress)
        self.preview_player.mediaStatusChanged.connect(self.audio_ended)

        self.ui.slider_volume.setRange(0, 100)
        self.ui.slider_volume.setValue(50)
        self.ui.slider_volume.valueChanged.connect(self.change_volume)
        self.previous_volume = 50

        self.ui.btn_mute.clicked.connect(self.toggle_mute)

        self.ui.frame_dropZone.installEventFilter(self)

    def eventFilter(self, obj, event):
        if obj == self.ui.frame_dropZone:
            if event.type() == QEvent.Type.DragEnter:
                data = event.mimeData()
                if data.hasUrls():
                    event.acceptProposedAction()
                else:
                    event.ignore()
                return True
            if event.type() == QEvent.Type.Drop:
                data = event.mimeData()
                urls = data.urls()
                for url in urls:
                    if url.isLocalFile():
                        file_path = url.toLocalFile()
                        self.load_audio(file_path)
                        event.acceptProposedAction()
                        return True

                event.ignore()
                return True

        return super().eventFilter(obj, event)

    def toggle_mute(self):
        if self.preview_output.isMuted():
            self.ui.btn_mute.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/volume.png);"
            )
            self.preview_output.setMuted(False)
            self.ui.slider_volume.setValue(self.previous_volume)
        else:
            self.ui.btn_mute.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/mute.png);"
            )
            self.preview_output.setMuted(True)
            self.ui.slider_volume.setValue(0)

    def change_volume(self, value):
        if value == 0:
            if not self.preview_output.isMuted():
                self.previous_volume = 50
            self.preview_output.setMuted(True)
            self.ui.btn_mute.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/mute.png);"
            )
        else:
            self.previous_volume = value
            self.preview_output.setMuted(False)
            self.ui.btn_mute.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/volume.png);"
            )
        self.preview_output.setVolume(value / 100)

    def audio_ended(self, status):
        if status == QMediaPlayer.MediaStatus.EndOfMedia:
            self.ui.btn_playPause.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
            )

    def change_progress(self):
        position_ms = self.ui.slider_audioProgress.sliderPosition()
        self.preview_player.setPosition(position_ms)

    def update_slider_progress(self, new_position):
        if not self.ui.slider_audioProgress.isSliderDown():
            self.ui.slider_audioProgress.setValue(new_position)

            current_duration = format_duration(new_position // 1000)
            self.ui.label_playbackTime.setText(current_duration)

    def seek_duration(self, duration_ms):
        self.ui.slider_audioProgress.setRange(0, duration_ms)

    def toggle_playback(self):
        state = self.preview_player.playbackState()
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.preview_player.pause()
            self.ui.btn_playPause.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
            )
        else:
            self.preview_player.play()
            self.ui.btn_playPause.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/pause.png);"
            )

    def upload_audio(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Audio File",
            "",
        )

        if not file_path:
            return

        self.load_audio(file_path)

    def load_audio(self, file_path):
        valid, result = validate_audio(file_path)

        if not valid:
            QMessageBox.warning(self, "Audio Upload Failed", result)
            return

        metadata = extract_metadata(file_path, result)

        self.preview_player.setSource(QUrl.fromLocalFile(file_path))
        self.display_text(metadata)

    def display_text(self, metadata):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_auidoWorkSpace)

        self.ui.label_audioFilename.setText(Path(metadata["filename"]).stem)
        self.ui.label_audioStatus.setText("Audio Loaded")
        self.ui.label_totalDuration.setText(metadata["duration"])
        self.ui.label_audioStatus.setStyleSheet("color: #35b84b;")
        self.ui.label_audioDuration.setText(metadata["duration"])
        self.ui.label_audioSize.setText(metadata["size"])
        self.ui.label_audioFormat.setText(metadata["audio_format"])
        self.ui.label_audioBitrate.setText(metadata["bitrate"])
        self.ui.label_audioSampleRate.setText(metadata["sample_rate"])
        self.ui.label_audioChannels.setText(str(metadata["channels"]))

    def toggle_password(self):
        button = self.sender()
        field = self.password_fields[button]

        if field.echoMode() == QLineEdit.EchoMode.Password:
            field.setEchoMode(QLineEdit.EchoMode.Normal)
            button.setIcon(QIcon("images/eyes_closed.png"))
        elif field.echoMode() == QLineEdit.EchoMode.Normal:
            field.setEchoMode(QLineEdit.EchoMode.Password)
            button.setIcon(QIcon("images/eyes_open.png"))

    def verify_account(self):
        username = self.ui.line_username.text().strip()
        password = self.ui.line_password.text()

        if username and password:
            user_exists, user_details = find_account(username)

            if user_exists and verify_password(user_details[2], password):
                self.ui.stacked_main.setCurrentWidget(self.ui.page_main)
                self.ui.label_currentUser.setText(user_details[1])

                self.active_user_id = user_details[0]
            else:
                self.ui.label_errorMessageSignIn.setText(
                    "Username or Password incorrect."
                )
                self.ui.line_password.clear()
        else:
            self.ui.label_errorMessageSignIn.setText(
                "Enter both Username and Password."
            )

    def register_account(self):
        username = self.ui.line_newUsername.text().strip()

        password = self.ui.line_newPassword.text()
        confirm = self.ui.line_confirmPassword.text()

        validUser, message_username = username_check(username)
        validPass, message_password = password_check(password, confirm)
        if not validUser:
            self.ui.label_errorMessageRegister.setText(message_username)
        elif not validPass:
            self.ui.label_errorMessageRegister.setText(message_password)
        else:
            self.active_user_id = insert_login(username, message_password)

            self.ui.line_newUsername.clear()
            self.ui.line_newPassword.clear()
            self.ui.line_confirmPassword.clear()
            self.ui.label_errorMessageRegister.clear()

            self.ui.label_currentUser.setText(username)
            self.ui.stacked_main.setCurrentWidget(self.ui.page_main)

    def close_workspace(self):
        self.preview_player.setSource(QUrl())
        self.ui.btn_playPause.setStyleSheet(
            "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
        )
        self.previous_volume = 50
        self.preview_output.setMuted(False)
        self.ui.slider_volume.setValue(self.previous_volume)
        self.ui.btn_mute.setStyleSheet(
            "qproperty-icon: url(:/images/audio_workspace_icons/volume.png);"
        )
        self.ui.stacked_main.setCurrentWidget(self.ui.page_main)

    def open_createAccount(self):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_createAccount)

    def open_login(self):
        self.active_user_id = None
        self.ui.line_username.clear()
        self.ui.line_password.clear()
        self.ui.label_errorMessageSignIn.clear()
        self.ui.label_currentUser.clear()
        self.ui.stacked_main.setCurrentWidget(self.ui.page_login)

    def open_mainWindow(self):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_main)

    def open_settings(self):
        self.ui.stacked_main.setCurrentWidget(self.ui.page_settings)

    def open_guestWindow(self):
        self.active_user_id = None
        self.ui.label_currentUser.setText("Guest")
        self.ui.stacked_main.setCurrentWidget(self.ui.page_main)
