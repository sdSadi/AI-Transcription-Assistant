from PySide6.QtWidgets import (
    QMainWindow,
    QLineEdit,
    QTableWidgetItem,
    QHeaderView,
    QTableWidget,
    QTreeWidgetItem,
    QMenu,
    QInputDialog,
    QMessageBox,
)
from PySide6.QtCore import Qt
from PySide6.QtGui import QIcon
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
    get_user_recordings,
    get_user_folders,
    get_user_files,
    insert_folder,
    rename_folder,
    delete_folder,
    move_file,
)  # Import the injection function to add login details to database
from audio_workspace import AudioWorkspace
from audio_handler import format_duration
from transcription_session import TranscriptionSession
from pathlib import Path


# A custom main window that inherits from QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):  # Create main window objects

        super().__init__()  # Initialize the parent class QMainWindow

        # Create an instance of the generated UI class and set it up
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.animation_manager = AnimationManager(self.ui)
        self.audio_workspace = AudioWorkspace(self.ui, self)
        self.transcription_session = TranscriptionSession(self.ui, self)

        self.ui.stacked_main.setCurrentWidget(self.ui.page_login)

        self.active_user_id = None

        self.ui.btn_collapse.clicked.connect(self.animation_manager.toggle_state)

        # Switch between pages
        self.previous_page = None

        self.ui.btn_settings.clicked.connect(self.open_settings)
        self.ui.btn_settings_icon.clicked.connect(self.open_settings)
        self.ui.btn_backSettings.clicked.connect(self.close_settings)
        self.ui.btn_guest.clicked.connect(self.open_guestWindow)
        self.ui.btn_logout.clicked.connect(self.open_login)
        self.ui.btn_createAccount.clicked.connect(self.open_createAccount)
        self.ui.btn_backLogin.clicked.connect(self.open_login)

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

        self.ui.tree_fileManager.setContextMenuPolicy(Qt.CustomContextMenu)
        self.ui.tree_fileManager.customContextMenuRequested.connect(
            self.show_context_menu
        )

    def move_selected_file(self):
        selected_item = self.selected_item

        if selected_item is None:
            return

        item_type = selected_item.data(0, Qt.ItemDataRole.UserRole + 1)

        if item_type != "file":
            return

        if self.active_user_id is None:
            return

        file_id = selected_item.data(0, Qt.ItemDataRole.UserRole)

        folders = get_user_folders(self.active_user_id)

        if not folders:
            QMessageBox.warning(
                self, "No Folders", "Create a folder before moving this recording."
            )
            return

        folder_options = {}

        for folder_id, folder_name, _ in folders:
            display_name = f"{folder_name} (ID: {folder_id})"
            folder_options[display_name] = folder_id

        destination, accepted = QInputDialog.getItem(
            self,
            "Moving Recording",
            "Select destination folder:",
            list(folder_options.keys()),
            0,
            False,
        )

        if not accepted:
            return

        folder_id = folder_options[destination]
        move_file(self.active_user_id, file_id, folder_id)

        self.load_folder_tree()

    def delete_selected_folder(self):
        selected_item = self.selected_item

        if selected_item is None:
            return

        item_type = selected_item.data(0, Qt.ItemDataRole.UserRole + 1)

        if item_type != "folder":
            return

        if selected_item.childCount() > 0:
            QMessageBox.warning(
                self,
                "Cannot Delete Folder",
                "Pleasse remove the contents before deleting this folder.",
            )
            return

        answer = QMessageBox.question(
            self,
            "Delete Folder",
            f"Are you sure you want to delete '{selected_item.text(0)}'?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,
        )

        if answer != QMessageBox.StandardButton.Yes:
            return

        if self.active_user_id is None:
            parent = selected_item.parent()

            if parent is None:
                index = self.ui.tree_fileManager.indexOfTopLevelItem(selected_item)
                self.ui.tree_fileManager.takeTopLevelItem(index)
            else:
                parent.removeChild(selected_item)
            return

        folder_id = selected_item.data(0, Qt.ItemDataRole.UserRole)

        delete_folder(self.active_user_id, folder_id)
        self.load_folder_tree()

    def rename_selected_folder(self):
        selected_item = self.selected_item

        if selected_item is None:
            return

        item_type = selected_item.data(0, Qt.ItemDataRole.UserRole + 1)

        if item_type != "folder":
            return

        old_name = selected_item.text(0)

        new_name, accepted = QInputDialog.getText(
            self, "Rename Folder", "Enter new folder name:", text=old_name
        )

        if not accepted or not new_name.strip():
            return

        new_name = new_name.strip()

        if new_name == old_name:
            return

        if self.active_user_id is None:
            selected_item.setText(0, new_name)
            return

        folder_id = selected_item.data(0, Qt.ItemDataRole.UserRole)

        rename_folder(self.active_user_id, folder_id, new_name)
        self.load_folder_tree()

    def create_folder(self):
        folder_name, accepted = QInputDialog.getText(
            self, "New Folder", "Enter folder name:"
        )

        if not accepted or not folder_name.strip():
            return

        folder_name = folder_name.strip()
        selected_item = self.selected_item

        if self.active_user_id is None:
            folder_item = QTreeWidgetItem([folder_name])

            folder_item.setData(0, Qt.ItemDataRole.UserRole + 1, "folder")

            if selected_item is None:
                self.ui.tree_fileManager.addTopLevelItem(folder_item)
            else:
                selected_item.addChild(folder_item)
                selected_item.setExpanded(True)
            return

        parent_folder_id = None

        if selected_item is not None:
            item_type = selected_item.data(0, Qt.ItemDataRole.UserRole + 1)

            if item_type != "folder":
                return

            parent_folder_id = selected_item.data(0, Qt.ItemDataRole.UserRole)

        insert_folder(self.active_user_id, folder_name, parent_folder_id)

        self.load_folder_tree()

    def show_context_menu(self, position):
        self.selected_item = self.ui.tree_fileManager.itemAt(position)

        self.folder_menu = QMenu(self)

        new_folder = self.folder_menu.addAction("New Folder")
        rename = self.folder_menu.addAction("Rename")
        delete = self.folder_menu.addAction("Delete")
        move = self.folder_menu.addAction("Move to Folder")

        new_folder.triggered.connect(self.create_folder)
        rename.triggered.connect(self.rename_selected_folder)
        delete.triggered.connect(self.delete_selected_folder)
        move.triggered.connect(self.move_selected_file)

        self.folder_menu.exec(self.ui.tree_fileManager.viewport().mapToGlobal(position))

    def load_folder_tree(self, tree=None):
        if tree is None:
            trees = [self.ui.tree_fileManager, self.ui.tree_files]
        else:
            trees = [tree]

        folders = get_user_folders(self.active_user_id)
        files = get_user_files(self.active_user_id)

        for tree in trees:
            folder_items = {}
            tree.clear()

            for folder_id, folder_name, _ in folders:
                folder_item = QTreeWidgetItem([folder_name])

                folder_item.setData(0, Qt.ItemDataRole.UserRole, folder_id)
                folder_item.setData(0, Qt.ItemDataRole.UserRole + 1, "folder")

                folder_items[folder_id] = folder_item

            for folder_id, _, parent_folder_id in folders:
                folder_item = folder_items[folder_id]

                if parent_folder_id is None:
                    tree.addTopLevelItem(folder_item)
                else:
                    parent_item = folder_items[parent_folder_id]
                    parent_item.addChild(folder_item)

            for file_id, file_name, folder_id in files:
                file_item = QTreeWidgetItem([Path(file_name).stem])

                file_item.setData(0, Qt.ItemDataRole.UserRole, file_id)
                file_item.setData(0, Qt.ItemDataRole.UserRole + 1, "file")

                if folder_id is None:
                    tree.addTopLevelItem(file_item)
                else:
                    folder_items[folder_id].addChild(file_item)

            tree.expandAll()

    def load_recordings(self):
        recordings = get_user_recordings(self.active_user_id)

        table = self.ui.table_recentRecordings
        table.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)

        header = table.horizontalHeader()

        header.setSectionResizeMode(0, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(1, QHeaderView.ResizeMode.ResizeToContents)
        header.setSectionResizeMode(2, QHeaderView.ResizeMode.Stretch)
        header.setSectionResizeMode(3, QHeaderView.ResizeMode.ResizeToContents)

        table.setRowCount(len(recordings))

        for row, recording in enumerate(recordings):
            table.setItem(row, 0, QTableWidgetItem(str(row + 1)))
            table.setItem(row, 1, QTableWidgetItem(format_duration(recording[2])))
            table.setItem(row, 2, QTableWidgetItem(recording[0]))
            table.setItem(row, 3, QTableWidgetItem(recording[1].strftime("%d/%m/%Y")))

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

                self.load_recordings()
                self.load_folder_tree()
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

            self.load_recordings()
            self.load_folder_tree()

    def close_settings(self):
        if self.previous_page is not None:
            self.ui.stacked_main.setCurrentWidget(self.previous_page)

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
        self.previous_page = self.ui.stacked_main.currentWidget()
        self.ui.stacked_main.setCurrentWidget(self.ui.page_settings)

    def open_guestWindow(self):
        self.active_user_id = None
        self.ui.label_currentUser.setText("Guest")
        self.ui.tree_fileManager.clear()
        self.ui.table_recentRecordings.setRowCount(0)
        self.ui.stacked_main.setCurrentWidget(self.ui.page_main)
