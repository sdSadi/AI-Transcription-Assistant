from PySide6.QtCore import QObject, QUrl, QEvent
from PySide6.QtWidgets import QFileDialog, QMessageBox, QListWidgetItem
from PySide6.QtMultimedia import QMediaPlayer, QAudioOutput
from ui_userInterface import Ui_MainWindow
from PySide6.QtCore import Qt
from audio_handler import format_duration, validate_audio, extract_metadata
from pathlib import Path
from database import insert_transcription, check_existing_user


class AudioWorkspace(QObject):
    def __init__(self, ui: Ui_MainWindow, main_window):
        super().__init__()
        self.ui = ui
        self.main_window = main_window

        self.ui.btn_audioUpload.clicked.connect(self.upload_audio)
        self.ui.btn_addAudio.clicked.connect(self.upload_audio)
        self.ui.btn_backWorkspace.clicked.connect(self.close_workspace)

        # Create the media player and connect it to an audio output.
        self.preview_player = QMediaPlayer(self)
        self.preview_output = QAudioOutput(self)
        self.preview_player.setAudioOutput(self.preview_output)

        # Start playback when user clicks the Play button.
        self.ui.btn_playPause.clicked.connect(self.toggle_playback)
        self.preview_player.durationChanged.connect(self.seek_duration)
        self.preview_player.positionChanged.connect(self.update_slider_progress)
        self.ui.slider_audioProgress.sliderReleased.connect(self.change_progress)
        self.preview_player.playbackStateChanged.connect(self.update_playback_icon)

        self.ui.slider_volume.setRange(0, 100)
        self.ui.slider_volume.setValue(50)
        self.ui.slider_volume.valueChanged.connect(self.change_volume)
        self.previous_volume = 50

        self.ui.btn_mute.clicked.connect(self.toggle_mute)

        self.ui.frame_dropZone.installEventFilter(self)

        self.audio_queue = {}

        self.ui.list_audioFiles.currentItemChanged.connect(self.select_item)

        self.ui.btn_removeAudio.clicked.connect(self.remove_audio)

    def remove_audio(self):
        item = self.ui.list_audioFiles.currentItem()
        row = self.ui.list_audioFiles.currentRow()

        if item is None:
            return

        file_path = item.data(Qt.ItemDataRole.UserRole)

        del self.audio_queue[file_path]
        self.ui.list_audioFiles.takeItem(row)

        if not self.audio_queue:
            self.preview_player.setSource(QUrl())

            self.ui.label_audioFilename.clear()
            self.ui.label_audioStatus.clear()
            self.ui.label_audioDuration.clear()
            self.ui.label_audioSize.clear()
            self.ui.label_audioFormat.clear()
            self.ui.label_audioBitrate.clear()
            self.ui.label_audioSampleRate.clear()
            self.ui.label_channelsTitle.clear()
            return

        if row > 0:
            row = row - 1
        else:
            row = 0

        self.ui.list_audioFiles.setCurrentRow(row)

        new_item = self.ui.list_audioFiles.currentItem()
        new_path = new_item.data(Qt.ItemDataRole.UserRole)

        self.preview_player.setSource(QUrl.fromLocalFile(new_path))

    def select_item(self, current, previous):
        if current is None:
            return

        file_path = current.data(Qt.ItemDataRole.UserRole)
        metadata = self.audio_queue[file_path]
        self.display_text(metadata)

        self.preview_player.setSource(QUrl.fromLocalFile(file_path))

    def update_playback_icon(self, state):
        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.ui.btn_playPause.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/pause.png);"
            )
        else:
            self.ui.btn_playPause.setStyleSheet(
                "qproperty-icon: url(:/images/audio_workspace_icons/play.png);"
            )

    def toggle_playback(self):
        state = self.preview_player.playbackState()

        if state == QMediaPlayer.PlaybackState.PlayingState:
            self.preview_player.pause()

        else:
            self.preview_player.play()

    def seek_duration(self, duration_ms):
        self.ui.slider_audioProgress.setRange(0, duration_ms)

    def update_slider_progress(self, new_position):
        if not self.ui.slider_audioProgress.isSliderDown():
            self.ui.slider_audioProgress.setValue(new_position)

            current_duration = format_duration(new_position // 1000)
            self.ui.label_playbackTime.setText(current_duration)

    def change_progress(self):
        position_ms = self.ui.slider_audioProgress.sliderPosition()
        self.preview_player.setPosition(position_ms)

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

    def upload_audio(self):
        file_paths, _ = QFileDialog.getOpenFileNames(
            self.main_window,
            "Select Audio File",
            "",
        )

        if not file_paths:
            return

        for file in file_paths:
            self.load_audio(file)

        self.ui.stacked_main.setCurrentWidget(self.ui.page_auidoWorkSpace)

    def load_audio(self, file_path):
        if file_path in self.audio_queue:
            return

        valid, result = validate_audio(file_path)

        if not valid:
            QMessageBox.warning(self.main_window, "Audio Upload Failed", result)
            return

        metadata = extract_metadata(file_path, result)

        self.audio_queue[file_path] = metadata

        item = QListWidgetItem(metadata["filename"])
        item.setData(Qt.ItemDataRole.UserRole, file_path)
        self.ui.list_audioFiles.addItem(item)

        if len(self.audio_queue) == 1:
            self.ui.list_audioFiles.setCurrentRow(0)

        if self.main_window.active_user_id is not None:
            existing_file = check_existing_user(
                self.main_window.active_user_id, file_path
            )

            if existing_file is None:
                file_id = insert_transcription(
                    self.main_window.active_user_id, file_path, metadata
                )

                if file_id is not None:
                    self.main_window.load_recordings()
                    self.main_window.load_folder_tree()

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
                file_found = False

                for url in urls:
                    if url.isLocalFile():
                        file_path = url.toLocalFile()
                        self.load_audio(file_path)
                        file_found = True

                if file_found:
                    event.acceptProposedAction()
                else:
                    event.ignore()

                return True

        return super().eventFilter(obj, event)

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

    def close_workspace(self):
        self.preview_player.stop()
        self.previous_volume = 50
        self.preview_output.setMuted(False)
        self.ui.slider_volume.setValue(self.previous_volume)
        self.ui.stacked_main.setCurrentWidget(self.ui.page_main)
