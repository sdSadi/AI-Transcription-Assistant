# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'userInterface.ui'
##
## Created by: Qt User Interface Compiler version 6.11.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QHBoxLayout,
    QHeaderView, QLabel, QLineEdit, QListWidget,
    QListWidgetItem, QMainWindow, QPushButton, QSizePolicy,
    QSlider, QSpacerItem, QStackedWidget, QTableWidget,
    QTableWidgetItem, QTextBrowser, QTextEdit, QTreeWidget,
    QTreeWidgetItem, QVBoxLayout, QWidget)
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1008, 650)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setMinimumSize(QSize(1008, 650))
        MainWindow.setMaximumSize(QSize(1008, 750))
        icon = QIcon()
        icon.addFile(u":/images/app_Icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_3 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.verticalLayout_3.setContentsMargins(0, 0, 0, 0)
        self.stacked_main = QStackedWidget(self.centralwidget)
        self.stacked_main.setObjectName(u"stacked_main")
        self.stacked_main.setStyleSheet(u"background-color: rgb(28, 28, 28);")
        self.page_main = QWidget()
        self.page_main.setObjectName(u"page_main")
        self.page_main.setStyleSheet(u"background-color: rgb(28, 28, 28);")
        self.horizontalLayout_6 = QHBoxLayout(self.page_main)
        self.horizontalLayout_6.setObjectName(u"horizontalLayout_6")
        self.horizontalLayout_6.setContentsMargins(1, 1, 1, 1)
        self.frame_sidebar = QFrame(self.page_main)
        self.frame_sidebar.setObjectName(u"frame_sidebar")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.frame_sidebar.sizePolicy().hasHeightForWidth())
        self.frame_sidebar.setSizePolicy(sizePolicy1)
        self.frame_sidebar.setMinimumSize(QSize(30, 0))
        self.frame_sidebar.setMaximumSize(QSize(187, 750))
        self.frame_sidebar.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_sidebar.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout = QVBoxLayout(self.frame_sidebar)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.verticalLayout.setContentsMargins(4, -1, 4, -1)
        self.frame_leftTop = QFrame(self.frame_sidebar)
        self.frame_leftTop.setObjectName(u"frame_leftTop")
        self.frame_leftTop.setMinimumSize(QSize(0, 36))
        self.frame_leftTop.setMaximumSize(QSize(16777215, 36))
        self.frame_leftTop.setStyleSheet(u".QFrame {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frame_leftTop.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_leftTop.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_3 = QHBoxLayout(self.frame_leftTop)
        self.horizontalLayout_3.setSpacing(2)
        self.horizontalLayout_3.setObjectName(u"horizontalLayout_3")
        self.horizontalLayout_3.setContentsMargins(4, 2, 4, 6)
        self.label_files = QLabel(self.frame_leftTop)
        self.label_files.setObjectName(u"label_files")
        self.label_files.setMinimumSize(QSize(0, 28))
        font = QFont()
        font.setFamilies([u"Arial Rounded MT"])
        font.setPointSize(18)
        font.setBold(True)
        self.label_files.setFont(font)

        self.horizontalLayout_3.addWidget(self.label_files)

        self.horizontalSpacer = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_3.addItem(self.horizontalSpacer)

        self.btn_collapse = QPushButton(self.frame_leftTop)
        self.btn_collapse.setObjectName(u"btn_collapse")
        self.btn_collapse.setMinimumSize(QSize(28, 28))
        self.btn_collapse.setMaximumSize(QSize(32, 16777215))
        font1 = QFont()
        font1.setFamilies([u"Segoe UI"])
        font1.setPointSize(14)
        font1.setWeight(QFont.ExtraBold)
        font1.setItalic(False)
        self.btn_collapse.setFont(font1)
        self.btn_collapse.setStyleSheet(u"QPushButton {\n"
"    font: 800 14pt \"Segoe UI\";\n"
"    color: #F5F5F5;\n"
"    background-color: #252525;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"	padding-bottom: 2px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")

        self.horizontalLayout_3.addWidget(self.btn_collapse)


        self.verticalLayout.addWidget(self.frame_leftTop)

        self.verticalSpacer = QSpacerItem(20, 0, QSizePolicy.Policy.Minimum, QSizePolicy.Policy.Expanding)

        self.verticalLayout.addItem(self.verticalSpacer)

        self.tree_fileManager = QTreeWidget(self.frame_sidebar)
        font2 = QFont()
        font2.setFamilies([u"Arial"])
        font2.setPointSize(18)
        font2.setBold(False)
        __qtreewidgetitem = QTreeWidgetItem()
        __qtreewidgetitem.setFont(0, font2)
        self.tree_fileManager.setHeaderItem(__qtreewidgetitem)
        self.tree_fileManager.setObjectName(u"tree_fileManager")
        self.tree_fileManager.setStyleSheet(u"QTableWidget, QTreeWidget {\n"
"    background-color: #1C1C1C;\n"
"    color: #F5F5F5;\n"
"    border: 1px solid #3A3A3A;\n"
"    border-radius: 8px;\n"
"    selection-background-color: #383838;\n"
"    selection-color: #FFFFFF;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #252525;\n"
"    color: #F5F5F5;\n"
"    border: 1px solid #3A3A3A;\n"
"}\n"
"\n"
"QTableWidget {\n"
"    gridline-color: #3A3A3A;\n"
"}")
        self.tree_fileManager.header().setVisible(False)

        self.verticalLayout.addWidget(self.tree_fileManager)

        self.frame_settings = QFrame(self.frame_sidebar)
        self.frame_settings.setObjectName(u"frame_settings")
        self.frame_settings.setMinimumSize(QSize(0, 36))
        self.frame_settings.setStyleSheet(u".QFrame {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frame_settings.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_settings.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_5 = QHBoxLayout(self.frame_settings)
        self.horizontalLayout_5.setSpacing(2)
        self.horizontalLayout_5.setObjectName(u"horizontalLayout_5")
        self.horizontalLayout_5.setContentsMargins(4, 2, 4, 2)
        self.btn_settings = QPushButton(self.frame_settings)
        self.btn_settings.setObjectName(u"btn_settings")
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btn_settings.sizePolicy().hasHeightForWidth())
        self.btn_settings.setSizePolicy(sizePolicy2)
        self.btn_settings.setMinimumSize(QSize(0, 32))
        self.btn_settings.setStyleSheet(u"QPushButton {\n"
"    font: 600 13pt \"Segoe UI\";\n"
"    color: #F5F5F5;\n"
"    background-color: #252525;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"    text-align: left;\n"
"    padding-left: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")

        self.horizontalLayout_5.addWidget(self.btn_settings)

        self.btn_settings_icon = QPushButton(self.frame_settings)
        self.btn_settings_icon.setObjectName(u"btn_settings_icon")
        sizePolicy3 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy3.setHorizontalStretch(0)
        sizePolicy3.setVerticalStretch(0)
        sizePolicy3.setHeightForWidth(self.btn_settings_icon.sizePolicy().hasHeightForWidth())
        self.btn_settings_icon.setSizePolicy(sizePolicy3)
        self.btn_settings_icon.setMinimumSize(QSize(32, 32))
        self.btn_settings_icon.setMaximumSize(QSize(32, 32))
        self.btn_settings_icon.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"    border: 1px solid transparent;\n"
"    border-radius: 8px;\n"
"    padding: 0px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        icon1 = QIcon()
        icon1.addFile(u":/images/settings.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_settings_icon.setIcon(icon1)
        self.btn_settings_icon.setIconSize(QSize(34, 34))

        self.horizontalLayout_5.addWidget(self.btn_settings_icon)

        self.horizontalLayout_5.setStretch(0, 2)
        self.horizontalLayout_5.setStretch(1, 1)

        self.verticalLayout.addWidget(self.frame_settings)

        self.frame_userManual = QFrame(self.frame_sidebar)
        self.frame_userManual.setObjectName(u"frame_userManual")
        sizePolicy2.setHeightForWidth(self.frame_userManual.sizePolicy().hasHeightForWidth())
        self.frame_userManual.setSizePolicy(sizePolicy2)
        self.frame_userManual.setMinimumSize(QSize(28, 36))
        self.frame_userManual.setStyleSheet(u".QFrame {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frame_userManual.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_userManual.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_4 = QHBoxLayout(self.frame_userManual)
        self.horizontalLayout_4.setSpacing(2)
        self.horizontalLayout_4.setObjectName(u"horizontalLayout_4")
        self.horizontalLayout_4.setContentsMargins(4, 2, 4, 2)
        self.btn_userManual = QPushButton(self.frame_userManual)
        self.btn_userManual.setObjectName(u"btn_userManual")
        sizePolicy2.setHeightForWidth(self.btn_userManual.sizePolicy().hasHeightForWidth())
        self.btn_userManual.setSizePolicy(sizePolicy2)
        self.btn_userManual.setMinimumSize(QSize(0, 32))
        self.btn_userManual.setStyleSheet(u"QPushButton {\n"
"    font: 600 13pt \"Segoe UI\";\n"
"    color: #F5F5F5;\n"
"    background-color: #252525;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"    text-align: left;\n"
"    padding-left: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")

        self.horizontalLayout_4.addWidget(self.btn_userManual)

        self.btn_userManual_icon = QPushButton(self.frame_userManual)
        self.btn_userManual_icon.setObjectName(u"btn_userManual_icon")
        sizePolicy3.setHeightForWidth(self.btn_userManual_icon.sizePolicy().hasHeightForWidth())
        self.btn_userManual_icon.setSizePolicy(sizePolicy3)
        self.btn_userManual_icon.setMinimumSize(QSize(32, 32))
        self.btn_userManual_icon.setMaximumSize(QSize(32, 32))
        self.btn_userManual_icon.setStyleSheet(u"QPushButton {\n"
"    background-color: transparent;\n"
"    border: 1px solid transparent;\n"
"    border-radius: 8px;\n"
"    padding: 0px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        icon2 = QIcon()
        icon2.addFile(u":/images/help.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_userManual_icon.setIcon(icon2)
        self.btn_userManual_icon.setIconSize(QSize(34, 34))

        self.horizontalLayout_4.addWidget(self.btn_userManual_icon)

        self.horizontalLayout_4.setStretch(0, 2)
        self.horizontalLayout_4.setStretch(1, 1)

        self.verticalLayout.addWidget(self.frame_userManual)

        self.verticalLayout.setStretch(2, 1)

        self.horizontalLayout_6.addWidget(self.frame_sidebar)

        self.frame_central = QFrame(self.page_main)
        self.frame_central.setObjectName(u"frame_central")
        self.frame_central.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_central.setFrameShadow(QFrame.Shadow.Raised)
        self.verticalLayout_2 = QVBoxLayout(self.frame_central)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.frame_topButtons = QFrame(self.frame_central)
        self.frame_topButtons.setObjectName(u"frame_topButtons")
        self.frame_topButtons.setStyleSheet(u".QFrame {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"}")
        self.frame_topButtons.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_topButtons.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout_2 = QHBoxLayout(self.frame_topButtons)
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.horizontalSpacer1 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer1)

        self.btn_recordVoice = QPushButton(self.frame_topButtons)
        self.btn_recordVoice.setObjectName(u"btn_recordVoice")
        sizePolicy3.setHeightForWidth(self.btn_recordVoice.sizePolicy().hasHeightForWidth())
        self.btn_recordVoice.setSizePolicy(sizePolicy3)
        self.btn_recordVoice.setMinimumSize(QSize(200, 200))
        self.btn_recordVoice.setMaximumSize(QSize(240, 240))
        self.btn_recordVoice.setStyleSheet(u"border-image: url(:/images/Record_Audio.png);\n"
"border-radius: 12px;\n"
"border: none;\n"
"")

        self.horizontalLayout_2.addWidget(self.btn_recordVoice)

        self.horizontalSpacer2 = QSpacerItem(25, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer2)

        self.btn_realTime = QPushButton(self.frame_topButtons)
        self.btn_realTime.setObjectName(u"btn_realTime")
        sizePolicy3.setHeightForWidth(self.btn_realTime.sizePolicy().hasHeightForWidth())
        self.btn_realTime.setSizePolicy(sizePolicy3)
        self.btn_realTime.setMinimumSize(QSize(200, 200))
        self.btn_realTime.setMaximumSize(QSize(240, 240))
        self.btn_realTime.setStyleSheet(u"border-image: url(:/images/Transcribe_Live.png);\n"
"border-radius: 12px;\n"
"border: none;\n"
"")

        self.horizontalLayout_2.addWidget(self.btn_realTime)

        self.horizontalSpacer3 = QSpacerItem(25, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer3)

        self.btn_audioUpload = QPushButton(self.frame_topButtons)
        self.btn_audioUpload.setObjectName(u"btn_audioUpload")
        sizePolicy3.setHeightForWidth(self.btn_audioUpload.sizePolicy().hasHeightForWidth())
        self.btn_audioUpload.setSizePolicy(sizePolicy3)
        self.btn_audioUpload.setMinimumSize(QSize(200, 200))
        self.btn_audioUpload.setMaximumSize(QSize(240, 240))
        self.btn_audioUpload.setStyleSheet(u"border-image: url(:/images/Upload_Audio.png);\n"
"border-radius: 12px;\n"
"border: none;")

        self.horizontalLayout_2.addWidget(self.btn_audioUpload)

        self.horizontalSpacer4 = QSpacerItem(40, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout_2.addItem(self.horizontalSpacer4)


        self.verticalLayout_2.addWidget(self.frame_topButtons)

        self.table_recentRecordings = QTableWidget(self.frame_central)
        if (self.table_recentRecordings.columnCount() < 4):
            self.table_recentRecordings.setColumnCount(4)
        __qtablewidgetitem = QTableWidgetItem()
        self.table_recentRecordings.setHorizontalHeaderItem(0, __qtablewidgetitem)
        __qtablewidgetitem1 = QTableWidgetItem()
        self.table_recentRecordings.setHorizontalHeaderItem(1, __qtablewidgetitem1)
        __qtablewidgetitem2 = QTableWidgetItem()
        self.table_recentRecordings.setHorizontalHeaderItem(2, __qtablewidgetitem2)
        __qtablewidgetitem3 = QTableWidgetItem()
        self.table_recentRecordings.setHorizontalHeaderItem(3, __qtablewidgetitem3)
        self.table_recentRecordings.setObjectName(u"table_recentRecordings")
        self.table_recentRecordings.setStyleSheet(u"QTableWidget, QTreeWidget {\n"
"    background-color: #1C1C1C;\n"
"    color: #F5F5F5;\n"
"    border: 1px solid #3A3A3A;\n"
"    border-radius: 8px;\n"
"    selection-background-color: #383838;\n"
"    selection-color: #FFFFFF;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #252525;\n"
"    color: #F5F5F5;\n"
"    border: 1px solid #3A3A3A;\n"
"}\n"
"\n"
"QTableWidget {\n"
"    gridline-color: #3A3A3A;\n"
"}")
        self.table_recentRecordings.horizontalHeader().setVisible(True)
        self.table_recentRecordings.horizontalHeader().setStretchLastSection(True)
        self.table_recentRecordings.verticalHeader().setVisible(False)

        self.verticalLayout_2.addWidget(self.table_recentRecordings)


        self.horizontalLayout_6.addWidget(self.frame_central)

        self.stacked_main.addWidget(self.page_main)
        self.page_settings = QWidget()
        self.page_settings.setObjectName(u"page_settings")
        self.page_settings.setStyleSheet(u"background-color: rgb(28, 28, 28);")
        self.label_settings = QLabel(self.page_settings)
        self.label_settings.setObjectName(u"label_settings")
        self.label_settings.setGeometry(QRect(20, 50, 540, 48))
        self.label_settings.setStyleSheet(u"font: 700 26pt \"Segoe UI\";\n"
"color: #F5F5F5;\n"
"background-color: rgb(28, 28, 28);")
        self.btn_backSettings = QPushButton(self.page_settings)
        self.btn_backSettings.setObjectName(u"btn_backSettings")
        self.btn_backSettings.setGeometry(QRect(20, 10, 75, 30))
        self.btn_backSettings.setStyleSheet(u"QPushButton {\n"
"    font: 600 13pt \"Segoe UI\";\n"
"    color: #F5F5F5;\n"
"    background-color: #252525;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.frame_account = QFrame(self.page_settings)
        self.frame_account.setObjectName(u"frame_account")
        self.frame_account.setGeometry(QRect(20, 120, 540, 82))
        self.frame_account.setStyleSheet(u"QFrame#frame_account {\n"
"    background-color: #252525;\n"
"    border: 1px solid #3B3B3B;\n"
"    border-radius: 9px;\n"
"}\n"
"\n"
"QFrame#frame_account:hover {\n"
"    background-color: #2B2B2B;\n"
"    border-color: #505050;\n"
"}\n"
"\n"
"QFrame#frame_account QLabel {\n"
"    background-color: transparent;\n"
"}")
        self.frame_account.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_account.setFrameShadow(QFrame.Shadow.Raised)
        self.label_account = QLabel(self.frame_account)
        self.label_account.setObjectName(u"label_account")
        self.label_account.setGeometry(QRect(19, 16, 502, 18))
        self.label_account.setStyleSheet(u"font: 700 16pt \"Segoe UI\";\n"
"color: #F5F5F5;")
        self.label_signedInAs = QLabel(self.frame_account)
        self.label_signedInAs.setObjectName(u"label_signedInAs")
        self.label_signedInAs.setGeometry(QRect(19, 45, 240, 21))
        self.label_signedInAs.setStyleSheet(u"font: 12pt \"Segoe UI\";\n"
"color: #BDBDBD;")
        self.label_currentUser = QLabel(self.frame_account)
        self.label_currentUser.setObjectName(u"label_currentUser")
        self.label_currentUser.setGeometry(QRect(435, 45, 90, 20))
        self.label_currentUser.setLayoutDirection(Qt.LayoutDirection.LeftToRight)
        self.label_currentUser.setStyleSheet(u"font: 12pt \"Segoe UI\";")
        self.label_currentUser.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.btn_logout = QPushButton(self.frame_account)
        self.btn_logout.setObjectName(u"btn_logout")
        self.btn_logout.setGeometry(QRect(440, 11, 90, 30))
        self.btn_logout.setStyleSheet(u"QPushButton {\n"
"    font: 600 13pt \"Segoe UI\";\n"
"    color: #F5F5F5;\n"
"    background-color: #252525;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.stacked_main.addWidget(self.page_settings)
        self.page_login = QWidget()
        self.page_login.setObjectName(u"page_login")
        self.frame_login = QFrame(self.page_login)
        self.frame_login.setObjectName(u"frame_login")
        self.frame_login.setGeometry(QRect(306, 90, 396, 475))
        sizePolicy3.setHeightForWidth(self.frame_login.sizePolicy().hasHeightForWidth())
        self.frame_login.setSizePolicy(sizePolicy3)
        self.frame_login.setStyleSheet(u"\n"
"\n"
"QFrame#frame_login {\n"
"background-color: rgb(34,34,34);\n"
"border: 1px solid rgb(58,58,58);\n"
"border-radius: 14px;\n"
"}")
        self.frame_login.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_login.setFrameShadow(QFrame.Shadow.Raised)
        self.label_transcription = QLabel(self.frame_login)
        self.label_transcription.setObjectName(u"label_transcription")
        self.label_transcription.setGeometry(QRect(141, 31, 131, 24))
        self.label_transcription.setMinimumSize(QSize(131, 24))
        self.label_transcription.setMaximumSize(QSize(131, 24))
        self.label_transcription.setStyleSheet(u"font: 700 16pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.label_transcription.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_transcriptionIcon = QLabel(self.frame_login)
        self.label_transcriptionIcon.setObjectName(u"label_transcriptionIcon")
        self.label_transcriptionIcon.setGeometry(QRect(111, 31, 24, 24))
        self.label_transcriptionIcon.setMinimumSize(QSize(24, 24))
        self.label_transcriptionIcon.setMaximumSize(QSize(24, 24))
        self.label_transcriptionIcon.setStyleSheet(u"background-color: rgb(34,34,34);")
        self.label_transcriptionIcon.setPixmap(QPixmap(u":/images/app_Icon.png"))
        self.label_transcriptionIcon.setScaledContents(True)
        self.label_username = QLabel(self.frame_login)
        self.label_username.setObjectName(u"label_username")
        self.label_username.setGeometry(QRect(32, 120, 332, 20))
        self.label_username.setStyleSheet(u"font: 700 12pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.label_welcomeBack = QLabel(self.frame_login)
        self.label_welcomeBack.setObjectName(u"label_welcomeBack")
        self.label_welcomeBack.setGeometry(QRect(102, 80, 191, 24))
        self.label_welcomeBack.setStyleSheet(u"font: 700 20pt \"Segoe UI\";\n"
"color: #F5F5F5;\n"
"background-color: rgb(34,34,34);")
        self.label_password = QLabel(self.frame_login)
        self.label_password.setObjectName(u"label_password")
        self.label_password.setGeometry(QRect(32, 210, 332, 20))
        self.label_password.setStyleSheet(u"font: 700 12pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.line_password = QLineEdit(self.frame_login)
        self.line_password.setObjectName(u"line_password")
        self.line_password.setGeometry(QRect(32, 240, 280, 44))
        self.line_password.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.line_password.setEchoMode(QLineEdit.EchoMode.Password)
        self.btn_signIn = QPushButton(self.frame_login)
        self.btn_signIn.setObjectName(u"btn_signIn")
        self.btn_signIn.setGeometry(QRect(32, 330, 332, 44))
        self.btn_signIn.setStyleSheet(u"QPushButton {\n"
"    font: 700 15pt \"Segoe UI\";\n"
"    color: #202020;\n"
"    background-color: #E4E4E4;\n"
"    border: 1px solid #525252;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #F5F5F5;\n"
"    border-color: #686868;\n"
"}")
        self.btn_guest = QPushButton(self.frame_login)
        self.btn_guest.setObjectName(u"btn_guest")
        self.btn_guest.setGeometry(QRect(32, 430, 332, 26))
        self.btn_guest.setStyleSheet(u"QPushButton {\n"
"    font: 700 10pt \"Segoe UI\";\n"
"    color: #D4D4D4;\n"
"    background-color: #222222;\n"
"    border: none;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    color: #FFFFFF;\n"
"    text-decoration: underline;\n"
"}")
        self.btn_createAccount = QPushButton(self.frame_login)
        self.btn_createAccount.setObjectName(u"btn_createAccount")
        self.btn_createAccount.setGeometry(QRect(32, 380, 332, 44))
        self.btn_createAccount.setStyleSheet(u"QPushButton {\n"
"    font: 700 13pt \"Segoe UI\";\n"
"    color: #E4E4E4;\n"
"    background-color: #222222;\n"
"    border: 1px solid #E4E4E4;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.label_errorMessageSignIn = QLabel(self.frame_login)
        self.label_errorMessageSignIn.setObjectName(u"label_errorMessageSignIn")
        self.label_errorMessageSignIn.setGeometry(QRect(32, 290, 332, 20))
        self.label_errorMessageSignIn.setStyleSheet(u"font: 10pt \"Segoe UI\";\n"
"color: rgb(255, 0, 0);\n"
"background-color: rgb(34,34,34);")
        self.btn_hidePassword = QPushButton(self.frame_login)
        self.btn_hidePassword.setObjectName(u"btn_hidePassword")
        self.btn_hidePassword.setGeometry(QRect(315, 240, 44, 44))
        self.btn_hidePassword.setStyleSheet(u"QPushButton {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        icon3 = QIcon()
        icon3.addFile(u":/images/eyes_open.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        self.btn_hidePassword.setIcon(icon3)
        self.btn_hidePassword.setIconSize(QSize(40, 40))
        self.line_username = QLineEdit(self.frame_login)
        self.line_username.setObjectName(u"line_username")
        self.line_username.setGeometry(QRect(30, 145, 332, 44))
        self.line_username.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.stacked_main.addWidget(self.page_login)
        self.page_createAccount = QWidget()
        self.page_createAccount.setObjectName(u"page_createAccount")
        self.frame_createAccount = QFrame(self.page_createAccount)
        self.frame_createAccount.setObjectName(u"frame_createAccount")
        self.frame_createAccount.setGeometry(QRect(306, 60, 396, 500))
        sizePolicy3.setHeightForWidth(self.frame_createAccount.sizePolicy().hasHeightForWidth())
        self.frame_createAccount.setSizePolicy(sizePolicy3)
        self.frame_createAccount.setStyleSheet(u"QFrame#frame_createAccount {\n"
"background-color: rgb(34,34,34);\n"
"border: 1px solid rgb(58,58,58);\n"
"border-radius: 14px;\n"
"}")
        self.frame_createAccount.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_createAccount.setFrameShadow(QFrame.Shadow.Raised)
        self.label_transcription_2 = QLabel(self.frame_createAccount)
        self.label_transcription_2.setObjectName(u"label_transcription_2")
        self.label_transcription_2.setGeometry(QRect(141, 31, 131, 24))
        self.label_transcription_2.setMinimumSize(QSize(131, 24))
        self.label_transcription_2.setMaximumSize(QSize(131, 24))
        self.label_transcription_2.setStyleSheet(u"font: 700 16pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.label_transcription_2.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.label_transcriptionIcon_2 = QLabel(self.frame_createAccount)
        self.label_transcriptionIcon_2.setObjectName(u"label_transcriptionIcon_2")
        self.label_transcriptionIcon_2.setGeometry(QRect(111, 31, 24, 24))
        self.label_transcriptionIcon_2.setMinimumSize(QSize(24, 24))
        self.label_transcriptionIcon_2.setMaximumSize(QSize(24, 24))
        self.label_transcriptionIcon_2.setStyleSheet(u"background-color: rgb(34,34,34);")
        self.label_transcriptionIcon_2.setPixmap(QPixmap(u":/images/app_Icon.png"))
        self.label_transcriptionIcon_2.setScaledContents(True)
        self.label_newUsername = QLabel(self.frame_createAccount)
        self.label_newUsername.setObjectName(u"label_newUsername")
        self.label_newUsername.setGeometry(QRect(32, 120, 332, 20))
        self.label_newUsername.setStyleSheet(u"font: 700 12pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.line_newUsername = QLineEdit(self.frame_createAccount)
        self.line_newUsername.setObjectName(u"line_newUsername")
        self.line_newUsername.setGeometry(QRect(32, 145, 332, 44))
        self.line_newUsername.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.label_createAccount = QLabel(self.frame_createAccount)
        self.label_createAccount.setObjectName(u"label_createAccount")
        self.label_createAccount.setGeometry(QRect(102, 80, 191, 24))
        self.label_createAccount.setStyleSheet(u"font: 700 20pt \"Segoe UI\";\n"
"color: #F5F5F5;\n"
"background-color: rgb(34,34,34);")
        self.label_newPassword = QLabel(self.frame_createAccount)
        self.label_newPassword.setObjectName(u"label_newPassword")
        self.label_newPassword.setGeometry(QRect(32, 200, 332, 20))
        self.label_newPassword.setStyleSheet(u"font: 700 12pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.line_newPassword = QLineEdit(self.frame_createAccount)
        self.line_newPassword.setObjectName(u"line_newPassword")
        self.line_newPassword.setGeometry(QRect(32, 230, 280, 44))
        self.line_newPassword.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.line_newPassword.setEchoMode(QLineEdit.EchoMode.Password)
        self.btn_submitResgistration = QPushButton(self.frame_createAccount)
        self.btn_submitResgistration.setObjectName(u"btn_submitResgistration")
        self.btn_submitResgistration.setGeometry(QRect(32, 410, 332, 44))
        self.btn_submitResgistration.setStyleSheet(u"QPushButton {\n"
"    font: 700 15pt \"Segoe UI\";\n"
"    color: #202020;\n"
"    background-color: #E4E4E4;\n"
"    border: 1px solid #525252;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #F5F5F5;\n"
"    border-color: #686868;\n"
"}")
        self.btn_backLogin = QPushButton(self.frame_createAccount)
        self.btn_backLogin.setObjectName(u"btn_backLogin")
        self.btn_backLogin.setGeometry(QRect(235, 460, 61, 20))
        self.btn_backLogin.setStyleSheet(u"QPushButton {\n"
"    font: 700 10pt \"Segoe UI\";\n"
"    color: #D4D4D4;\n"
"    background-color: #222222;\n"
"    border: none;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    color: #FFFFFF;\n"
"    text-decoration: underline;\n"
"}")
        self.label_confirmPassword = QLabel(self.frame_createAccount)
        self.label_confirmPassword.setObjectName(u"label_confirmPassword")
        self.label_confirmPassword.setGeometry(QRect(32, 290, 332, 20))
        self.label_confirmPassword.setStyleSheet(u"font: 700 12pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.line_confirmPassword = QLineEdit(self.frame_createAccount)
        self.line_confirmPassword.setObjectName(u"line_confirmPassword")
        self.line_confirmPassword.setGeometry(QRect(32, 320, 280, 44))
        self.line_confirmPassword.setStyleSheet(u"QLineEdit {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QLineEdit:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.line_confirmPassword.setEchoMode(QLineEdit.EchoMode.Password)
        self.label_accExistText = QLabel(self.frame_createAccount)
        self.label_accExistText.setObjectName(u"label_accExistText")
        self.label_accExistText.setGeometry(QRect(85, 460, 151, 20))
        self.label_accExistText.setStyleSheet(u"font: 10pt \"Segoe UI\";\n"
"color: #D4D4D4;\n"
"background-color: rgb(34,34,34);")
        self.label_errorMessageRegister = QLabel(self.frame_createAccount)
        self.label_errorMessageRegister.setObjectName(u"label_errorMessageRegister")
        self.label_errorMessageRegister.setGeometry(QRect(30, 370, 332, 20))
        self.label_errorMessageRegister.setStyleSheet(u"font: 10pt \"Segoe UI\";\n"
"color: rgb(255, 0, 0);\n"
"background-color: rgb(34,34,34);")
        self.btn_hideNewPassword = QPushButton(self.frame_createAccount)
        self.btn_hideNewPassword.setObjectName(u"btn_hideNewPassword")
        self.btn_hideNewPassword.setGeometry(QRect(315, 230, 44, 44))
        self.btn_hideNewPassword.setStyleSheet(u"QPushButton {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.btn_hideNewPassword.setIcon(icon3)
        self.btn_hideNewPassword.setIconSize(QSize(40, 40))
        self.btn_hideConfirm = QPushButton(self.frame_createAccount)
        self.btn_hideConfirm.setObjectName(u"btn_hideConfirm")
        self.btn_hideConfirm.setGeometry(QRect(315, 320, 44, 44))
        self.btn_hideConfirm.setStyleSheet(u"QPushButton {\n"
"    background-color: #1C1C1C;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QPushButton:enabled:hover {\n"
"    background-color: #383838;\n"
"    border-color: #686868;\n"
"}")
        self.btn_hideConfirm.setIcon(icon3)
        self.btn_hideConfirm.setIconSize(QSize(40, 40))
        self.stacked_main.addWidget(self.page_createAccount)
        self.page_auidoWorkSpace = QWidget()
        self.page_auidoWorkSpace.setObjectName(u"page_auidoWorkSpace")
        self.page_auidoWorkSpace.setStyleSheet(u"/* PAGE */\n"
"\n"
"QWidget#page_auidoWorkSpace {\n"
"    background-color: #202020;\n"
"    font-family: \"Segoe UI\";\n"
"    color: #E0E0E0;\n"
"}\n"
"\n"
"/* FRAMES */\n"
"\n"
"QFrame {\n"
"    background-color: #252525;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"/* LABELS */\n"
"\n"
"QLabel {\n"
"    background: transparent;\n"
"    border: none;\n"
"    color: #E0E0E0;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QLabel#label_workspaceTitle {\n"
"    font-size: 22px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QLabel#label_queueTitle {\n"
"    font-size: 16px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QLabel#label_fileCount,\n"
"QLabel#label_audioStatus {\n"
"    font-size: 12px;\n"
"    color: #A5A5A5;\n"
"}\n"
"\n"
"QLabel#label_audioFilename {\n"
"    font-size: 18px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QLabel#label_playbackTime,\n"
"QLabel#label_totalDuration {\n"
"    font-size: 12px;\n"
"    color: #A5A5A5;\n"
"}\n"
"\n"
"/* GENERAL BUTTONS */\n"
"\n"
"QPushButton {\n"
""
                        "    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 6px;\n"
"    font-size: 13px;\n"
"    font-weight: 500;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #414141;\n"
"    border-color: #606060;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #505050;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #292929;\n"
"    color: #666666;\n"
"    border-color: #353535;\n"
"}\n"
"\n"
"/* NAVIGATION ICONS */\n"
"\n"
"QPushButton#btn_backWorkspace {\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/back.png);\n"
"    qproperty-iconSize: 20px 20px;\n"
"}\n"
"\n"
"QPushButton#btn_addAudio {\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/add.png);\n"
"    qproperty-iconSize: 18px 18px;\n"
"}\n"
"\n"
"QPushButton#btn_removeAudio {\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/delete.png);\n"
"    qproperty-iconSize: 16px 16px;\n"
"}\n"
"\n"
"/* PLAYBACK BUTTONS */\n"
"\n"
"QPushButton#bt"
                        "n_playPause {\n"
"    background-color: #505050;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #606060;\n"
"    border-radius: 22px;\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/play.png);\n"
"    qproperty-iconSize: 22px 22px;\n"
"}\n"
"\n"
"QPushButton#btn_playPause:hover {\n"
"    background-color: #656565;\n"
"}\n"
"\n"
"QPushButton#btn_playPause:pressed {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QPushButton#btn_mute {\n"
"    background-color: transparent;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/volume.png);\n"
"    qproperty-iconSize: 22px 22px;\n"
"}\n"
"\n"
"QPushButton#btn_mute:hover {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QPushButton#btn_mute:pressed {\n"
"    background-color: #505050;\n"
"}\n"
"\n"
"/* SLIDERS */\n"
"\n"
"QSlider {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"QSlider::groove:horizontal {\n"
"    height: 4px;\n"
"    background: #505050;\n"
"    border"
                        "-radius: 2px;\n"
"}\n"
"\n"
"QSlider::sub-page:horizontal {\n"
"    background: #C5C5C5;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QSlider::add-page:horizontal {\n"
"    background: #505050;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QSlider::handle:horizontal {\n"
"    background: #E0E0E0;\n"
"    width: 12px;\n"
"    height: 12px;\n"
"    margin: -4px 0;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QSlider::handle:horizontal:hover {\n"
"    background: #FFFFFF;\n"
"}\n"
"\n"
"QSlider::handle:horizontal:pressed {\n"
"    background: #A5A5A5;\n"
"}\n"
"\n"
"/* METADATA CARDS */\n"
"\n"
"QFrame#frame_duration,\n"
"QFrame#frame_fileSize,\n"
"QFrame#frame_audioFormat,\n"
"QFrame#frame_bitrate,\n"
"QFrame#frame_sampleRate,\n"
"QFrame#frame_channels {\n"
"    background-color: #2C2C2C;\n"
"    border: 1px solid #3D3D3D;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QLabel#label_durationTitle,\n"
"QLabel#label_sizeTitle,\n"
"QLabel#label_formatTitle,\n"
"QLabel#label_bitrateTitle,\n"
"QLabel#label_sampleRateTitle,\n"
"Q"
                        "Label#label_channelsTitle {\n"
"    color: #A5A5A5;\n"
"    font-size: 12px;\n"
"    font-weight: 400;\n"
"}\n"
"\n"
"QLabel#label_audioDuration,\n"
"QLabel#label_audioSize,\n"
"QLabel#label_audioFormat,\n"
"QLabel#label_audioBitrate,\n"
"QLabel#label_audioSampleRate,\n"
"QLabel#label_audioChannels {\n"
"    color: #E0E0E0;\n"
"    font-size: 20px;\n"
"    font-weight: 500;\n"
"}\n"
"\n"
"/* AUDIO FILE LIST */\n"
"\n"
"QListWidget {\n"
"    background-color: #202020;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 6px;\n"
"    color: #E0E0E0;\n"
"    font-size: 13px;\n"
"    padding: 4px;\n"
"    outline: none;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #303030;\n"
"    border-radius: 5px;\n"
"    padding: 8px;\n"
"    margin: 3px;\n"
"    min-height: 44px;\n"
"}\n"
"\n"
"QListWidget::item:hover {\n"
"    background-color: #383838;\n"
"}\n"
"\n"
"QListWidget::item:selected {\n"
"    background-color: #414141;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"/* SCROLLBAR */\n"
"\n"
"QScrollBar"
                        ":vertical {\n"
"    background: transparent;\n"
"    width: 8px;\n"
"    margin: 2px;\n"
"    border: none;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #505050;\n"
"    border-radius: 3px;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical:hover {\n"
"    background: #707070;\n"
"}\n"
"\n"
"QScrollBar::add-line:vertical,\n"
"QScrollBar::sub-line:vertical {\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page:vertical,\n"
"QScrollBar::sub-page:vertical {\n"
"    background: transparent;\n"
"}\n"
"\n"
"/* DRAG AND DROP */\n"
"\n"
"QFrame#frame_dropZone {\n"
"    background-color: #202020;\n"
"    border: 1px dashed #606060;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QLabel#label_dropIcon {\n"
"    qproperty-pixmap: url(:/images/audio_workspace_icons/cloud_upload.png);\n"
"    qproperty-scaledContents: true;\n"
"}\n"
"\n"
"QLabel#label_dropText {\n"
"    color: #A5A5A5;\n"
"    font-size: 12px;\n"
"}\n"
"\n"
"/* WAVEFORM */\n"
"\n"
"QFrame#frame_waveform {\n"
"    backgr"
                        "ound-color: #202020;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"/* LANGUAGE COMBO BOX */\n"
"\n"
"QComboBox {\n"
"    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 6px;\n"
"    padding: 6px 12px;\n"
"    padding-right: 32px;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: border;\n"
"    subcontrol-position: center right;\n"
"    width: 28px;\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    selection-background-color: #505050;\n"
"    selection-color: #FFFFFF;\n"
"    outline: none;\n"
"    padding: 4px;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(:/images/drop_down.png);\n"
"    width: 34px;\n"
"    height: 34px;\n"
"}\n"
"\n"
"/* TRANSCRIPT"
                        "ION BUTTON */\n"
"\n"
"QPushButton#btn_transcibe {\n"
"    background-color: #E0E0E0;\n"
"    color: #202020;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    font-size: 14px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QPushButton#btn_transcibe:hover {\n"
"    background-color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton#btn_transcibe:pressed {\n"
"    background-color: #B5B5B5;\n"
"}\n"
"\n"
"QPushButton#btn_transcibe:disabled {\n"
"    background-color: #353535;\n"
"    color: #777777;\n"
"}")
        self.frame_header = QFrame(self.page_auidoWorkSpace)
        self.frame_header.setObjectName(u"frame_header")
        self.frame_header.setGeometry(QRect(20, 20, 968, 48))
        self.frame_header.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_header.setFrameShadow(QFrame.Shadow.Raised)
        self.btn_backWorkspace = QPushButton(self.frame_header)
        self.btn_backWorkspace.setObjectName(u"btn_backWorkspace")
        self.btn_backWorkspace.setGeometry(QRect(8, 8, 32, 32))
        self.btn_backWorkspace.setStyleSheet(u"")
        self.label_workspaceTitle = QLabel(self.frame_header)
        self.label_workspaceTitle.setObjectName(u"label_workspaceTitle")
        self.label_workspaceTitle.setGeometry(QRect(56, 5, 300, 32))
        self.label_workspaceTitle.setStyleSheet(u"")
        self.btn_addAudio = QPushButton(self.frame_header)
        self.btn_addAudio.setObjectName(u"btn_addAudio")
        self.btn_addAudio.setGeometry(QRect(826, 6, 132, 36))
        self.btn_addAudio.setStyleSheet(u"")
        self.frame_file_queue = QFrame(self.page_auidoWorkSpace)
        self.frame_file_queue.setObjectName(u"frame_file_queue")
        self.frame_file_queue.setGeometry(QRect(20, 84, 280, 546))
        self.frame_file_queue.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_file_queue.setFrameShadow(QFrame.Shadow.Raised)
        self.label_queueTitle = QLabel(self.frame_file_queue)
        self.label_queueTitle.setObjectName(u"label_queueTitle")
        self.label_queueTitle.setGeometry(QRect(16, 16, 248, 26))
        self.label_fileCount = QLabel(self.frame_file_queue)
        self.label_fileCount.setObjectName(u"label_fileCount")
        self.label_fileCount.setGeometry(QRect(16, 46, 248, 20))
        self.list_audioFiles = QListWidget(self.frame_file_queue)
        self.list_audioFiles.setObjectName(u"list_audioFiles")
        self.list_audioFiles.setGeometry(QRect(16, 78, 248, 278))
        self.frame_dropZone = QFrame(self.frame_file_queue)
        self.frame_dropZone.setObjectName(u"frame_dropZone")
        self.frame_dropZone.setGeometry(QRect(16, 372, 248, 80))
        self.frame_dropZone.setAcceptDrops(True)
        self.frame_dropZone.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_dropZone.setFrameShadow(QFrame.Shadow.Raised)
        self.label_dropText = QLabel(self.frame_dropZone)
        self.label_dropText.setObjectName(u"label_dropText")
        self.label_dropText.setGeometry(QRect(9, 48, 220, 20))
        self.label_dropText.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_dropIcon = QLabel(self.frame_dropZone)
        self.label_dropIcon.setObjectName(u"label_dropIcon")
        self.label_dropIcon.setGeometry(QRect(108, 10, 32, 32))
        self.btn_removeAudio = QPushButton(self.frame_file_queue)
        self.btn_removeAudio.setObjectName(u"btn_removeAudio")
        self.btn_removeAudio.setGeometry(QRect(16, 496, 248, 36))
        self.frame_audio_player = QFrame(self.page_auidoWorkSpace)
        self.frame_audio_player.setObjectName(u"frame_audio_player")
        self.frame_audio_player.setGeometry(QRect(316, 84, 672, 260))
        self.frame_audio_player.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_audio_player.setFrameShadow(QFrame.Shadow.Raised)
        self.label_audioFilename = QLabel(self.frame_audio_player)
        self.label_audioFilename.setObjectName(u"label_audioFilename")
        self.label_audioFilename.setGeometry(QRect(20, 12, 632, 30))
        self.label_audioFilename.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_audioStatus = QLabel(self.frame_audio_player)
        self.label_audioStatus.setObjectName(u"label_audioStatus")
        self.label_audioStatus.setGeometry(QRect(20, 44, 632, 20))
        self.frame_waveform = QFrame(self.frame_audio_player)
        self.frame_waveform.setObjectName(u"frame_waveform")
        self.frame_waveform.setGeometry(QRect(20, 72, 632, 80))
        self.frame_waveform.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_waveform.setFrameShadow(QFrame.Shadow.Raised)
        self.slider_audioProgress = QSlider(self.frame_audio_player)
        self.slider_audioProgress.setObjectName(u"slider_audioProgress")
        self.slider_audioProgress.setGeometry(QRect(20, 164, 632, 18))
        self.slider_audioProgress.setOrientation(Qt.Orientation.Horizontal)
        self.slider_volume = QSlider(self.frame_audio_player)
        self.slider_volume.setObjectName(u"slider_volume")
        self.slider_volume.setGeometry(QRect(532, 214, 120, 18))
        self.slider_volume.setOrientation(Qt.Orientation.Horizontal)
        self.label_playbackTime = QLabel(self.frame_audio_player)
        self.label_playbackTime.setObjectName(u"label_playbackTime")
        self.label_playbackTime.setGeometry(QRect(20, 184, 60, 18))
        self.label_totalDuration = QLabel(self.frame_audio_player)
        self.label_totalDuration.setObjectName(u"label_totalDuration")
        self.label_totalDuration.setGeometry(QRect(592, 184, 60, 18))
        self.label_totalDuration.setAlignment(Qt.AlignmentFlag.AlignRight|Qt.AlignmentFlag.AlignTrailing|Qt.AlignmentFlag.AlignVCenter)
        self.btn_playPause = QPushButton(self.frame_audio_player)
        self.btn_playPause.setObjectName(u"btn_playPause")
        self.btn_playPause.setGeometry(QRect(314, 201, 44, 44))
        self.btn_mute = QPushButton(self.frame_audio_player)
        self.btn_mute.setObjectName(u"btn_mute")
        self.btn_mute.setGeometry(QRect(502, 212, 24, 24))
        self.frame_metadata_card = QFrame(self.page_auidoWorkSpace)
        self.frame_metadata_card.setObjectName(u"frame_metadata_card")
        self.frame_metadata_card.setGeometry(QRect(316, 360, 672, 164))
        self.frame_metadata_card.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_metadata_card.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_channels = QFrame(self.frame_metadata_card)
        self.frame_channels.setObjectName(u"frame_channels")
        self.frame_channels.setGeometry(QRect(453, 87, 200, 66))
        self.frame_channels.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_channels.setFrameShadow(QFrame.Shadow.Raised)
        self.label_channelsTitle = QLabel(self.frame_channels)
        self.label_channelsTitle.setObjectName(u"label_channelsTitle")
        self.label_channelsTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_channelsTitle.setStyleSheet(u"")
        self.label_audioChannels = QLabel(self.frame_channels)
        self.label_audioChannels.setObjectName(u"label_audioChannels")
        self.label_audioChannels.setGeometry(QRect(12, 29, 176, 29))
        self.label_audioChannels.setStyleSheet(u"")
        self.frame_sampleRate = QFrame(self.frame_metadata_card)
        self.frame_sampleRate.setObjectName(u"frame_sampleRate")
        self.frame_sampleRate.setGeometry(QRect(237, 87, 200, 66))
        self.frame_sampleRate.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_sampleRate.setFrameShadow(QFrame.Shadow.Raised)
        self.label_sampleRateTitle = QLabel(self.frame_sampleRate)
        self.label_sampleRateTitle.setObjectName(u"label_sampleRateTitle")
        self.label_sampleRateTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_sampleRateTitle.setStyleSheet(u"")
        self.label_audioSampleRate = QLabel(self.frame_sampleRate)
        self.label_audioSampleRate.setObjectName(u"label_audioSampleRate")
        self.label_audioSampleRate.setGeometry(QRect(12, 29, 176, 29))
        self.label_audioSampleRate.setStyleSheet(u"")
        self.frame_duration = QFrame(self.frame_metadata_card)
        self.frame_duration.setObjectName(u"frame_duration")
        self.frame_duration.setGeometry(QRect(21, 11, 200, 66))
        self.frame_duration.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_duration.setFrameShadow(QFrame.Shadow.Raised)
        self.label_durationTitle = QLabel(self.frame_duration)
        self.label_durationTitle.setObjectName(u"label_durationTitle")
        self.label_durationTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_durationTitle.setStyleSheet(u"")
        self.label_audioDuration = QLabel(self.frame_duration)
        self.label_audioDuration.setObjectName(u"label_audioDuration")
        self.label_audioDuration.setGeometry(QRect(12, 29, 176, 28))
        self.label_audioDuration.setStyleSheet(u"")
        self.frame_bitrate = QFrame(self.frame_metadata_card)
        self.frame_bitrate.setObjectName(u"frame_bitrate")
        self.frame_bitrate.setGeometry(QRect(21, 87, 200, 66))
        self.frame_bitrate.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_bitrate.setFrameShadow(QFrame.Shadow.Raised)
        self.label_bitrateTitle = QLabel(self.frame_bitrate)
        self.label_bitrateTitle.setObjectName(u"label_bitrateTitle")
        self.label_bitrateTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_bitrateTitle.setStyleSheet(u"")
        self.label_audioBitrate = QLabel(self.frame_bitrate)
        self.label_audioBitrate.setObjectName(u"label_audioBitrate")
        self.label_audioBitrate.setGeometry(QRect(12, 29, 176, 28))
        self.label_audioBitrate.setStyleSheet(u"")
        self.frame_fileSize = QFrame(self.frame_metadata_card)
        self.frame_fileSize.setObjectName(u"frame_fileSize")
        self.frame_fileSize.setGeometry(QRect(237, 11, 200, 66))
        self.frame_fileSize.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_fileSize.setFrameShadow(QFrame.Shadow.Raised)
        self.label_sizeTitle = QLabel(self.frame_fileSize)
        self.label_sizeTitle.setObjectName(u"label_sizeTitle")
        self.label_sizeTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_sizeTitle.setStyleSheet(u"")
        self.label_audioSize = QLabel(self.frame_fileSize)
        self.label_audioSize.setObjectName(u"label_audioSize")
        self.label_audioSize.setGeometry(QRect(12, 29, 176, 28))
        self.label_audioSize.setStyleSheet(u"")
        self.frame_audioFormat = QFrame(self.frame_metadata_card)
        self.frame_audioFormat.setObjectName(u"frame_audioFormat")
        self.frame_audioFormat.setGeometry(QRect(453, 11, 200, 66))
        self.frame_audioFormat.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_audioFormat.setFrameShadow(QFrame.Shadow.Raised)
        self.label_formatTitle = QLabel(self.frame_audioFormat)
        self.label_formatTitle.setObjectName(u"label_formatTitle")
        self.label_formatTitle.setGeometry(QRect(12, 9, 176, 18))
        self.label_formatTitle.setStyleSheet(u"")
        self.label_audioFormat = QLabel(self.frame_audioFormat)
        self.label_audioFormat.setObjectName(u"label_audioFormat")
        self.label_audioFormat.setGeometry(QRect(12, 29, 176, 28))
        self.label_audioFormat.setStyleSheet(u"")
        self.frame_tarscription_controls = QFrame(self.page_auidoWorkSpace)
        self.frame_tarscription_controls.setObjectName(u"frame_tarscription_controls")
        self.frame_tarscription_controls.setGeometry(QRect(316, 540, 672, 90))
        self.frame_tarscription_controls.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_tarscription_controls.setFrameShadow(QFrame.Shadow.Raised)
        self.combo_addLanguage = QComboBox(self.frame_tarscription_controls)
        self.combo_addLanguage.addItem("")
        self.combo_addLanguage.setObjectName(u"combo_addLanguage")
        self.combo_addLanguage.setGeometry(QRect(20, 30, 200, 42))
        self.label_language = QLabel(self.frame_tarscription_controls)
        self.label_language.setObjectName(u"label_language")
        self.label_language.setGeometry(QRect(20, 8, 200, 18))
        self.btn_transcibe = QPushButton(self.frame_tarscription_controls)
        self.btn_transcibe.setObjectName(u"btn_transcibe")
        self.btn_transcibe.setGeometry(QRect(236, 30, 416, 42))
        self.stacked_main.addWidget(self.page_auidoWorkSpace)
        self.page_transcriptionSession = QWidget()
        self.page_transcriptionSession.setObjectName(u"page_transcriptionSession")
        self.page_transcriptionSession.setStyleSheet(u"/* PAGE */\n"
"QWidget#page_transcriptionSession {\n"
"    background-color: #202020;\n"
"    font-family: \"Segoe UI\";\n"
"    color: #E0E0E0;\n"
"}\n"
"\n"
"QWidget#layoutWidget,\n"
"QWidget#widget_body,\n"
"QWidget#layoutWidget1,\n"
"QWidget#layoutWidget2 {\n"
"    background: transparent;\n"
"}\n"
"\n"
"/* FRAMES */\n"
"QFrame {\n"
"    background-color: #252525;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 8px;\n"
"}\n"
"\n"
"QFrame#frame_title_bar {\n"
"    margin: 0px 2px;\n"
"}\n"
"\n"
"QFrame#frame_sidebar_2,\n"
"QFrame#frame_insights {\n"
"    margin: 2px;\n"
"}\n"
"\n"
"QFrame#frame_mainBody,\n"
"QFrame#frame_import {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"/* LABELS */\n"
"QLabel {\n"
"    background: transparent;\n"
"    border: none;\n"
"    color: #E0E0E0;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QLabel#label_sessionTitle {\n"
"    font-size: 18px;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QLabel#label_file,\n"
"QLabel#label_insights {\n"
"    font-size:"
                        " 16px;\n"
"    font-weight: 600;\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"QLabel#label_audioTitle {\n"
"    font-size: 15px;\n"
"    font-weight: 600;\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"QLabel#label,\n"
"QLabel#label_2 {\n"
"    font-size: 11px;\n"
"    color: #A5A5A5;\n"
"}\n"
"\n"
"QLabel#label_mainPoint,\n"
"QLabel#label_keyPhrases,\n"
"QLabel#label_topicsDiscussed,\n"
"QLabel#label_speakerStatistics {\n"
"    font-size: 12px;\n"
"    font-weight: 600;\n"
"    color: #A5A5A5;\n"
"    padding-left: 2px;\n"
"}\n"
"\n"
"QLabel#label_aiInfo,\n"
"QLabel#label_accuracy,\n"
"QLabel#label_currentLanguage {\n"
"    font-size: 10px;\n"
"    color: #A5A5A5;\n"
"}\n"
"\n"
"QLabel#label_audioTitleT {\n"
"    font-size: 12px;\n"
"    color: #A5A5A5;\n"
"    padding-left: 6px;\n"
"}\n"
"\n"
"/* SPEAKER STATISTIC CARDS */\n"
"QFrame#frame_speakers,\n"
"QFrame#frame_words,\n"
"QFrame#frame_topSpeaker,\n"
"QFrame#frame_topSpeaker2 {\n"
"    background-color: #2C2C2C;\n"
"    border: 1px solid #3D3D3D;\n"
"    border-"
                        "radius: 6px;\n"
"}\n"
"\n"
"QLabel#label_speakerCount,\n"
"QLabel#label_totalWordCount,\n"
"QLabel#label_topRate,\n"
"QLabel#label_runnUpRate {\n"
"    font-size: 20px;\n"
"    font-weight: 500;\n"
"}\n"
"\n"
"QLabel#label_speakers,\n"
"QLabel#label_totalWords,\n"
"QLabel#label_speakerA,\n"
"QLabel#label_speakerB {\n"
"    font-size: 11px;\n"
"    color: #A5A5A5;\n"
"}\n"
"\n"
"/* GENERAL BUTTONS */\n"
"QPushButton {\n"
"    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 6px;\n"
"    font-size: 12px;\n"
"    font-weight: 500;\n"
"    padding: 0px 4px;\n"
"}\n"
"\n"
"QPushButton:hover {\n"
"    background-color: #414141;\n"
"    border-color: #606060;\n"
"}\n"
"\n"
"QPushButton:pressed {\n"
"    background-color: #505050;\n"
"}\n"
"\n"
"QPushButton:disabled {\n"
"    background-color: #292929;\n"
"    color: #666666;\n"
"    border-color: #353535;\n"
"}\n"
"\n"
"/* TITLE BAR BUTTONS */\n"
"QPushButton#btn_backTranscription {\n"
"    qproperty-icon: u"
                        "rl(:/images/audio_workspace_icons/back.png);\n"
"    qproperty-iconSize: 14px 14px;\n"
"    font-size: 13px;\n"
"}\n"
"\n"
"QPushButton#btn_profile {\n"
"    background: transparent;\n"
"    border: none;\n"
"    padding: 0px;\n"
"    qproperty-icon: url(:/images/profile.png);\n"
"    qproperty-iconSize: 32px 32px;\n"
"}\n"
"\n"
"/* SIDEBAR IMPORT TILES (voice record, upload) */\n"
"QPushButton#btn_recordVoiceT,\n"
"QPushButton#btn_uploadAudioT {\n"
"    margin: 1px;\n"
"    padding: 6px;\n"
"	\n"
"    text-align: bottom center;      /* label at the bottom */\n"
"\n"
"	\n"
"}\n"
"\n"
"QPushButton#btn_recordVoiceT {\n"
"    image: url(:/images/audio_workspace_icons/record_small.png);\n"
"}\n"
"\n"
"QPushButton#btn_uploadAudioT {\n"
"    image: url(:/images/audio_workspace_icons/upload_small.png);\n"
"}\n"
"\n"
"/* SIDEBAR BOTTOM BUTTONS */\n"
"QPushButton#btn_help,\n"
"QPushButton#btn_settingsT {\n"
"    text-align: left;\n"
"    padding-left: 10px;\n"
"    font-size: 13px;\n"
"    qproperty-iconSize: 18px 18px"
                        ";\n"
"}\n"
"\n"
"QPushButton#btn_help {\n"
"    qproperty-icon: url(:/images/help.png);\n"
"}\n"
"\n"
"QPushButton#btn_settingsT{\n"
"    qproperty-icon: url(:/images/settings.png);\n"
"}\n"
"\n"
"/* TRANSCRIPT ACTION BUTTONS */\n"
"QPushButton#btn_summarize {\n"
"    background-color: #E0E0E0;\n"
"    color: #202020;\n"
"    border: none;\n"
"    font-weight: 600;\n"
"}\n"
"\n"
"QPushButton#btn_summarize:hover {\n"
"    background-color: #FFFFFF;\n"
"}\n"
"\n"
"QPushButton#btn_summarize:pressed {\n"
"    background-color: #B5B5B5;\n"
"}\n"
"\n"
"QPushButton#btn_summarize:disabled {\n"
"    background-color: #353535;\n"
"    color: #777777;\n"
"}\n"
"\n"
"/* PLAYBACK BUTTONS */\n"
"QPushButton#btn_playback {\n"
"    background-color: #505050;\n"
"    border: 1px solid #606060;\n"
"    border-radius: 12px;\n"
"    padding: 0px;\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/play.png);\n"
"    qproperty-iconSize: 12px 12px;\n"
"}\n"
"\n"
"QPushButton#btn_playback:hover {\n"
"    background-color: #65"
                        "6565;\n"
"}\n"
"\n"
"QPushButton#btn_playback:pressed {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QPushButton#btn_volume {\n"
"    background: transparent;\n"
"    border: none;\n"
"    border-radius: 6px;\n"
"    padding: 0px;\n"
"    qproperty-icon: url(:/images/audio_workspace_icons/volume.png);\n"
"    qproperty-iconSize: 18px 18px;\n"
"}\n"
"\n"
"QPushButton#btn_volume:hover {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QPushButton#btn_volume:pressed {\n"
"    background-color: #505050;\n"
"}\n"
"\n"
"/* SLIDERS */\n"
"QSlider {\n"
"    background: transparent;\n"
"    border: none;\n"
"}\n"
"\n"
"QSlider::groove:horizontal {\n"
"    height: 4px;\n"
"    background: #505050;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QSlider::sub-page:horizontal {\n"
"    background: #C5C5C5;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QSlider::add-page:horizontal {\n"
"    background: #505050;\n"
"    border-radius: 2px;\n"
"}\n"
"\n"
"QSlider::handle:horizontal {\n"
"    background: #E0E0E0;\n"
"    width: "
                        "12px;\n"
"    height: 12px;\n"
"    margin: -4px 0;\n"
"    border-radius: 6px;\n"
"}\n"
"\n"
"QSlider::handle:horizontal:hover {\n"
"    background: #FFFFFF;\n"
"}\n"
"\n"
"QSlider::handle:horizontal:pressed {\n"
"    background: #A5A5A5;\n"
"}\n"
"\n"
"/* SPEED COMBO BOX */\n"
"QComboBox {\n"
"    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    border-radius: 6px;\n"
"    padding-left: 8px;\n"
"    font-size: 12px;\n"
"}\n"
"\n"
"QComboBox:hover {\n"
"    background-color: #414141;\n"
"}\n"
"\n"
"QComboBox::drop-down {\n"
"    subcontrol-origin: border;\n"
"    subcontrol-position: center right;\n"
"    width: 18px;\n"
"    border: none;\n"
"    background: transparent;\n"
"}\n"
"\n"
"QComboBox::down-arrow {\n"
"    image: url(:/images/drop_down.png);\n"
"    width: 18px;\n"
"    height: 18px;\n"
"}\n"
"\n"
"QComboBox QAbstractItemView {\n"
"    background-color: #303030;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #505050;\n"
"    selection-background-colo"
                        "r: #505050;\n"
"    selection-color: #FFFFFF;\n"
"    outline: none;\n"
"}\n"
"\n"
"/* TRANSCRIPT AND MAIN POINT */\n"
"QTextEdit {\n"
"    background-color: #202020;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 6px;\n"
"    padding: 6px;\n"
"    font-size: 13px;\n"
"    selection-background-color: #505050;\n"
"    selection-color: #FFFFFF;\n"
"}\n"
"\n"
"QTextEdit#text_transcript {\n"
"    padding: 10px;\n"
"    font-size: 14px;\n"
"}\n"
"\n"
"/* FILE TREE AND LISTS */\n"
"QTreeWidget,\n"
"QListWidget {\n"
"    background-color: #202020;\n"
"    color: #E0E0E0;\n"
"    border: 1px solid #353535;\n"
"    border-radius: 6px;\n"
"    font-size: 13px;\n"
"    padding: 4px;\n"
"    outline: none;\n"
"}\n"
"\n"
"QTreeWidget::item {\n"
"    min-height: 26px;\n"
"}\n"
"\n"
"QListWidget::item {\n"
"    background-color: #303030;\n"
"    border-radius: 4px;\n"
"    padding: 0px 6px;\n"
"    margin: 1px;\n"
"}\n"
"\n"
"QTreeWidget::item:hover,\n"
"QListWidget::item:hover {\n"
"    ba"
                        "ckground-color: #383838;\n"
"}\n"
"\n"
"QTreeWidget::item:selected,\n"
"QListWidget::item:selected {\n"
"    background-color: #414141;\n"
"    color: #FFFFFF;\n"
"}\n"
"\n"
"QListWidget {\n"
"    font-size: 12px;\n"
"    padding: 2px;\n"
"}\n"
"\n"
"QHeaderView::section {\n"
"    background-color: #252525;\n"
"    color: #A5A5A5;\n"
"    border: none;\n"
"    padding: 4px;\n"
"}\n"
"\n"
"/* DIVIDER ABOVE STATUS TEXT */\n"
"QFrame#line {\n"
"    background-color: #353535;\n"
"    border: none;\n"
"    border-radius: 0px;\n"
"    margin: 7px 0px 8px 0px;\n"
"}\n"
"\n"
"/* SCROLLBARS */\n"
"QScrollBar:vertical {\n"
"    background: transparent;\n"
"    width: 8px;\n"
"    margin: 2px;\n"
"    border: none;\n"
"}\n"
"\n"
"QScrollBar:horizontal {\n"
"    background: transparent;\n"
"    height: 8px;\n"
"    margin: 2px;\n"
"    border: none;\n"
"}\n"
"\n"
"QScrollBar::handle:vertical {\n"
"    background: #505050;\n"
"    border-radius: 2px;\n"
"    min-height: 30px;\n"
"}\n"
"\n"
"QScrollBar::handle:horizontal {\n"
""
                        "    background: #505050;\n"
"    border-radius: 2px;\n"
"    min-width: 30px;\n"
"}\n"
"\n"
"QScrollBar::handle:hover {\n"
"    background: #707070;\n"
"}\n"
"\n"
"QScrollBar::add-line,\n"
"QScrollBar::sub-line {\n"
"    width: 0px;\n"
"    height: 0px;\n"
"}\n"
"\n"
"QScrollBar::add-page,\n"
"QScrollBar::sub-page {\n"
"    background: transparent;\n"
"}\n"
"")
        self.layoutWidget = QWidget(self.page_transcriptionSession)
        self.layoutWidget.setObjectName(u"layoutWidget")
        self.layoutWidget.setGeometry(QRect(0, 0, 1010, 652))
        self.vl_page = QVBoxLayout(self.layoutWidget)
        self.vl_page.setSpacing(0)
        self.vl_page.setObjectName(u"vl_page")
        self.vl_page.setContentsMargins(0, 0, 0, 0)
        self.frame_title_bar = QFrame(self.layoutWidget)
        self.frame_title_bar.setObjectName(u"frame_title_bar")
        self.frame_title_bar.setMinimumSize(QSize(1008, 42))
        self.frame_title_bar.setMaximumSize(QSize(1008, 42))
        self.frame_title_bar.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_title_bar.setFrameShadow(QFrame.Shadow.Raised)
        self.horizontalLayout = QHBoxLayout(self.frame_title_bar)
        self.horizontalLayout.setSpacing(1)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(3, 5, 3, 5)
        self.btn_backTranscription = QPushButton(self.frame_title_bar)
        self.btn_backTranscription.setObjectName(u"btn_backTranscription")
        self.btn_backTranscription.setMinimumSize(QSize(81, 28))
        self.btn_backTranscription.setMaximumSize(QSize(81, 28))

        self.horizontalLayout.addWidget(self.btn_backTranscription)

        self.horizontalSpacer_2 = QSpacerItem(337, 25, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_2)

        self.label_sessionTitle = QLabel(self.frame_title_bar)
        self.label_sessionTitle.setObjectName(u"label_sessionTitle")
        self.label_sessionTitle.setMinimumSize(QSize(200, 28))
        self.label_sessionTitle.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.horizontalLayout.addWidget(self.label_sessionTitle)

        self.horizontalSpacer_3 = QSpacerItem(337, 20, QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Minimum)

        self.horizontalLayout.addItem(self.horizontalSpacer_3)

        self.btn_profile = QPushButton(self.frame_title_bar)
        self.btn_profile.setObjectName(u"btn_profile")
        self.btn_profile.setMinimumSize(QSize(33, 33))
        self.btn_profile.setMaximumSize(QSize(33, 33))

        self.horizontalLayout.addWidget(self.btn_profile)


        self.vl_page.addWidget(self.frame_title_bar)

        self.widget_body = QWidget(self.layoutWidget)
        self.widget_body.setObjectName(u"widget_body")
        self.widget_body.setMinimumSize(QSize(1008, 608))
        self.widget_body.setMaximumSize(QSize(1008, 608))
        self.horizontalLayout_7 = QHBoxLayout(self.widget_body)
        self.horizontalLayout_7.setSpacing(0)
        self.horizontalLayout_7.setObjectName(u"horizontalLayout_7")
        self.horizontalLayout_7.setContentsMargins(0, 0, 0, 0)
        self.frame_sidebar_2 = QFrame(self.widget_body)
        self.frame_sidebar_2.setObjectName(u"frame_sidebar_2")
        self.frame_sidebar_2.setMinimumSize(QSize(190, 608))
        self.frame_sidebar_2.setMaximumSize(QSize(190, 608))
        self.frame_sidebar_2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_sidebar_2.setFrameShadow(QFrame.Shadow.Raised)
        self.label_file = QLabel(self.frame_sidebar_2)
        self.label_file.setObjectName(u"label_file")
        self.label_file.setGeometry(QRect(5, 0, 180, 42))
        self.label_file.setMinimumSize(QSize(0, 42))
        self.label_file.setMaximumSize(QSize(190, 42))
        self.tree_files = QTreeWidget(self.frame_sidebar_2)
        __qtreewidgetitem1 = QTreeWidgetItem()
        __qtreewidgetitem1.setText(0, u"1")
        self.tree_files.setHeaderItem(__qtreewidgetitem1)
        self.tree_files.setObjectName(u"tree_files")
        self.tree_files.setGeometry(QRect(5, 42, 180, 406))
        self.tree_files.setMinimumSize(QSize(0, 406))
        self.tree_files.setMaximumSize(QSize(180, 406))
        self.frame_import = QFrame(self.frame_sidebar_2)
        self.frame_import.setObjectName(u"frame_import")
        self.frame_import.setGeometry(QRect(5, 448, 180, 90))
        self.frame_import.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_import.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_import.setLineWidth(1)
        self.btn_recordVoiceT = QPushButton(self.frame_import)
        self.btn_recordVoiceT.setObjectName(u"btn_recordVoiceT")
        self.btn_recordVoiceT.setGeometry(QRect(1, 1, 88, 88))
        self.btn_uploadAudioT = QPushButton(self.frame_import)
        self.btn_uploadAudioT.setObjectName(u"btn_uploadAudioT")
        self.btn_uploadAudioT.setGeometry(QRect(91, 1, 88, 88))
        self.btn_help = QPushButton(self.frame_sidebar_2)
        self.btn_help.setObjectName(u"btn_help")
        self.btn_help.setGeometry(QRect(5, 540, 180, 32))
        self.btn_settingsT = QPushButton(self.frame_sidebar_2)
        self.btn_settingsT.setObjectName(u"btn_settingsT")
        self.btn_settingsT.setGeometry(QRect(5, 573, 180, 32))

        self.horizontalLayout_7.addWidget(self.frame_sidebar_2)

        self.frame_mainBody = QFrame(self.widget_body)
        self.frame_mainBody.setObjectName(u"frame_mainBody")
        self.frame_mainBody.setMinimumSize(QSize(608, 608))
        self.frame_mainBody.setMaximumSize(QSize(608, 608))
        self.frame_mainBody.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_mainBody.setFrameShadow(QFrame.Shadow.Raised)
        self.frame_audio = QFrame(self.frame_mainBody)
        self.frame_audio.setObjectName(u"frame_audio")
        self.frame_audio.setGeometry(QRect(30, 21, 546, 116))
        self.frame_audio.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_audio.setFrameShadow(QFrame.Shadow.Raised)
        self.btn_playback = QPushButton(self.frame_audio)
        self.btn_playback.setObjectName(u"btn_playback")
        self.btn_playback.setGeometry(QRect(10, 85, 24, 24))
        self.slider_durationT = QSlider(self.frame_audio)
        self.slider_durationT.setObjectName(u"slider_durationT")
        self.slider_durationT.setGeometry(QRect(40, 89, 351, 16))
        self.slider_durationT.setOrientation(Qt.Orientation.Horizontal)
        self.label_speed = QLabel(self.frame_audio)
        self.label_speed.setObjectName(u"label_speed")
        self.label_speed.setGeometry(QRect(400, 85, 24, 24))
        self.label_timePassed = QLabel(self.frame_audio)
        self.label_timePassed.setObjectName(u"label_timePassed")
        self.label_timePassed.setGeometry(QRect(430, 85, 75, 24))
        self.label_timePassed.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_audioTitle = QLabel(self.frame_audio)
        self.label_audioTitle.setObjectName(u"label_audioTitle")
        self.label_audioTitle.setGeometry(QRect(5, 10, 293, 26))
        self.combo_speed = QComboBox(self.frame_audio)
        self.combo_speed.addItem("")
        self.combo_speed.addItem("")
        self.combo_speed.addItem("")
        self.combo_speed.addItem("")
        self.combo_speed.addItem("")
        self.combo_speed.setObjectName(u"combo_speed")
        self.combo_speed.setGeometry(QRect(490, 10, 50, 26))
        self.btn_volume = QPushButton(self.frame_audio)
        self.btn_volume.setObjectName(u"btn_volume")
        self.btn_volume.setGeometry(QRect(515, 85, 24, 24))
        self.label_audioTitleT = QLabel(self.frame_audio)
        self.label_audioTitleT.setObjectName(u"label_audioTitleT")
        self.label_audioTitleT.setGeometry(QRect(18, 10, 461, 26))
        self.label_audioTitleT.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.text_transcript = QTextEdit(self.frame_mainBody)
        self.text_transcript.setObjectName(u"text_transcript")
        self.text_transcript.setGeometry(QRect(30, 140, 546, 346))
        self.line = QFrame(self.frame_mainBody)
        self.line.setObjectName(u"line")
        self.line.setGeometry(QRect(2, 570, 603, 16))
        self.line.setFrameShape(QFrame.Shape.HLine)
        self.line.setFrameShadow(QFrame.Shadow.Sunken)
        self.frame = QFrame(self.frame_mainBody)
        self.frame.setObjectName(u"frame")
        self.frame.setGeometry(QRect(30, 490, 546, 80))
        self.frame.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame.setFrameShadow(QFrame.Shadow.Raised)
        self.layoutWidget1 = QWidget(self.frame)
        self.layoutWidget1.setObjectName(u"layoutWidget1")
        self.layoutWidget1.setGeometry(QRect(10, 10, 463, 63))
        self.vl_actionFrame = QVBoxLayout(self.layoutWidget1)
        self.vl_actionFrame.setObjectName(u"vl_actionFrame")
        self.vl_actionFrame.setContentsMargins(0, 0, 0, 0)
        self.hl_actions = QHBoxLayout()
        self.hl_actions.setObjectName(u"hl_actions")
        self.btn_refineText = QPushButton(self.layoutWidget1)
        self.btn_refineText.setObjectName(u"btn_refineText")
        self.btn_refineText.setMinimumSize(QSize(0, 36))
        self.btn_refineText.setMaximumSize(QSize(16777215, 36))

        self.hl_actions.addWidget(self.btn_refineText)

        self.btn_summarize = QPushButton(self.layoutWidget1)
        self.btn_summarize.setObjectName(u"btn_summarize")
        self.btn_summarize.setMinimumSize(QSize(0, 36))
        self.btn_summarize.setMaximumSize(QSize(16777215, 36))

        self.hl_actions.addWidget(self.btn_summarize)

        self.btn_deleteSpeakers = QPushButton(self.layoutWidget1)
        self.btn_deleteSpeakers.setObjectName(u"btn_deleteSpeakers")
        self.btn_deleteSpeakers.setMinimumSize(QSize(0, 36))
        self.btn_deleteSpeakers.setMaximumSize(QSize(16777215, 36))

        self.hl_actions.addWidget(self.btn_deleteSpeakers)

        self.btn_editTranscript = QPushButton(self.layoutWidget1)
        self.btn_editTranscript.setObjectName(u"btn_editTranscript")
        self.btn_editTranscript.setMinimumSize(QSize(0, 36))
        self.btn_editTranscript.setMaximumSize(QSize(16777215, 36))

        self.hl_actions.addWidget(self.btn_editTranscript)

        self.btn_copyTranscript = QPushButton(self.layoutWidget1)
        self.btn_copyTranscript.setObjectName(u"btn_copyTranscript")
        self.btn_copyTranscript.setMinimumSize(QSize(0, 36))
        self.btn_copyTranscript.setMaximumSize(QSize(16777215, 36))

        self.hl_actions.addWidget(self.btn_copyTranscript)


        self.vl_actionFrame.addLayout(self.hl_actions)

        self.label_3 = QLabel(self.layoutWidget1)
        self.label_3.setObjectName(u"label_3")

        self.vl_actionFrame.addWidget(self.label_3)

        self.layoutWidget2 = QWidget(self.frame_mainBody)
        self.layoutWidget2.setObjectName(u"layoutWidget2")
        self.layoutWidget2.setGeometry(QRect(10, 580, 303, 18))
        self.horizontalLayout_8 = QHBoxLayout(self.layoutWidget2)
        self.horizontalLayout_8.setObjectName(u"horizontalLayout_8")
        self.horizontalLayout_8.setContentsMargins(0, 0, 0, 0)
        self.label_aiInfo = QLabel(self.layoutWidget2)
        self.label_aiInfo.setObjectName(u"label_aiInfo")

        self.horizontalLayout_8.addWidget(self.label_aiInfo)

        self.label_accuracy = QLabel(self.layoutWidget2)
        self.label_accuracy.setObjectName(u"label_accuracy")

        self.horizontalLayout_8.addWidget(self.label_accuracy)

        self.label_currentLanguage = QLabel(self.layoutWidget2)
        self.label_currentLanguage.setObjectName(u"label_currentLanguage")

        self.horizontalLayout_8.addWidget(self.label_currentLanguage)


        self.horizontalLayout_7.addWidget(self.frame_mainBody)

        self.frame_insights = QFrame(self.widget_body)
        self.frame_insights.setObjectName(u"frame_insights")
        self.frame_insights.setMinimumSize(QSize(210, 608))
        self.frame_insights.setMaximumSize(QSize(210, 608))
        self.frame_insights.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_insights.setFrameShadow(QFrame.Shadow.Raised)
        self.label_insights = QLabel(self.frame_insights)
        self.label_insights.setObjectName(u"label_insights")
        self.label_insights.setGeometry(QRect(5, 8, 154, 28))
        self.textBrowser_mainPoint = QTextBrowser(self.frame_insights)
        self.textBrowser_mainPoint.setObjectName(u"textBrowser_mainPoint")
        self.textBrowser_mainPoint.setGeometry(QRect(5, 72, 200, 88))
        self.label_mainPoint = QLabel(self.frame_insights)
        self.label_mainPoint.setObjectName(u"label_mainPoint")
        self.label_mainPoint.setGeometry(QRect(5, 42, 200, 20))
        self.list_keyPhrases = QListWidget(self.frame_insights)
        self.list_keyPhrases.setObjectName(u"list_keyPhrases")
        self.list_keyPhrases.setGeometry(QRect(5, 198, 200, 88))
        self.label_topicsDiscussed = QLabel(self.frame_insights)
        self.label_topicsDiscussed.setObjectName(u"label_topicsDiscussed")
        self.label_topicsDiscussed.setGeometry(QRect(5, 300, 200, 20))
        self.list_topicsDiscussed = QListWidget(self.frame_insights)
        self.list_topicsDiscussed.setObjectName(u"list_topicsDiscussed")
        self.list_topicsDiscussed.setGeometry(QRect(5, 324, 200, 88))
        self.label_speakerStatistics = QLabel(self.frame_insights)
        self.label_speakerStatistics.setObjectName(u"label_speakerStatistics")
        self.label_speakerStatistics.setGeometry(QRect(5, 426, 200, 20))
        self.frame_speakers = QFrame(self.frame_insights)
        self.frame_speakers.setObjectName(u"frame_speakers")
        self.frame_speakers.setGeometry(QRect(7, 456, 96, 73))
        self.frame_speakers.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_speakers.setFrameShadow(QFrame.Shadow.Raised)
        self.label_speakers = QLabel(self.frame_speakers)
        self.label_speakers.setObjectName(u"label_speakers")
        self.label_speakers.setGeometry(QRect(6, 50, 84, 18))
        self.label_speakers.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_speakerCount = QLabel(self.frame_speakers)
        self.label_speakerCount.setObjectName(u"label_speakerCount")
        self.label_speakerCount.setGeometry(QRect(6, 5, 84, 40))
        self.label_speakerCount.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)
        self.label_keyPhrases = QLabel(self.frame_insights)
        self.label_keyPhrases.setObjectName(u"label_keyPhrases")
        self.label_keyPhrases.setGeometry(QRect(5, 174, 200, 20))
        self.frame_words = QFrame(self.frame_insights)
        self.frame_words.setObjectName(u"frame_words")
        self.frame_words.setGeometry(QRect(107, 456, 96, 73))
        self.frame_words.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_words.setFrameShadow(QFrame.Shadow.Raised)
        self.label_totalWords = QLabel(self.frame_words)
        self.label_totalWords.setObjectName(u"label_totalWords")
        self.label_totalWords.setGeometry(QRect(6, 50, 84, 18))
        self.label_totalWords.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_totalWordCount = QLabel(self.frame_words)
        self.label_totalWordCount.setObjectName(u"label_totalWordCount")
        self.label_totalWordCount.setGeometry(QRect(6, 5, 84, 40))
        self.label_totalWordCount.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)
        self.frame_topSpeaker = QFrame(self.frame_insights)
        self.frame_topSpeaker.setObjectName(u"frame_topSpeaker")
        self.frame_topSpeaker.setGeometry(QRect(7, 531, 96, 73))
        self.frame_topSpeaker.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_topSpeaker.setFrameShadow(QFrame.Shadow.Raised)
        self.label_speakerA = QLabel(self.frame_topSpeaker)
        self.label_speakerA.setObjectName(u"label_speakerA")
        self.label_speakerA.setGeometry(QRect(6, 50, 84, 18))
        self.label_speakerA.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_topRate = QLabel(self.frame_topSpeaker)
        self.label_topRate.setObjectName(u"label_topRate")
        self.label_topRate.setGeometry(QRect(6, 5, 84, 40))
        self.label_topRate.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)
        self.frame_topSpeaker2 = QFrame(self.frame_insights)
        self.frame_topSpeaker2.setObjectName(u"frame_topSpeaker2")
        self.frame_topSpeaker2.setGeometry(QRect(107, 531, 96, 73))
        self.frame_topSpeaker2.setFrameShape(QFrame.Shape.StyledPanel)
        self.frame_topSpeaker2.setFrameShadow(QFrame.Shadow.Raised)
        self.label_speakerB = QLabel(self.frame_topSpeaker2)
        self.label_speakerB.setObjectName(u"label_speakerB")
        self.label_speakerB.setGeometry(QRect(6, 50, 84, 18))
        self.label_speakerB.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.label_runnUpRate = QLabel(self.frame_topSpeaker2)
        self.label_runnUpRate.setObjectName(u"label_runnUpRate")
        self.label_runnUpRate.setGeometry(QRect(6, 5, 84, 40))
        self.label_runnUpRate.setAlignment(Qt.AlignmentFlag.AlignBottom|Qt.AlignmentFlag.AlignHCenter)

        self.horizontalLayout_7.addWidget(self.frame_insights)


        self.vl_page.addWidget(self.widget_body)

        self.vl_page.setStretch(1, 1)
        self.stacked_main.addWidget(self.page_transcriptionSession)

        self.verticalLayout_3.addWidget(self.stacked_main)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stacked_main.setCurrentIndex(5)


        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Transcription", None))
        self.label_files.setText(QCoreApplication.translate("MainWindow", u"Files", None))
        self.btn_collapse.setText(QCoreApplication.translate("MainWindow", u"\u2261", None))
        ___qtreewidgetitem = self.tree_fileManager.headerItem()
        ___qtreewidgetitem.setText(0, QCoreApplication.translate("MainWindow", u"Files", None))
        self.btn_settings.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.btn_settings_icon.setText("")
        self.btn_userManual.setText(QCoreApplication.translate("MainWindow", u"Help", None))
        self.btn_userManual_icon.setText("")
        self.btn_recordVoice.setText("")
        self.btn_realTime.setText("")
        self.btn_audioUpload.setText("")
        ___qtablewidgetitem = self.table_recentRecordings.horizontalHeaderItem(0)
        ___qtablewidgetitem.setText(QCoreApplication.translate("MainWindow", u"No.", None))
        ___qtablewidgetitem1 = self.table_recentRecordings.horizontalHeaderItem(1)
        ___qtablewidgetitem1.setText(QCoreApplication.translate("MainWindow", u"Duration", None))
        ___qtablewidgetitem2 = self.table_recentRecordings.horizontalHeaderItem(2)
        ___qtablewidgetitem2.setText(QCoreApplication.translate("MainWindow", u"Recordings", None))
        ___qtablewidgetitem3 = self.table_recentRecordings.horizontalHeaderItem(3)
        ___qtablewidgetitem3.setText(QCoreApplication.translate("MainWindow", u"Date", None))
        self.label_settings.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.btn_backSettings.setText(QCoreApplication.translate("MainWindow", u"\u2190 Back", None))
#if QT_CONFIG(shortcut)
        self.btn_backSettings.setShortcut(QCoreApplication.translate("MainWindow", u"Esc", None))
#endif // QT_CONFIG(shortcut)
        self.label_account.setText(QCoreApplication.translate("MainWindow", u"Account", None))
        self.label_signedInAs.setText(QCoreApplication.translate("MainWindow", u"Signed in as", None))
        self.label_currentUser.setText("")
        self.btn_logout.setText(QCoreApplication.translate("MainWindow", u"Log out", None))
        self.label_transcription.setText(QCoreApplication.translate("MainWindow", u"Transcription", None))
        self.label_transcriptionIcon.setText("")
        self.label_username.setText(QCoreApplication.translate("MainWindow", u"Username", None))
        self.label_welcomeBack.setText(QCoreApplication.translate("MainWindow", u"Welcome Back", None))
        self.label_password.setText(QCoreApplication.translate("MainWindow", u"Password", None))
        self.btn_signIn.setText(QCoreApplication.translate("MainWindow", u"Sign in", None))
#if QT_CONFIG(shortcut)
        self.btn_signIn.setShortcut(QCoreApplication.translate("MainWindow", u"Return", None))
#endif // QT_CONFIG(shortcut)
        self.btn_guest.setText(QCoreApplication.translate("MainWindow", u"Continue as guest", None))
        self.btn_createAccount.setText(QCoreApplication.translate("MainWindow", u"Create an account", None))
        self.label_errorMessageSignIn.setText("")
        self.btn_hidePassword.setText("")
        self.label_transcription_2.setText(QCoreApplication.translate("MainWindow", u"Transcription", None))
        self.label_transcriptionIcon_2.setText("")
        self.label_newUsername.setText(QCoreApplication.translate("MainWindow", u"Username", None))
        self.label_createAccount.setText(QCoreApplication.translate("MainWindow", u"Create Account", None))
        self.label_newPassword.setText(QCoreApplication.translate("MainWindow", u"Password", None))
        self.btn_submitResgistration.setText(QCoreApplication.translate("MainWindow", u"Create Account", None))
        self.btn_backLogin.setText(QCoreApplication.translate("MainWindow", u"Sign in", None))
        self.label_confirmPassword.setText(QCoreApplication.translate("MainWindow", u"Confrim Password", None))
        self.label_accExistText.setText(QCoreApplication.translate("MainWindow", u"Already have an account? ", None))
        self.label_errorMessageRegister.setText("")
        self.btn_hideNewPassword.setText("")
        self.btn_hideConfirm.setText("")
        self.btn_backWorkspace.setText("")
        self.label_workspaceTitle.setText(QCoreApplication.translate("MainWindow", u"Audio Workspace", None))
        self.btn_addAudio.setText(QCoreApplication.translate("MainWindow", u"  Add Files", None))
        self.label_queueTitle.setText(QCoreApplication.translate("MainWindow", u"Audio Files", None))
        self.label_fileCount.setText("")
        self.label_dropText.setText(QCoreApplication.translate("MainWindow", u"Drag and drop audio files here", None))
        self.label_dropIcon.setText("")
        self.btn_removeAudio.setText(QCoreApplication.translate("MainWindow", u"Remove selected", None))
        self.label_audioFilename.setText(QCoreApplication.translate("MainWindow", u"File name", None))
        self.label_audioStatus.setText("")
        self.label_playbackTime.setText(QCoreApplication.translate("MainWindow", u"00:00", None))
        self.label_totalDuration.setText(QCoreApplication.translate("MainWindow", u"03:00", None))
        self.btn_playPause.setText("")
        self.btn_mute.setText("")
        self.label_channelsTitle.setText(QCoreApplication.translate("MainWindow", u"Channels", None))
        self.label_audioChannels.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.label_sampleRateTitle.setText(QCoreApplication.translate("MainWindow", u"Sample rate", None))
        self.label_audioSampleRate.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.label_durationTitle.setText(QCoreApplication.translate("MainWindow", u"Duration", None))
        self.label_audioDuration.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.label_bitrateTitle.setText(QCoreApplication.translate("MainWindow", u"Bitrate", None))
        self.label_audioBitrate.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.label_sizeTitle.setText(QCoreApplication.translate("MainWindow", u"File Size", None))
        self.label_audioSize.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.label_formatTitle.setText(QCoreApplication.translate("MainWindow", u"Format", None))
        self.label_audioFormat.setText(QCoreApplication.translate("MainWindow", u"_____", None))
        self.combo_addLanguage.setItemText(0, QCoreApplication.translate("MainWindow", u"Auto Detect", None))

        self.label_language.setText(QCoreApplication.translate("MainWindow", u"Language", None))
        self.btn_transcibe.setText(QCoreApplication.translate("MainWindow", u"Start Transcription", None))
        self.btn_backTranscription.setText(QCoreApplication.translate("MainWindow", u"Back", None))
        self.label_sessionTitle.setText(QCoreApplication.translate("MainWindow", u"Transcription Session", None))
        self.btn_profile.setText("")
        self.label_file.setText(QCoreApplication.translate("MainWindow", u"Files", None))
        self.btn_recordVoiceT.setText(QCoreApplication.translate("MainWindow", u"Voice Record", None))
        self.btn_uploadAudioT.setText(QCoreApplication.translate("MainWindow", u"Audio Upload", None))
        self.btn_help.setText(QCoreApplication.translate("MainWindow", u"Help", None))
        self.btn_settingsT.setText(QCoreApplication.translate("MainWindow", u"Settings", None))
        self.btn_playback.setText("")
        self.label_speed.setText(QCoreApplication.translate("MainWindow", u"1x", None))
        self.label_timePassed.setText(QCoreApplication.translate("MainWindow", u"00:00 / 00:00", None))
        self.label_audioTitle.setText("")
        self.combo_speed.setItemText(0, QCoreApplication.translate("MainWindow", u"1x", None))
        self.combo_speed.setItemText(1, QCoreApplication.translate("MainWindow", u"1.25x", None))
        self.combo_speed.setItemText(2, QCoreApplication.translate("MainWindow", u"1.5x", None))
        self.combo_speed.setItemText(3, QCoreApplication.translate("MainWindow", u"1.75x", None))
        self.combo_speed.setItemText(4, QCoreApplication.translate("MainWindow", u"2x", None))

        self.btn_volume.setText("")
        self.label_audioTitleT.setText("")
        self.btn_refineText.setText(QCoreApplication.translate("MainWindow", u"Refine Text", None))
        self.btn_summarize.setText(QCoreApplication.translate("MainWindow", u"Summarize", None))
        self.btn_deleteSpeakers.setText(QCoreApplication.translate("MainWindow", u"Delete Speakers", None))
        self.btn_editTranscript.setText(QCoreApplication.translate("MainWindow", u"Edit Transcript", None))
        self.btn_copyTranscript.setText(QCoreApplication.translate("MainWindow", u"Copy All", None))
        self.label_3.setText("")
        self.label_aiInfo.setText(QCoreApplication.translate("MainWindow", u"Powered by AssemblyAI", None))
        self.label_accuracy.setText(QCoreApplication.translate("MainWindow", u"|   98% Confidence", None))
        self.label_currentLanguage.setText(QCoreApplication.translate("MainWindow", u"|   English (UK)", None))
        self.label_insights.setText(QCoreApplication.translate("MainWindow", u"Insights", None))
        self.label_mainPoint.setText(QCoreApplication.translate("MainWindow", u"Main Point", None))
        self.label_topicsDiscussed.setText(QCoreApplication.translate("MainWindow", u"Topics Discussed", None))
        self.label_speakerStatistics.setText(QCoreApplication.translate("MainWindow", u"Speaker Statistics", None))
        self.label_speakers.setText(QCoreApplication.translate("MainWindow", u"Speakers", None))
        self.label_speakerCount.setText(QCoreApplication.translate("MainWindow", u"3", None))
        self.label_keyPhrases.setText(QCoreApplication.translate("MainWindow", u"Key Phrases", None))
        self.label_totalWords.setText(QCoreApplication.translate("MainWindow", u"Total Words", None))
        self.label_totalWordCount.setText(QCoreApplication.translate("MainWindow", u"1,240", None))
        self.label_speakerA.setText(QCoreApplication.translate("MainWindow", u"Speaker A", None))
        self.label_topRate.setText(QCoreApplication.translate("MainWindow", u"52%", None))
        self.label_speakerB.setText(QCoreApplication.translate("MainWindow", u"Speakers", None))
        self.label_runnUpRate.setText(QCoreApplication.translate("MainWindow", u"3", None))
    # retranslateUi

