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
from PySide6.QtWidgets import (QApplication, QFrame, QHBoxLayout, QHeaderView,
    QLabel, QLineEdit, QMainWindow, QPushButton,
    QSizePolicy, QSpacerItem, QStackedWidget, QTableWidget,
    QTableWidgetItem, QTreeWidget, QTreeWidgetItem, QVBoxLayout,
    QWidget)
import resource_rc

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(1008, 650)
        MainWindow.setMinimumSize(QSize(1008, 650))
        MainWindow.setMaximumSize(QSize(1008, 750))
        icon = QIcon()
        icon.addFile(u":/images/app_Icon.png", QSize(), QIcon.Mode.Normal, QIcon.State.Off)
        MainWindow.setWindowIcon(icon)
        MainWindow.setStyleSheet(u"")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.horizontalLayout = QHBoxLayout(self.centralwidget)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.horizontalLayout.setContentsMargins(0, 0, 0, 0)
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
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Preferred, QSizePolicy.Policy.Preferred)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.frame_sidebar.sizePolicy().hasHeightForWidth())
        self.frame_sidebar.setSizePolicy(sizePolicy)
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
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.btn_settings.sizePolicy().hasHeightForWidth())
        self.btn_settings.setSizePolicy(sizePolicy1)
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
        sizePolicy2 = QSizePolicy(QSizePolicy.Policy.Fixed, QSizePolicy.Policy.Fixed)
        sizePolicy2.setHorizontalStretch(0)
        sizePolicy2.setVerticalStretch(0)
        sizePolicy2.setHeightForWidth(self.btn_settings_icon.sizePolicy().hasHeightForWidth())
        self.btn_settings_icon.setSizePolicy(sizePolicy2)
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
        sizePolicy1.setHeightForWidth(self.frame_userManual.sizePolicy().hasHeightForWidth())
        self.frame_userManual.setSizePolicy(sizePolicy1)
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
        sizePolicy1.setHeightForWidth(self.btn_userManual.sizePolicy().hasHeightForWidth())
        self.btn_userManual.setSizePolicy(sizePolicy1)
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
        sizePolicy2.setHeightForWidth(self.btn_userManual_icon.sizePolicy().hasHeightForWidth())
        self.btn_userManual_icon.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.btn_recordVoice.sizePolicy().hasHeightForWidth())
        self.btn_recordVoice.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.btn_realTime.sizePolicy().hasHeightForWidth())
        self.btn_realTime.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.btn_audioUpload.sizePolicy().hasHeightForWidth())
        self.btn_audioUpload.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.frame_login.sizePolicy().hasHeightForWidth())
        self.frame_login.setSizePolicy(sizePolicy2)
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
        sizePolicy2.setHeightForWidth(self.frame_createAccount.sizePolicy().hasHeightForWidth())
        self.frame_createAccount.setSizePolicy(sizePolicy2)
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

        self.horizontalLayout.addWidget(self.stacked_main)

        MainWindow.setCentralWidget(self.centralwidget)

        self.retranslateUi(MainWindow)

        self.stacked_main.setCurrentIndex(2)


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
    # retranslateUi

