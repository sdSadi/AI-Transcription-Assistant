from PySide6.QtWidgets import QMainWindow, QFileDialog, QLineEdit, QMessageBox
from PySide6.QtGui import QIcon
from ui_userInterface import (
    Ui_MainWindow,
)  # Import the UI class generated from Qt Designer
from PySide6.QtCore import (
    Qt,
    QEvent,
    QPropertyAnimation,
    QEasingCurve,
    QSize,
    QRect,
    QTimer,
)  # Import Qt features
from account_handler import (
    password_check,
    username_check,
    verify_password,
)  # Import validation functions
from database import (
    insert_login,
    find_account,
)  # Import the injection function to add login details to database
from audio_handler import validate_audio


# A custom main window that inherits from QMainWindow
class MainWindow(QMainWindow):
    def __init__(self):  # Create main window objects

        super().__init__()  # Initialize the parent class QMainWindow

        # Create an instance of the generated UI class and set it up
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)

        self.ui.stacked_main.setCurrentWidget(self.ui.page_login)
        QTimer.singleShot(0, self.ui.line_username.setFocus)

        self.active_user_id = None
        self.is_enabled = True

        # List of buttons which will have hover animation
        self.animated_buttons = [
            self.ui.btn_audioUpload,
            self.ui.btn_recordVoice,
            self.ui.btn_realTime,
        ]

        # Install an Event Filter on each button
        for button in self.animated_buttons:
            button.installEventFilter(self)

        # Store a seperate animation and button
        self.animations = {}
        self.original_geometry = {}

        self.ui.btn_collapse.clicked.connect(self.toggle_state)

        # List of all sidebar contents to hide when closing the sidebar
        self.sidebar_contents = [
            self.ui.btn_userManual,
            self.ui.btn_settings,
            self.ui.label_files,
            self.ui.tree_fileManager,
        ]

        # Switch between pages
        self.ui.btn_settings.clicked.connect(self.open_settings)
        self.ui.btn_settings_icon.clicked.connect(self.open_settings)
        self.ui.btn_backSettings.clicked.connect(self.open_mainWindow)
        self.ui.btn_guest.clicked.connect(self.open_guestWindow)
        self.ui.btn_logout.clicked.connect(self.open_login)
        self.ui.btn_createAccount.clicked.connect(self.open_createAccount)
        self.ui.btn_backLogin.clicked.connect(self.open_login)

        # Account Handling
        self.ui.btn_submitResgistration.clicked.connect(self.register_account)
        self.ui.btn_signIn.clicked.connect(self.verify_account)

        # Interactive Input Buttons
        self.ui.btn_audioUpload.clicked.connect(self.upload_audio)

        self.password_fileds = {
            self.ui.btn_hidePassword: self.ui.line_password,
            self.ui.btn_hideNewPassword: self.ui.line_newPassword,
            self.ui.btn_hideConfirm: self.ui.line_confirmPassword,
        }
        for button in self.password_fileds:
            button.clicked.connect(self.toggle_password)

    def toggle_password(self):
        button = self.sender()
        field = self.password_fileds[button]

        if field.echoMode() == QLineEdit.EchoMode.Password:
            field.setEchoMode(QLineEdit.EchoMode.Normal)
            button.setIcon(QIcon("images/eyes_closed.png"))
        elif field.echoMode() == QLineEdit.EchoMode.Normal:
            field.setEchoMode(QLineEdit.EchoMode.Password)
            button.setIcon(QIcon("images/eyes_open.png"))

    def upload_audio(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Audio File",
            "",
            "All Files (*)",
        )

        if not file_path:
            return

        valid, result = validate_audio(file_path)

        if not valid:
            QMessageBox.warning(self, "Audio Upload Failed", result)
            return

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

    def toggle_state(self):

        # Log the action based on current state before switched
        if self.is_enabled:
            self.change_width(self.ui.frame_sidebar, 50, False)
        else:
            self.change_width(self.ui.frame_sidebar, 187, True)

        # Flip the state upon a click
        self.is_enabled = not self.is_enabled

    def change_width(self, sidebar, target_width, visibility):

        self.sidebar_animation = QPropertyAnimation(sidebar, b"maximumWidth")

        self.sidebar_animation.setDuration(300)

        self.sidebar_animation.setStartValue(sidebar.width())  # Retrieve current width
        self.sidebar_animation.setEndValue(target_width)

        self.sidebar_animation.setEasingCurve(QEasingCurve.Type.InOutCubic)

        # Hide all the contents inside the sidebar
        for content in self.sidebar_contents:
            content.setVisible(visibility)

        self.sidebar_animation.start()
        self.original_geometry.clear()  # Ensure new original position set everytime to avoid bugs

    def eventFilter(self, watched, event):

        # Checks whether the event belongs to any of the input button
        if watched in self.animated_buttons:

            # Mouse enters the button
            if event.type() == QEvent.Type.Enter:
                if watched not in self.original_geometry:
                    self.original_geometry[watched] = watched.geometry()
                self.expand_button(watched)

            # Mouse leaves the button
            elif event.type() == QEvent.Type.Leave:
                if watched in self.original_geometry:
                    self.shrink_button(watched)

        # Allow Qt to continue processing the event normally
        return super().eventFilter(watched, event)

    def expand_button(self, button, growth_factor=0.05):

        rect = button.geometry()
        original = self.original_geometry[button]
        width_growth = round(original.width() * growth_factor)
        height_growth = round(original.height() * growth_factor)

        expand_rect = QRect(
            original.x() - width_growth // 2,
            original.y() - height_growth // 2,
            original.width() + width_growth,
            original.height() + height_growth,
        )

        # Create an animation for the button's size property
        self.animations[button] = QPropertyAnimation(button, b"geometry")
        animation = self.animations[button]

        animation.setDuration(250)  # Set animation duration to 500ms

        # Define the initial and financial button dimensions
        animation.setStartValue(rect)
        animation.setEndValue(expand_rect)

        # Make the animation slow down in the end for smooth effect
        animation.setEasingCurve(QEasingCurve.Type.OutQuad)

        animation.start()  # Start the animation

    def shrink_button(
        self, button
    ):  # reverse the expand animation when cursor leaves the button
        self.animations[button] = QPropertyAnimation(button, b"geometry")
        animation = self.animations[button]
        original = self.original_geometry[button]

        animation.setDuration(250)

        animation.setStartValue(button.geometry())
        animation.setEndValue(original)

        animation.setEasingCurve(QEasingCurve.Type.OutQuad)

        animation.start()
